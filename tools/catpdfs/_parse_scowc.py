# -*- coding: utf-8 -*-
"""Парсер текстового экстракта SCOWC (Standard Catalog of World Coins).

Структура каталога (проверено вручную):
  - заголовки стран/разделов: строка вида "24 AFGHANISTAN" или "AFGHANISTAN 24"
    (номер страницы + имя капсом); на каждом развороте повторяется;
  - записи: "KM# <номер> <НОМИНАЛ>" + металл/примечания + таблица дат;
  - под-разделы (штаты/эмираты) — строки Title Case между записями.

Извлекаются ТОЛЬКО факты (страна, KM#, номинал, даты) — без авторских
примечаний (требование: саммаризация, не дословный перевод).

Использование: python _parse_scowc.py <extracted.txt> <out.json>
"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PAGE_RE = re.compile(r"^===== PAGE (\d+) =====$")
# заголовок: номер страницы + имя капсом (порядок слов может меняться;
# строки могут иметь ведущие пробелы — обрабатываем через strip())
HDR_A = re.compile(r"^(\d{1,4})\s+([A-Z][A-Z ''\-]{3,}?)\s*$")
HDR_B = re.compile(r"^([A-Z][A-Z ''\-]{3,}?)\s+(\d{1,4})\s*$")
# составной заголовок: хвост предыдущего раздела + номер + имя НОВОГО раздела
# ("UNITED STATES 1221 HAWAII" -> страна страницы = HAWAII)
HDR_C = re.compile(r"^([A-Z][A-Z ''\-]{3,}?)\s+(\d{1,4})\s+([A-Z][A-Z ''\-]{3,}?)\s*$")
# standalone-CAPS строка-номинал для разделов, где у записей нет номинала
# (США: "KM# 90a • 3.11 g., Bronze..." — номинал задан секцией "CENT"/"DIME"/...)
DENOM_HDR_RE = re.compile(
    r"^(?:CENT|NICKEL|DIME|QUARTER|HALF DOLLAR|DOLLAR"
    r"|\d+\s+CENTS|\$[\d.]+\s*\([A-Z][A-Z ]*\)"
    r"|GOLD\s+\$[\d.]+|PLATINUM\s+\$[\d.]+|SILVER DOLLAR"
    r"|AMERICAN EAGLE|50 STATE QUARTERS)$")
# запись с любым префиксом каталога:
#   KM# 463 (Крайз-Мишлер), C# 151.3 (Крейг, дореформенные), Y# 5a.1 (Якушкин,
#   Российская империя), K#/X#/HSU#/Fr# — редкие. Номер: "462.1", "5a.1", "A713".
REF_RE = re.compile(r"^([A-Z]{1,4})#\s*([0-9A-Za-z\.]+)\s+(\S.*)$")
# описание металла/размера вместо номинала (серия штатов США: "5.67 g., ...")
METAL_DESC_RE = re.compile(r"^\d+[.,]\d+\s*(g|mm|oz)\b", re.IGNORECASE)
# дизайн-описание вместо номинала ("ObvDesc: ...", "Reverse: ...", "Obv: ...")
DESIGN_DESC_RE = re.compile(
    r"^(ObvDesc|RevDesc|Obv\.?|Rev\.?|Reverse|Obverse|Design)\s*:", re.IGNORECASE)
# первый токен строки дат: AH1215//8, SH1330, 1994, 2002P (суффикс монетного двора)
DATE_TOK_RE = re.compile(
    r"^(?:AH|BH|SH)\(?\d{2,4}\)?(?:[\/\-]\(?\d{1,4}[x]?\)?)?"
    r"|^\d{4}[PDSW]?$"
)

# Артефакт извлечения PDF (подтверждённый случай, SCOWC 2001-p): хвост монет
# Вануату попадает на страницу с running-заголовком «VATICAN CITY» (развороты
# VANUATU/VATICAN CITY соседние; при линейзации заголовок следующей секции
# оказывается перед монетами предыдущей). Ватикан — еврозонный микроштат и
# выпускает ТОЛЬКО евро, поэтому запись VATICAN CITY с валютой VATU — это
# Вануату. Исправление по паре (страна, валюта номинала); единственный
# подтверждённый случай такого переполнения. Общая автодетекция по «валюта
# доминирует в другой стране» неприменима: исторические валюты были общими для
# целых регионов (TOMAN у Афганистана/Ирана, SOL у Перу/Алжира и т.п.).
SPILLOVER_FIX = {("VATICAN CITY", "VATU"): "VANUATU"}


def _currency_unit(denom: str) -> str:
    """Валютный юнит из номинала: последний алфавитный токен ("50 VATU"->VATU)."""
    m = re.search(r"([A-Za-z]+)\s*$", (denom or "").strip())
    return m.group(1).upper() if m else ""


def _fix_spillover(entries):
    """Перепривязывает записи к стране по валюте номинала (артефакты вёрстки)."""
    n = 0
    for e in entries:
        key = (e.get("country"), _currency_unit(e.get("denom", "")))
        if key in SPILLOVER_FIX:
            e["country"] = SPILLOVER_FIX[key]
            n += 1
    if n:
        print(f"spillover-fix: {n} записей перепривязано по валюте")


def parse(text: str):
    """Возвращает (entries, countries) — список записей и имена стран."""
    pages = []  # (page_no, [lines])
    cur_page, cur_lines = None, []
    for line in text.splitlines():
        m = PAGE_RE.match(line)
        if m:
            if cur_page is not None:
                pages.append((cur_page, cur_lines))
            cur_page, cur_lines = int(m.group(1)), []
        else:
            cur_lines.append(line)
    if cur_page is not None:
        pages.append((cur_page, cur_lines))

    # 1) карта страница -> страна: первый заголовок-кандидат на странице;
    #    принимаем только если имя встречается >=2 раз (отсеиваем шум).
    #    Строки strip()-ятся (ведущие пробелы), внутренние пробелы нормализуются.
    candidates = []  # (page_no, name)
    for pno, lines in pages:
        for ln in lines[:6]:  # заголовок в верхней части страницы
            s = ln.strip()
            mc = HDR_C.match(s)
            if mc:
                # составной: берём имя НОВОГО раздела (после номера страницы)
                name = mc.group(3)
            else:
                m = HDR_A.match(s) or HDR_B.match(s)
                if not m:
                    continue
                if HDR_A.match(s):
                    name = m.group(2)
                else:
                    name = m.group(1)
            name = re.sub(r"\s+", " ", name).strip()
            candidates.append((pno, name))
            break

    # имена, повторяющиеся на >=2 страницах — реальные разделы
    from collections import Counter
    cnt = Counter(name for _, name in candidates)
    real = {name for name, c in cnt.items() if c >= 2}

    page_country = {}
    last_country = None
    for pno, name in candidates:
        if name in real:
            last_country = name
        page_country[pno] = last_country

    # 2) записи по страницам
    entries = []
    cur_country = None
    cur_entry = None
    denom_ctx = ""  # контекстный номинал (США: строка "CENT"/"DIME"/... перед записями)
    for pno, lines in pages:
        country = page_country.get(pno)
        if country and country != cur_country:
            cur_country = country
            denom_ctx = ""  # контекст не течёт между странами
        buf_entry_lines = []
        for ln in lines:
            s = ln.strip()
            if DENOM_HDR_RE.match(s):
                denom_ctx = s
                continue
            ref = REF_RE.match(s)
            if ref:
                if cur_entry:
                    _finalize(cur_entry)
                    entries.append(cur_entry)
                denom = ref.group(3).strip()
                if denom.startswith("•"):
                    denom = denom.lstrip("•").strip()
                if METAL_DESC_RE.match(denom) or DESIGN_DESC_RE.match(denom):
                    denom = ""  # описание металла/дизайна, не номинал
                if not denom and denom_ctx:
                    denom = denom_ctx  # номинал из секции (CENT/DIME/...)
                cur_entry = {
                    "country": cur_country,
                    "page": pno,
                    "ref": f"{ref.group(1)}#{ref.group(2)}",
                    "denom": denom,
                    "_buf": [],
                }
                continue
            if cur_entry is not None:
                cur_entry["_buf"].append(ln)
        if cur_entry:
            _finalize(cur_entry)
            entries.append(cur_entry)
            cur_entry = None
    _fix_spillover(entries)
    return entries, sorted(real)


def _finalize(entry):
    """Даты + признак памятной монеты из блока записи.

    Krause помечает памятные/тематические серии литералом «Subject:» (или
    «Series:»). Оборотные монеты его не имеют. Это надёжный признак для
    групповой фильтрации при матчинге (circulating ищет только без Subject).

    Текст после маркера (название типа/серии, напр. "Abraham Lincoln",
    "50 State Quarters") сохраняется как факт каталога — для разрешения
    спорных матчей по серии; авторские примечания НЕ извлекаются.
    """
    entry["dates"] = _extract_dates(entry["_buf"])
    has_subject = False
    subject = ""
    for ln in entry["_buf"]:
        s = ln.strip()
        if "Subject:" in s or "Series:" in s:
            has_subject = True
            part = re.split(r"Subject:|Series:", s, 1)[1].strip(" •-–—")
            # название может продолжаться на следующей строке блока
            if part and not subject:
                subject = part
            break
    if has_subject:
        entry["commemorative"] = True
        if subject:
            entry["subject"] = subject[:90]
    del entry["_buf"]


def _extract_dates(buf_lines):
    """Даты из блока записи. Строка таблицы дат начинается с дат-токена
    (AH1215//8, SH1330, ND(1801-03), 1994, 2002P — суффикс монетного двора).
    Прозаические строки отсекаются счётчиком буквенных слов."""
    dates = []
    for ln in buf_lines:
        s = ln.strip()
        if not s or s.startswith("Date Mintage"):
            continue
        toks = s.split()
        if not toks:
            continue
        first = toks[0]
        if s.startswith("ND(") or s.startswith("ND ("):
            m = re.match(r"^ND\s*\(\d{4}-\d{2}\)", s)
            d = m.group(0).replace(" ", "") if m else None
        elif DATE_TOK_RE.match(first):
            d = first
        else:
            continue
        # проза-фильтр: >=5 буквенных слов -> текст, не строка таблицы
        if len(re.findall(r"[A-Za-z]{2,}", s)) >= 5:
            continue
        if d and d not in dates:
            dates.append(d)
    return dates


def main():
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()
    entries, countries = parse(text)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump({"countries": countries, "entries": entries},
                  f, ensure_ascii=False, indent=1)
    print(f"entries={len(entries)} countries={len(countries)}")
    for c in countries[:60]:
        n = sum(1 for e in entries if e["country"] == c)
        print(f"  {c}: {n}")


if __name__ == "__main__":
    main()