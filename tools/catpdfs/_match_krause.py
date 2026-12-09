# -*- coding: utf-8 -*-
"""Матчинг reference-каталогов с каталогами SCOWC (Krause/Craig/Yakushkin).

Для каждой записи справочника ищет кандидатов в распарсенных PDF-томах:
  страна (ISSUER_MAP) + юнит номинала (UNIT_MAP) + число + пересечение годов.

РЕЗУЛЬТАТ — только отчёт для ручной валидации (_match_review.txt):
  EXACT  — единственный кандидат с пересечением годов;
  AMBIG  — несколько кандидатов (нужен ручной выбор);
  NOYEAR — кандидаты есть, но годов для сверки нет;
  NONE   — совпадений нет.

Применение — отдельным скриптом после ручной проверки.

Использование: python _match_krause.py [--catalog имя] [--out файл]
"""
import glob
import io
import json
import os
import re
import sys

if getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"
# CWC (cwc_1901_p.json) ИСКЛЮЧЁН из матчинга: иная разметка — таблицы дат
# захватывают годы эр-предшественников (марки/франки/меновые годы для
# евро-номиналов), даты недостоверны. Оставлен только как источник future work.
VOLUMES = [
    os.path.join(HERE, "scowc_1801_1900.json"),
    os.path.join(HERE, "scowc_1901_2000.json"),
    os.path.join(HERE, "scowc_2001_p.json"),
    # NACAP (North American Coins & Prices 28e) — та же нумерация Краузе KM#,
    # покрывает USA/Canada/Mexico; закрывает дыры catalog_numbers, которых нет
    # в томах SCOWC. Только для каталогов usa/canada (и mexico, если появится).
    os.path.join(HERE, "nacap_2019.json"),
]

# каталог-справочник -> разделы SCOWC (нормализованные имена стран)
ISSUER_MAP = {
    "afghanistan": ["AFGHANISTAN"],
    "albania": ["ALBANIA"],
    "algeria": ["ALGERIA", "ALGERIA ALGIERS"],
    "andorra": ["ANDORRA"],
    "angola": ["ANGOLA"],
    "argentina": ["ARGENTINA"],
    "armenia": ["ARMENIA"],
    "austria": ["AUSTRIA"],
    "belgium": ["BELGIUM"],
    "bulgaria": ["BULGARIA"],
    "canada": ["CANADA"],
    "croatia": ["CROATIA"],
    "cyprus": ["CYPRUS"],
    "estonia": ["ESTONIA"],
    "finland": ["FINLAND"],
    "france": ["FRANCE"],
    "germany": ["GERMANY - FEDERAL REPUBLIC", "GERMANY - EMPIRE"],
    "greece": ["GREECE"],
    "ireland": ["IRELAND REPUBLIC"],
    "italy": ["ITALY"],
    "latvia": ["LATVIA"],
    "lithuania": ["LITHUANIA"],
    "luxembourg": ["LUXEMBOURG"],
    "malta": ["MALTA"],
    "monaco": ["MONACO"],
    "netherlands": ["NETHERLANDS"],
    "poland": ["POLAND"],
    "portugal": ["PORTUGAL"],
    "russia": ["RUSSIA"],
    "sanmarino": ["SAN MARINO"],
    "slovakia": ["SLOVAKIA"],
    "slovenia": ["SLOVENIA"],
    "spain": ["SPAIN"],
    "sssr": ["RUSSIA"],  # советские монеты — в разделе RUSSIA (проверить!)
    "ukraine": ["UKRAINE"],
    "usa": ["UNITED STATES"],
    "vatican": ["VATICAN CITY"],
}

# наш юнит (нижний регистр) -> ключевые слова в denom SCOWC (верхний регистр)
UNIT_MAP = {
    "afghanistan": {"afghan": ["AFGHANI"], "afghanis": ["AFGHANI"],
                    "pul": ["PUL"]},
    "albania": {"lekë": ["LEK", "LEKE"], "lek": ["LEK", "LEKE"],
                "leke": ["LEK", "LEKE"], "qindar": ["QINDAR", "QINDARË"],
                "franga": ["FRANGA", "FRANCA"]},
    "algeria": {"asper": ["ASPER"]},
    "argentina": {"centavos": ["CENTAVOS", "CENTAVO"],
                  "peso": ["PESO"]},
    "armenia": {"dram": ["DRAM"]},
    # тома используют оба написания: ед.ч. STOTINKA, мн.ч. STOTINKI (1801-1900/1901-2000)
    "bulgaria": {"лев": ["LEV"], "лева": ["LEV"], "левов": ["LEV"],
                 "стотинка": ["STOTINKA", "STOTINCI", "STOTINKI"],
                 "стотинки": ["STOTINKA", "STOTINCI", "STOTINKI"],
                 "стотинок": ["STOTINKA", "STOTINCI", "STOTINKI"]},
    "canada": {"доллар": ["DOLLAR"], "доллара": ["DOLLAR"],
               "долларов": ["DOLLAR"], "цент": ["CENT"],
               "цента": ["CENT"], "центов": ["CENT"]},
    "poland": {"złoty": ["ZLOTY", "ZLOTO"], "grosz": ["GROSZ", "GROSZY"]},
    "russia": {"рубль": ["RUBLE", "ROUBLE"], "рубля": ["RUBLE", "ROUBLE"],
               "рублей": ["RUBLE", "ROUBLE"], "рубли": ["RUBLE", "ROUBLE"],
               "копейка": ["KOPEK", "KOPECK"], "копейки": ["KOPEK", "KOPECK"],
               "копеек": ["KOPEK", "KOPECK"],
               "червонец": ["CHERVONETZ", "CHERVONETS"],
               "полтинник": ["POULTIN", "POLUTIN", "50 KOPEK"]},
    "sssr": {"рубль": ["RUBLE", "ROUBLE"], "рубля": ["RUBLE", "ROUBLE"],
             "рублей": ["RUBLE", "ROUBLE"], "копейка": ["KOPEK", "KOPECK"],
             "копейки": ["KOPEK", "KOPECK"], "копеек": ["KOPEK", "KOPECK"],
             "червонец": ["CHERVONETZ", "CHERVONETS"],
             "полтинник": ["POULTIN", "POLUTIN", "50 KOPEK"]},
    "ukraine": {"гривна": ["HRIVNA", "HRYVNIA", "HRYVEN", "HRYVNI", "GRIVN"],
                "гривны": ["HRIVNA", "HRYVNIA", "HRYVEN", "HRYVNI", "GRIVN"],
                "гривень": ["HRIVNA", "HRYVNIA", "HRYVEN", "HRYVNI", "GRIVN"],
                "гривен": ["HRIVNA", "HRYVNIA", "HRYVEN", "HRYVNI", "GRIVN"],
                "карбованцев": ["KARBOVANETS", "KARBOVANTS", "KARBON"],
                "карбованец": ["KARBOVANETS", "KARBOVANTS", "KARBON"],
                "копійка": ["KOPIYKA"], "копійки": ["KOPIYKY", "KOPIYOK"],
                "копійок": ["KOPIYOK", "KOPIYKY"]},
    # США: номиналы заданы секциями-заголовками (CENT/DIME/QUARTER/HALF DOLLAR/
    # DOLLAR), а не числом в denom. Маппинг юнита -> список denom-ключей,
    # которые считаются эквивалентными данному юниту.
    "usa": {
        "доллар": ["DOLLAR"],
        "цент": ["CENT"],
        "цента": ["CENT"],
        "центов": ["CENT", "DIME", "QUARTER", "HALF DOLLAR"],
        "доллара": ["DOLLAR"],
        "долларов": ["DOLLAR"],
    },
}

# denom-секции США -> значение в центах (для строгого сравнения с номиналом)
USA_DENOM_CENTS = {
    "CENT": 1, "DIME": 10, "QUARTER": 25, "HALF DOLLAR": 50, "DOLLAR": 100,
}

# euro-каталоги: номиналы вида €0,01 / 2 EUR / "1 eur" -> точный разбор denom
def euro_denom_match(denom: str, val: float) -> bool:
    """SCOWC denom для евро: 'EURO CENT'/'N EURO CENT' (центы),
    'EURO'/'N EURO' ( целые). Точное совпадение, без подстрок."""
    d = denom.strip().upper()
    if val < 1:
        cents = int(round(val * 100))
        m = re.match(r"^(\d+)?\s*EURO\s+CENT$", d)
        if not m:
            return False
        dn = int(m.group(1)) if m.group(1) else 1
        return dn == cents
    m = re.match(r"^(\d+)?\s*EURO$", d)
    if not m:
        return False
    dn = int(m.group(1)) if m.group(1) else 1
    return dn == val

NOM_RE = re.compile(r"^(\d+(?:[.,]\d+)?)\s+(.+)$")
FRAC_RE = re.compile(r"^(\d+)/(\d+)\s+(.+)$")
EUR_RE = re.compile(r"^€\s*(\d+(?:[.,]\d+)?)$")
EUR_RE_T = re.compile(r"^(\d+(?:[.,]\d+)?)\s*€$")  # формат "0,01 €" (символ сзади)
YEAR_RE = re.compile(r"(1[89]\d{2}|20\d{2})")
# юниты-евро в написаниях "N eur"/"N euro"/"N €" -> значение евро
EURO_UNITS = {"eur", "euro", "евро", "e", "€"}
PAREN_RE = re.compile(r"\s*\([^)]*\)\s*$")  # хвост-пояснение "(10 рублей)"


def sh_to_ad(sh: int) -> int:
    """Солнечная хиджра -> примерный AD год (SH + 621, ±1)."""
    return sh + 621


def ah_to_ad(ah: int) -> int:
    """Лунная хиджра -> примерный AD год начала (AH + 622, ±1)."""
    return ah + 622


def date_years(d: str) -> set:
    """Годы из дат-токена SCOWC с конверсией SH/AH в примерные AD (строки)."""
    out = set()
    for y in YEAR_RE.findall(d):
        out.add(y)
    m = re.match(r"^SH\(?\d{2,4}\)?", d)
    if m:
        sh = int(re.sub(r"\D", "", m.group(0)))
        out.add(str(sh_to_ad(sh)))
    m = re.match(r"^(?:AH|BH)\(?\d{2,4}\)?", d)
    if m:
        ah = int(re.sub(r"\D", "", m.group(0)))
        out.add(str(ah_to_ad(ah)))
    return out


def norm_country(c: str) -> str:
    return re.sub(r"\s+", " ", (c or "").upper()).strip()


def load_index():
    """country -> list of entries (все тома)."""
    idx = {}
    for vp in VOLUMES:
        if not os.path.exists(vp):
            continue
        vol = os.path.basename(vp)[:-5]
        d = json.load(open(vp, encoding="utf-8"))
        for e in d["entries"]:
            c = norm_country(e.get("country"))
            if not c:
                continue
            e2 = dict(e)
            e2["_vol"] = vol
            idx.setdefault(c, []).append(e2)
    return idx


def parse_nominal(nom: str):
    """-> (число|None, юнит-хвост lower|None, euro_значение|None).

    Поддерживает дроби ("1/2 копейки" -> 0.5) и хвост-пояснения в скобках
    ("1 червонец (10 рублей)" -> юнит "червонец")."""
    nom = (nom or "").strip()
    m = EUR_RE.match(nom) or EUR_RE_T.match(nom)
    if m:
        return None, None, float(m.group(1).replace(",", "."))
    m = FRAC_RE.match(nom)
    if m:
        try:
            val = float(m.group(1)) / float(m.group(2))
        except ZeroDivisionError:
            return None, None, None
        unit = PAREN_RE.sub("", m.group(3)).strip().lower()
        return val, unit, None
    m = NOM_RE.match(nom)
    if m:
        try:
            num = float(m.group(1).replace(",", "."))
        except ValueError:
            return None, None, None
        unit = PAREN_RE.sub("", m.group(2)).strip().lower()
        if unit in EURO_UNITS:
            return None, None, num  # "1 eur"/"2 euro" -> euro-значение
        return num, unit, None
    return None, None, None


def entry_years(e) -> set:
    y = e.get("years")
    if isinstance(y, list):
        s = " ".join(str(x) for x in y)
    else:
        s = str(y or "")
    return set(YEAR_RE.findall(s))


def denom_has_num(denom: str):
    """Число из начала номинала SCOWC.
    '5 ROUBLES'->5, '1/2 LEK'->0.5, '2-1/2 AFGHANIS'->2.5, 'ROUBLE'/'KOPEK'
    (без числа) -> 1.0 (номинал-единица), диапазон '10-20' -> None."""
    d = (denom or "").strip()
    m = re.match(r"^(\d+(?:-\d+)?(?:/\d+)?)\b", d)
    if not m:
        return 1.0  # номинал без числа = 1 единица ("ROUBLE", "PUL", "KOPEK")
    tok = m.group(1)
    if "-" in tok and "/" not in tok:
        return None  # диапазон — не определяем
    val = 0.0
    for part in tok.split("-"):
        if "/" in part:
            a, b = part.split("/")
            try:
                val += float(a) / float(b)
            except ZeroDivisionError:
                return None
        else:
            val += float(part)
    return val


# Гавайский раздел (том 1801-1900, стр. 1222-1223) атрибутирован как UNITED
# STATES (слитые заголовки, секция <2 страниц) — вручную проверено: это не
# США, исключаем эти страницы из USA-матчинга.
USA_HAWAII_EXCLUDE = {("scowc_1801_1900", p) for p in range(1222, 1224)}


def norm_subject(s: str) -> str:
    """Нормализация для сравнения серий/тем: верхний регистр, без пунктуации."""
    s = re.sub(r"[^A-Za-z0-9 ]+", " ", (s or "").upper())
    return re.sub(r"\s+", " ", s).strip()


def subject_matches(series: str, subject: str) -> bool:
    """Совпадение серии записи со subject-текстом записи SCOWC.

    Короткая серия (<=3 значимых слов) — точное вхождение; длинная — по
    самому длинному токену (напр. 'Delaware', 'Abraham Lincoln'). Работает
    для латинских написаний; кириллица против английского не матчится
    (такие записи остаются на ручной разбор)."""
    a, b = norm_subject(series), norm_subject(subject)
    if not a or not b:
        return False
    if a in b or b in a:
        return True
    ta = [t for t in a.split() if len(t) > 3]
    tb = [t for t in b.split() if len(t) > 3]
    if not ta or not tb:
        return False
    longest = max(ta, key=len)
    return any(longest in t or t in longest for t in tb)


def match_entry(e, idx, catalog, countries, group="circulating",
                allow_commem=False):
    """Подбор кандидатов для записи reference-каталога.

    group — раздел справочника ("circulating"/"commemorative"): оборотные
    монеты ищутся только среди записей томов БЕЗ Subject (оборотные серии),
    памятные — среди всех. Отсекает серебряные тематические серии
    («Subject: Golden Eagle» и т.п.) от оборотных номиналов.

    allow_commem=True — второй проход: не фильтровать памятные записи по
    группе (для записей справочника, помеченных как circulating, но являющихся
    памятками — напр. state quarters США)."""
    num, unit, euro_val = parse_nominal(e.get("nominal"))
    years = entry_years(e)
    cands = []
    for cname in countries:
        for cand in idx.get(cname, []):
            denom = (cand.get("denom") or "").upper()
            if not denom:
                continue
            if catalog == "usa" and (cand.get("_vol"), cand.get("page")) \
                    in USA_HAWAII_EXCLUDE:
                continue
            # групповая фильтрация: circulating — только записи без «Subject:»
            if group == "circulating" and cand.get("commemorative") \
                    and not allow_commem:
                continue
            # юнит/евро-фильтр
            if euro_val is not None:
                if not euro_denom_match(denom, euro_val):
                    continue
            else:
                umap = UNIT_MAP.get(catalog, {})
                kws = None
                if unit:
                    # точное совпадение юнита приоритетно (иначе «центов»
                    # схватит ключ «цент» и потеряет DIME/QUARTER)
                    if unit in umap:
                        kws = umap[unit]
                    else:
                        for u, ks in umap.items():
                            if unit.startswith(u) or u.startswith(unit):
                                kws = ks
                                break
                if not kws or not any(k in denom for k in kws):
                    continue
            # число номинала
            # США: bare-секции (CENT/DIME/QUARTER/HALF DOLLAR/DOLLAR) без числа
            # — строгое сравнение в центах через USA_DENOM_CENTS; denom с числом
            # ("5 CENTS", "10 CENTS") — обычное сравнение числа.
            if catalog == "usa" and num is not None:
                dc = USA_DENOM_CENTS.get(denom.strip())
                if dc is not None:
                    if unit in ("доллар", "доллара", "долларов"):
                        want_cents = int(round(num * 100))
                    else:
                        want_cents = int(round(num))
                    if want_cents != dc:
                        continue
                    cands.append(cand)
                    continue
            dnum = denom_has_num(denom)
            if num is not None and dnum is not None and num != dnum:
                continue
            if euro_val is not None and dnum is not None:
                # для центов в denom число = количество центов ("2 EURO CENT"->2)
                want = int(round(euro_val * 100)) if euro_val < 1 else euro_val
                if want != dnum:
                    continue
            cands.append(cand)
    # Дедупликация по ref (строка каталожного номера). Один KM#/Y#/C# — это одна
    # и та же запись Краузе/Якушкина НЕЗАВИСИМО от тома/источника: SCOWC и NACAP
    # используют идентичную нумерацию Краузе, поэтому один и тот же KM# в разных
    # томах — одна монета (объединяем даты, а не плодим ложный tie). Разные
    # монеты имеют разные ref-строки (разный префикс/номер/суффикс варианта).
    by_key: dict[str, dict] = {}
    for c in cands:
        key = c["ref"]
        if key in by_key:
            merged = by_key[key]
            merged["dates"] = sorted(set(merged.get("dates") or [])
                                     | set(c.get("dates") or []))
        else:
            by_key[key] = dict(c)
    cands = list(by_key.values())
    # Subject-дизамбигация: если у записи справочника есть серия и несколько
    # кандидатов, сужаем до тех, чей subject совпадает с серией (напр. штат
    # "Delaware" -> KM#293 среди всех 1999 quarters). Консервативно: сужаем
    # ТОЛЬКО если нашлось хотя бы одно subject-совпадение (иначе оставляем всех —
    # годовой матчинг как раньше). Разрешает AMBIG серийных/памятных записей.
    ser = e.get("series")
    if ser and len(cands) > 1:
        matched = [c for c in cands
                   if subject_matches(ser, c.get("subject", ""))]
        if matched:
            cands = matched
    # ранжирование по пересечению годов (с конверсией SH/AH -> примерный AD)
    scored = []
    for c in cands:
        cy = set()
        for dt in c.get("dates") or []:
            cy |= date_years(dt)
        # памятные монеты — конкретные выпуски; кандидат с очень широким
        # диапазоном дат (bullion/типовая серия, напр. Silver Eagle 2001-2017)
        # не может быть конкретной памяткой -> исключаем при group=commemorative.
        if group == "commemorative" and years:
            cy_int = {int(y) for y in cy}
            if cy_int:
                span = max(cy_int) - min(cy_int)
                entry_span = (max(int(y) for y in years)
                              - min(int(y) for y in years)) if len(years) >= 2 else 0
                # кандидат шире записи в разы и сам по себе многолетний — не памятка
                if span > 12 and span > max(entry_span, 1) * 3:
                    continue
        if years and cy:
            overlap = len(years & cy)
            tier = "EXACT" if overlap else "NOYEAR"
        elif not years or not cy:
            tier = "NOYEAR"
        else:
            tier = "AMBIG"
        scored.append((overlap if (years and cy) else -1, tier, c))
    scored.sort(key=lambda x: -x[0])
    return scored


def main():
    args = sys.argv[1:]
    only = None
    out_path = os.path.join(HERE, "_match_review.txt")
    if "--catalog" in args:
        only = args[args.index("--catalog") + 1]
    if "--out" in args:
        out_path = args[args.index("--out") + 1]

    idx = load_index()
    files = sorted(glob.glob(REF + "\\*.json"))
    if only:
        files = [f for f in files if os.path.basename(f)[:-5] == only]

    stats = {}
    with open(out_path, "w", encoding="utf-8") as f:
        for p in files:
            name = os.path.basename(p)[:-5]
            countries = ISSUER_MAP.get(name)
            if not countries:
                continue
            d = json.load(open(p, encoding="utf-8"))
            f.write(f"\n########## {name} -> {countries} ##########\n")
            cnt = {"EXACT": 0, "AMBIG": 0, "NOYEAR": 0, "NONE": 0}
            for g in ("circulating", "commemorative"):
                for i, e in enumerate(d.get(g) or []):
                    scored = match_entry(e, idx, name, countries, group=g)
                    if not scored:
                        tier = "NONE"
                    else:
                        # EXACT только если ЕДИНСТВЕННЫЙ кандидат с пересечением
                        # годов; несколько — AMBIG (нужен ручной выбор/перечень)
                        best_ov = scored[0][0]
                        if best_ov > 0:
                            n_overlap = sum(1 for s in scored if s[0] == best_ov)
                            tier = "EXACT" if n_overlap == 1 else "AMBIG"
                        else:
                            tier = "NOYEAR"
                    cnt[tier] += 1
                    if tier == "NONE":
                        continue
                    f.write(f"\n[{g}#{i}] {e.get('nominal','')!r} "
                            f"years={str(e.get('years',''))[:40]!r}\n")
                    shown = 0
                    for ov, t, c in scored:
                        if shown >= 6:
                            f.write(f"    ... ещё {len(scored)-shown}\n")
                            break
                        f.write(f"    [{t}] {c['ref']} {c['denom'][:34]:34} "
                                f"p{c['page']} dates={','.join(c.get('dates') or [])[:40]}\n")
                        shown += 1
            stats[name] = cnt
            f.write(f"\n--- {name}: EXACT={cnt['EXACT']} AMBIG={cnt['AMBIG']} "
                    f"NOYEAR={cnt['NOYEAR']} NONE={cnt['NONE']}\n")

    print("=== сводка ===")
    for name, cnt in stats.items():
        tot = sum(cnt.values())
        print(f"{name:22} EXACT={cnt['EXACT']:>4} AMBIG={cnt['AMBIG']:>4} "
              f"NOYEAR={cnt['NOYEAR']:>4} NONE={cnt['NONE']:>4} (всего {tot})")


if __name__ == "__main__":
    main()