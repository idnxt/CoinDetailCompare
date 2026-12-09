# -*- coding: utf-8 -*-
"""Наполнение английских полей справочника (Stage 1, v2).

Источники (по директиве пользователя; Numista НЕ используется):
  - series_en — Subject записей Krause SCOWC (он изначально английский) для
    памятных с уверенным совпадением.
  - nominal_en — перевод русского номинала С СОХРАНЕНИЕМ ЧИСЛА (число в записи
    точное; юнит через словарь с учётом ед./мн. числа). Krause-denom для
    номинала не используется: у части записей он «голый» (без числа) и даёт
    неточный результат. Перевод использует те же стандартные формы, что Krause.
  - metal_en — ru->en словарь для простых значений; сложные описания -> откат
    на русский в UI.
  - mints_en / notes_en — не заполняются (нужен источник перевода); откат на ru.

Достоверность (ручная валидация мусора, директива пользователя):
  - series_en — только при проверяемом совпадении с Krause subject:
    пересечение чисел-юбилеев (ru-серия vs en-subject) либо точное равенство
    нормализованных строк; subject чистится от 'Subject:'/'Obv:'/'Rev:' и
    обрывков парсера. Без совпадения — откат на ru.
  - nominal_en — перевод русского номинала С СОХРАНЕНИЕМ ЧИСЛА (число в записи
    точное; юнит через словарь с учётом ед./мн. числа). Krause-denom для
    номинала не используется: у части записей он «голый» (без числа) и даёт
    неточный результат. Перевод использует те же стандартные формы, что Krause.
  - metal_en — ru->en словарь (простые значения + составные); списки через ';'
    переводятся по частям; сложные описания -> откат на русский в UI.
  - mints_en / notes_en — не заполняются (нужен источник перевода); откат на ru.

Номинал переводится для всех записей с одиночным номиналом; multi_nominal-
артефакты (перечисления через запятую) и пустые — пропуск (откат на ru).

Режимы: python _fill_en.py           # dry-run + отчёт
        python _fill_en.py --apply   # применить
"""
import glob
import io
import json
import os
import re
import sys
from collections import Counter

if getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

sys.path.insert(0, HERE)
from _match_krause import (ISSUER_MAP, entry_years, load_index,  # noqa: E402
                           match_entry, norm_subject, subject_matches)
from _apply_krause import is_multi_nominal  # noqa: E402

# ---- перевод юнитов номинала (кириллица -> стандартная английская форма) ----
# базовая форма -> (ед.ч., мн.ч.); число из записи выбирает форму
UNIT_EN = {
    "рубль": ("ruble", "rubles"), "рубля": ("ruble", "rubles"),
    "рублей": ("ruble", "rubles"), "рубли": ("ruble", "rubles"),
    "копейка": ("kopek", "kopeks"), "копейки": ("kopek", "kopeks"),
    "копеек": ("kopek", "kopeks"),
    "гривна": ("hryvnia", "hryvnias"), "гривны": ("hryvnia", "hryvnias"),
    "гривень": ("hryvnia", "hryvnias"), "гривен": ("hryvnia", "hryvnias"),
    "копійка": ("kopiyka", "kopiyky"), "копійки": ("kopiyka", "kopiyky"),
    "копійок": ("kopiyka", "kopiyky"),
    "доллар": ("dollar", "dollars"), "доллара": ("dollar", "dollars"),
    "долларов": ("dollar", "dollars"),
    "цент": ("cent", "cents"), "цента": ("cent", "cents"),
    "центов": ("cent", "cents"),
    "карбованец": ("karbovanets", "karbovanets"),
    "карбованцев": ("karbovanets", "karbovanets"),
    "лев": ("lev", "leva"), "лева": ("lev", "leva"), "левов": ("lev", "leva"),
    "стотинка": ("stotinka", "stotinki"), "стотинки": ("stotinka", "stotinki"),
    "стотинок": ("stotinka", "stotinki"),
    "червонец": ("chervonets", "chervonets"),
    "полтинник": ("pultin", "pultin"),
    # латинские/прочие — нормализация регистра
    "eur": ("euro", "euro"), "euro": ("euro", "euros"),
}
# хвост-пояснение в скобках: «1 червонец (10 рублей)» -> юнит «червонец»
PAREN_TAIL = re.compile(r"\s*\([^)]*\)\s*$")
# юниты, уже латинские —保留 как есть (ниже регистр)
LATIN_KEEP = {
    "złoty": "zloty", "zloty": "zloty", "grosz": "grosz", "dram": "dram",
    "apsar": "apsar", "asper": "asper", "qindar": "qindar", "pul": "pul",
    "afghan": "afghani", "afghanis": "afghani", "lek": "lek", "leke": "lek",
    "lekë": "lek", "franga": "franc", "centavos": "centavos",
    "centimo": "centimo", "sucre": "sucre", "tenge": "tenge", "manat": "manat",
    "som": "som", "sum": "sum", "taka": "taka", "ngultrum": "ngultrum",
    "riel": "riel", "kip": "kip", "dong": "dong", "kip": "kip",
}

# ---- ru->en металл ----
# ключи — нижний регистр; составные типовые значения — точное совпадение.
# Сложные описания (биметалл с三层-дисками, покрытия, пробы) НЕ переводятся:
# откат на русский в UI.
METAL_EN = {
    "серебро": "silver", "золото": "gold", "платина": "platinum",
    "палладий": "palladium", "медь": "copper", "никель": "nickel",
    "цинк": "zinc", "сталь": "steel", "латунь": "brass", "бронза": "bronze",
    "мельхиор": "nickel silver", "нейзильбер": "neusilber",
    "алюминий": "aluminium",
    # составные (точное совпадение строки)
    "медно-никелевый сплав": "cupronickel",
    "сталь, плакированная медью": "copper-plated steel",
    "медь,никель": "copper, nickel",
    "никель, серебро, сталь": "nickel, silver, steel",
    # прочие типовые составные/иностранные значения (точное совпадение)
    "miedzionikiel (cuni)": "cupronickel",  # польск.: медно-никелевый
    "алюминиевая бронза": "aluminium bronze",
    "медно-цинковый сплав (латунь)": "copper-zinc alloy (brass)",
    "латунь, плакированная медью": "copper-clad brass",
}


def metal_en_ru(metal: str) -> str:
    """Перевод металла. Точное совпадение всего значения, иначе список через
    ';' или ',' — каждая часть из словаря; любая неизвестная часть -> пропуск
    всего значения (откат на ru в UI)."""
    s = (metal or "").strip()
    if not s:
        return ""
    t = METAL_EN.get(s.lower())
    if t:
        return t
    for sep in (";", ","):
        if sep not in s:
            continue
        parts = [p.strip() for p in s.split(sep)]
        out = []
        ok = len(parts) > 1
        for p in parts:
            pt = METAL_EN.get(p.lower())
            if not pt:
                ok = False
                break
            out.append(pt)
        if ok:
            return "; ".join(out)
    return ""


def parse_number(tok: str):
    t = tok.strip().replace(",", ".")
    if t == "½":
        return 0.5
    if t == "¼":
        return 0.25
    try:
        return float(t)
    except ValueError:
        return None


def nominal_en_ru(nominal: str) -> str:
    """Перевод русского/смешанного номинала с сохранением числа; "" если нельзя."""
    s = (nominal or "").strip()
    if not s:
        return ""
    # multi_nominal-артефакт (перечисление нескольких монет) — пропуск
    if is_multi_nominal(s):
        return ""
    # евро-формы: "€0,01", "€2,00", "0,01 €"
    m = re.match(r"^€\s*(\d+[.,]\d{2})$", s) or re.match(r"^(\d+[.,]\d{2})\s*€$", s)
    if m:
        val = float(m.group(1).replace(",", "."))
        if val < 1:
            cents = round(val * 100)
            return f"{cents} euro cent" if cents == 1 else f"{cents} euro cents"
        if val == int(val):
            return "1 euro" if val == 1 else f"{int(val)} euros"
        return f"{val} euro"
    # дробь/число + юнит (хвост-пояснение в скобках отбрасывается)
    m = re.match(r"^([½¼\d]+(?:[.,]\d+)?)\s+(.+)$", s)
    if not m:
        return ""
    ntok = m.group(1)
    n = parse_number(ntok)
    unit = PAREN_TAIL.sub("", m.group(2)).strip()
    if n is None:
        return ""
    num_out = ntok.replace(",", ".")  # англ. десятичная точка
    ul = unit.lower()
    if ul in UNIT_EN:
        sg, pl = UNIT_EN[ul]
        # ед.ч. при n==1 и при дробях 0<n<1 («½ cent», «half ruble»)
        form = sg if (n == 1 or 0 < n < 1) else pl
        return f"{num_out} {form}"
    if ul in LATIN_KEEP:
        return f"{num_out} {LATIN_KEEP[ul]}"
    # неизвестный юнит — пропуск (откат на ru)
    return ""


def pick_best_en(e, idx, name, countries, g):
    """Уверенный единственный кандидат для series_en; иначе None."""
    yrs = entry_years(e)
    scored = match_entry(e, idx, name, countries, group=g)
    if not scored and g == "circulating":
        scored2 = match_entry(e, idx, name, countries, group=g,
                              allow_commem=True)
        if scored2:
            scored = scored2
    overlap = [(ov, c) for ov, _t, c in scored if ov > 0]
    if not overlap:
        return None
    seen = set()
    uniq = []
    for ov, c in overlap:
        if c["ref"] not in seen:
            seen.add(c["ref"])
            uniq.append((ov, c))
    uniq.sort(key=lambda x: (-x[0], x[1]["ref"]))
    series = str(e.get("series") or "").strip()
    if series and len(uniq) > 1:
        matched = [u for u in uniq
                   if subject_matches(series, u[1].get("subject", ""))]
        if len(matched) == 1:
            return matched[0][1]
    if yrs and uniq[0][0] == len(yrs):
        top = [u for u in uniq if u[0] == uniq[0][0]]
        if len(top) == 1:
            return top[0][1]
    if len(uniq) == 1:
        return uniq[0][1]
    return None


def clean_subject(s: str) -> str:
    """Subject SCOWC -> чистый текст темы: без префикса 'Subject:',
    без хвостов описания сторон ('Obv:'/'Rev:'), без хвостовой пунктуации."""
    s = (s or "").strip()
    s = re.sub(r"\bSubject:\s*", "", s)
    s = re.split(r"\s+Obv:|\s+Rev:", s, flags=re.I)[0]
    return s.strip().rstrip(",;:-–—").strip()


def meaningful_subject(s: str) -> bool:
    """Осмысленный subject: >=10 символов и >=2 значимых слов.
    Отсекает обрывки парсера ('50th', 'Year of', 'The', 'Petro')."""
    if len(s) < 10:
        return False
    toks = [t for t in re.split(r"[^A-Za-z0-9]+", s) if len(t) > 2]
    return len(toks) >= 2


def series_en_validate(series_ru: str, subject_raw: str) -> str:
    """Гейт качества series_en (кириллица не матчится текстово с латиницей,
    поэтому проверка — по числам и точному равенству):

    Правило N: пересечение чисел (юбилей/год) в русской серии и английском
      subject — напр. '190-летие...' vs '190th Anniversary - Birth of'.
    Правило E: точное равенство нормализованных строк (латинские серии) —
      напр. 'Burgos Cathedral' vs 'Burgos Cathedral'.

    Без проверяемого совпадения серия НЕ проставляется (откат на ru)."""
    series_ru = (series_ru or "").strip()
    subj = clean_subject(subject_raw)
    if not series_ru or not meaningful_subject(subj):
        return ""
    if set(re.findall(r"\d+", series_ru)) & set(re.findall(r"\d+", subj)):
        return subj[:90]
    a, b = norm_subject(series_ru), norm_subject(subj)
    if len(a) >= 6 and a == b:
        return subj[:90]
    return ""


def main():
    apply_mode = "--apply" in sys.argv
    idx = load_index()
    plan = []
    stats = Counter()
    for p in sorted(glob.glob(REF + "\\*.json")):
        name = os.path.basename(p)[:-5]
        countries = ISSUER_MAP.get(name)
        d = json.load(open(p, encoding="utf-8"))
        for g in ("circulating", "commemorative"):
            for i, e in enumerate(d.get(g) or []):
                if (e.get("nominal_en") or "").strip() or \
                        (e.get("series_en") or "").strip():
                    stats["already"] += 1
                    continue
                ne = nominal_en_ru(e.get("nominal", ""))
                se = ""
                met = metal_en_ru(e.get("metal", ""))
                if countries:
                    best = pick_best_en(e, idx, name, countries, g)
                    if best:
                        se = series_en_validate(e.get("series", ""),
                                               best.get("subject", ""))
                if not ne and not se and not met:
                    stats["nothing"] += 1
                    continue
                plan.append((p, g, i, ne, se, met))
                if ne:
                    stats["nominal_en"] += 1
                if se:
                    stats["series_en"] += 1
                if met:
                    stats["metal_en"] += 1

    print("=== план Stage 1 v2 ===")
    by_cat = Counter()
    for p, g, i, ne, se, me in plan:
        by_cat[os.path.basename(p)[:-5]] += 1
    for name, n in by_cat.most_common():
        print(f"  {name:22} +{n}")
    print("\nстатистика:")
    for k, v in stats.most_common():
        print(f"  {k:14} {v}")

    print("\nпримеры nominal_en / metal_en:")
    shown = 0
    for p, g, i, ne, se, me in plan:
        if shown >= 15:
            break
        d = json.load(open(p, encoding="utf-8"))
        e = d[g][i]
        print(f"  {os.path.basename(p)[:-5]}[{g}#{i}] "
              f"ru={e.get('nominal','')!r} met={str(e.get('metal',''))[:24]!r}"
              f" -> en_nom={ne!r} en_met={me!r}")
        shown += 1

    print("\nВСЕ series_en (валидированные совпадения Krause):")
    for p, g, i, ne, se, me in plan:
        if not se:
            continue
        d = json.load(open(p, encoding="utf-8"))
        e = d[g][i]
        print(f"  {os.path.basename(p)[:-5]}[{g}#{i}] "
              f"ru_ser={str(e.get('series',''))[:44]!r:46} -> {se!r}")

    if apply_mode:
        by_path = {}
        for p, g, i, ne, se, me in plan:
            by_path.setdefault(p, []).append((g, i, ne, se, me))
        for path, items in by_path.items():
            d = json.load(open(path, encoding="utf-8"))
            for g, i, ne, se, me in items:
                t = d[g][i]
                if ne:
                    t["nominal_en"] = ne
                if se:
                    t["series_en"] = se
                if me:
                    t["metal_en"] = me
            with open(path, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
        print("\nприменено к файлам:", len(by_path))


if __name__ == "__main__":
    main()