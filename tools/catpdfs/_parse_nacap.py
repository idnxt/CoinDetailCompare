# -*- coding: utf-8 -*-
"""Парсер текстового экстракта NACAP (North American Coins & Prices, 28e).

Структура каталога (проверено вручную):
  - заголовок страницы: "UNITED STATES • CLASSIC HEAD CENT  59" или
    "544  MEXICO • SPANISH COLONIAL - COB COINAGE" (номер то до, то после);
  - standalone denom-секции: строка "CENT"/"25 CENTS"/"DIME"/... перед таблицей;
  - записи: "KM# <номер> <остаток>", где остаток — металл/дизайн ИЛИ
    (для памятных) название типа + металл; маркер «Subject:» = памятная;
  - таблицы дат: строки вида "1806 348,000 150 250 ..." (дата + тираж + grades),
    «Inc. above», «Note:», «ND(1701-28)».

Извлекаются ТОЛЬКО факты (страна, KM#, номинал/серия, даты) — без цен и
авторских примечаний (требование: саммаризация, не дословный перевод).

Номинал (denom) выводится из имени серии заголовка страницы (последний
деноминационный токен) и/или из standalone denom-секции.

Использование: python _parse_nacap.py <extracted.txt> <out.json>
"""
import io
import json
import re
import sys
from collections import Counter

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

PAGE_RE = re.compile(r"^===== PAGE (\d+) =====$")

# Заголовок страницы: "COUNTRY • SERIES  <pageno>" или "<pageno>  COUNTRY • SERIES"
HDR_A = re.compile(r"^(.+?)\s*•\s*(.+?)\s+(\d{1,3})\s*$")   # страна • серия  стр
HDR_B = re.compile(r"^(\d{1,3})\s+(.+?)\s*•\s*(.+?)\s*$")   # стр  страна • серия

# Запись каталога: "KM# <номер> <остаток>" (префиксы KM#/Fr#/etc.)
REF_RE = re.compile(r"^([A-Z]{1,4})#\s*([0-9A-Za-z\.]+)\s*(\S.*)$")

# Деноминационный токен в имени серии (последний determines denom)
DENOM_TOK_RE = re.compile(
    r"(\d+\s+)?(CENTS?|DIME|NICKEL|QUARTERS?|HALF\s+DOLLAR|DOLLARS?|SOVEREIGN)\b",
    re.IGNORECASE)

# standalone denom-секция (CAPS-строка перед таблицей дат)
DENOM_SEC_RE = re.compile(
    r"^(?:CENT|NICKEL|DIME|QUARTER|HALF\s+DOLLAR|DOLLAR|SOVEREIGN"
    r"|\d+\s+CENTS?|\d+\s+DOLLARS?)$")

# первый токен строки дат: 1806, 1947-2007, ND(1701-28), 1922S, 2007P
DATE_TOK_RE = re.compile(r"^\d{4}(?:\s*-\s*\d{4})?[A-Z]?$")
ND_RE = re.compile(r"^ND\s*\(?\d{4}(?:\s*-\s*\d{2,4})?\)?")

# маркер памятной монеты
SUBJECT_RE = re.compile(r"Subject:\s*(.+)", re.IGNORECASE)

# Standalone-строка с названием типа/серии ПЕРЕД записью KM# (напр. штат
# "Delaware" перед KM# 293 в серии 50 State Quarters). Короткая строка, начинающаяся
# с заглавной, без цифр-дат и дизайн-токенов. Не перехватывает заголовки стран/
# denom-секции (они обрабатываются ранее) и таблицы дат.
NAME_LINE_RE = re.compile(r"^[A-Z][A-Za-z0-9 \-\.']{1,38}$")
DESIGN_TOKEN_RE = re.compile(
    r"^(Obv|Rev|Reverse|Obverse|Designer|Weight|Wt\.|Edge|Ruler|Legend|Mint|"
    r"Note|Date|Subject|Series|Composition|Engraver)\b", re.IGNORECASE)


def _is_name_line(s):
    """Строка-кандидат на название типа/серии (не дата, не дизайн, короткая)."""
    if not s or len(s) > 40:
        return False
    if NAME_LINE_RE.match(s) is None:
        return False
    if DESIGN_TOKEN_RE.match(s):
        return False
    words = s.split()
    if len(words) > 5:
        return False
    # отсев строк с цифрами-годами (не название)
    if re.search(r"\b(1[6-9]\d{2}|20\d{2})\b", s):
        return False
    return True


def _country_series(line):
    """-> (country, series) из заголовка страницы или None."""
    s = line.strip()
    m = HDR_A.match(s)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    m = HDR_B.match(s)
    if m:
        return m.group(2).strip(), m.group(3).strip()
    return None


def _denom_from_series(series):
    """Деноминационный токен из имени серии (последний). 'MORGAN DOLLAR'->DOLLAR.

    Нормализация падежа/числа под denom-логику матчера: QUARTERS->QUARTER,
    CENTS->CENT (но '20 CENTS' сохраняет число). Число перед токеном сохраняется
    только если оно ПРИМЫКАЮЩЕЕ ('20 CENTS'); '50 STATE QUARTERS' -> QUARTER."""
    if not series:
        return ""
    matches = list(DENOM_TOK_RE.finditer(series))
    if not matches:
        return ""
    m = matches[-1]
    num = (m.group(1) or "").strip()
    tok = m.group(2).upper()
    # нормализация множественного числа к базовой форме матчера
    base = {"CENTS": "CENT", "DOLLARS": "DOLLAR", "QUARTERS": "QUARTER",
            "DIMEs": "DIME"}
    tok = base.get(tok, tok)
    return f"{num} {tok}".strip()


def _extract_dates(buf_lines):
    """Даты из блока записи. Строка таблицы дат начинается с дат-токена."""
    dates = []
    for ln in buf_lines:
        s = ln.strip()
        if not s or s.startswith("Date Mintage") or s.startswith("Note:") \
                or s.startswith("Inc."):
            continue
        toks = s.split()
        if not toks:
            continue
        first = toks[0]
        d = None
        if ND_RE.match(s):
            m = ND_RE.match(s)
            d = re.sub(r"\s+", "", m.group(0))
        elif DATE_TOK_RE.match(first):
            # склеиваем "1947-2007" если токен разорван пробелом
            if len(toks) >= 2 and re.match(r"^\d{4}$", toks[1]):
                d = f"{first}-{toks[1]}"
            else:
                d = first
        else:
            continue
        # проза-фильтр: >=5 буквенных слов -> текст, не строка таблицы
        if len(re.findall(r"[A-Za-z]{2,}", s)) >= 5:
            continue
        if d and d not in dates:
            dates.append(d)
    return dates


def parse(text):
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

    # 1) карта страница -> (country, series): первый заголовок-кандидат.
    #    Имя страны должно встречаться >=2 раз (отсев шумов).
    candidates = []  # (page_no, country, series)
    for pno, lines in pages:
        for ln in lines[:5]:
            cs = _country_series(ln)
            if cs:
                candidates.append((pno, cs[0], cs[1]))
                break

    cnt = Counter(c for _, c, _ in candidates)
    real = {c for c, n in cnt.items() if n >= 2}

    page_meta = {}   # pno -> (country, series)
    last = None
    for pno, country, series in candidates:
        if country in real:
            last = (country, series)
        page_meta[pno] = last

    # 2) записи по страницам (cur_entry течёт между страницами)
    entries = []
    cur_country = None
    cur_series = None
    denom_sec = ""   # standalone denom-секция (течёт внутри страны)
    last_name = ""   # последняя строка-название типа/серии перед KM#
    cur_entry = None
    for pno, lines in pages:
        meta = page_meta.get(pno)
        if meta:
            new_c, new_s = meta
            if new_c != cur_country or new_s != cur_series:
                cur_country, cur_series = new_c, new_s
                denom_sec = ""
                last_name = ""
        for ln in lines:
            s = ln.strip()
            # standalone denom-секция
            if DENOM_SEC_RE.match(s):
                denom_sec = s.upper()
                continue
            ref = REF_RE.match(s)
            if ref:
                if cur_entry:
                    _finalize(cur_entry, cur_series)
                    entries.append(cur_entry)
                num = ref.group(2)
                rest = ref.group(3).strip()
                # denom: standalone-секция приоритетна, иначе из серии
                denom = denom_sec or _denom_from_series(cur_series)
                cur_entry = {
                    "country": cur_country,
                    "page": pno,
                    "ref": f"{ref.group(1)}#{num}",
                    "denom": denom,
                    "series": cur_series or "",
                    "_buf": [],
                    "_rest": rest,
                    "_pre_name": last_name,
                }
                last_name = ""
                continue
            # строка-название типа/серии ПЕРЕД следующим KM# (напр. штат
            # "Delaware"). Может появляться, когда предыдущая запись ещё открыта
            # (её таблица дат уже закончена) — перехватываем всегда, не в _buf.
            if _is_name_line(s):
                last_name = s
                continue
            if cur_entry is not None:
                cur_entry["_buf"].append(ln)
    if cur_entry:
        _finalize(cur_entry, cur_series)
        entries.append(cur_entry)
    return entries, sorted(real)


def _finalize(entry, _series=None):
    """Даты + признак памятной монеты + название типа из остатка строки KM#.

    Памятная = маркер «Subject:» ИЛИ серия-контекст содержит COMMEMORATIVE.
    Название типа берётся из Subject: либо из первых CAPS-слов остатка."""
    entry["dates"] = _extract_dates(entry["_buf"])
    rest = entry.pop("_rest", "")
    series = entry.get("series") or ""
    # памятная: маркер Subject: ИЛИ название типа в начале остатка (CAPS-слова)
    has_subject = False
    subject = ""
    m = SUBJECT_RE.search(rest)
    if m:
        has_subject = True
        subject = m.group(1).strip(" •-–—")
    # для памяточных разделов тип — первые CAPS-слова остатка до металла
    if not m:
        for ln in entry["_buf"][:3]:
            m = SUBJECT_RE.search(ln)
            if m:
                break
    if m and not has_subject:
        has_subject = True
        subject = m.group(1).strip(" -")
    # название типа в памятных разделах: первые CAPS-слова до металла/дизайна
    if not subject and rest:
        tm = re.match(r"^([A-Z][A-Z0-9 \-\.]{3,}?)\s+(?:Weight|Wt\.|\d|g\.)", rest)
        if tm:
            subject = tm.group(1).strip()
    if not subject and entry["_buf"]:
        first = entry["_buf"][0].strip()
        tm = re.match(r"^([A-Z][A-Z0-9 \-\.]{3,}?)\s+(?:Weight|Wt\.|\d|g\.)", first)
        if tm:
            subject = tm.group(1).strip()
    # название типа строкой ПЕРЕД KM# (напр. штат "Delaware" в 50 State Quarters)
    pre_name = entry.pop("_pre_name", "")
    if not subject and pre_name:
        subject = pre_name
    # Памятная ТОЛЬКО по надёжным признакам: маркер «Subject:» или серия-контекст
    # COMMEMORATIVE. Название типа (CAPS/pre_name) — лишь для дизамбигуации,
    # НЕ триггер памятной (иначе оборотные монеты с именем типа отсекутся).
    is_comm_series = "COMMEMORATIVE" in series.upper()
    if has_subject or is_comm_series:
        entry["commemorative"] = True
    if subject:
        entry["subject"] = subject[:90]
    del entry["_buf"]


def main():
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()
    entries, countries = parse(text)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump({"countries": countries, "entries": entries},
                  f, ensure_ascii=False, indent=1)
    print(f"entries={len(entries)} countries={len(countries)}")
    for c in countries:
        n = sum(1 for e in entries if e["country"] == c)
        comm = sum(1 for e in entries if e["country"] == c and e.get("commemorative"))
        print(f"  {c}: {n} (commem={comm})")


if __name__ == "__main__":
    main()