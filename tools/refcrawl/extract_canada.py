# -*- coding: utf-8 -*-
"""Канада: reference JSON из открытого датасета Royal Canadian Mint
(Robby955/canadian-coin-database, coins.json — 5791 записей, 1858—2026).

circulating: category='circulation', группировка по номиналам.
commemorative: тематические серии (collectible/bullion/subscription с series),
   остальное (серии-наборы и series=None) — группировка по номиналам.
"""
import json
import re
from collections import defaultdict

from onm_common import REF_DIR, compress_years, save_ref, add_source

SRC = r"E:\CoinDetailCompare\tools\opennumismat_catalogs\canadian_coins.json"

METAL_EXTRA = {
    "copper": "медь",
    "nickel": "никель",
    "platinum": "платина",
    "palladium": "палладий",
    "bi-metallic": "биметалл",
}

# серии-наборы (не тематические) — такие строки группируем по номиналу
SET_TYPES = {"Uncirculated Set (Proof-Like)", "Specimen Set", "Proof Set",
             "Bullion", "Celebration Gift Sets"}

DEN_RU = {
    "1/2 cent": "½ цента",
    "1 cent": "1 цент",
    "3 cents": "3 цента",
    "5 cents": "5 центов",
    "10 cents": "10 центов",
    "20 cents": "20 центов",
    "25 cents": "25 центов",
    "50 cents": "50 центов",
    "1 dollar": "1 доллар",
    "2 dollars": "2 доллара",
    "1 sovereign": "1 соверен",
}


def plural(n, forms):
    """forms = (1, 2-4, 5+) по русским правилам."""
    if n % 10 == 1 and n % 100 != 11:
        return forms[0]
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return forms[1]
    return forms[2]


def nominal_ru(den):
    den = (den or "").strip()
    if den in DEN_RU:
        return DEN_RU[den]
    m = re.fullmatch(r"\$([\d.,]+)", den)
    if m:
        raw = m.group(1).replace(",", ".")
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", raw):  # «2.500» — тысячи
            n = int(raw.replace(".", ""))
            return f"{n} {plural(n, ('доллар', 'доллара', 'долларов'))}"
        num = raw[:-2] if raw.endswith(".0") else raw
        try:
            val = float(num)
        except ValueError:
            return den
        if val == int(val):
            n = int(val)
            return f"{n} {plural(n, ('доллар', 'доллара', 'долларов'))}"
        return f"{num.replace('.', ',')} доллара"
    m = re.fullmatch(r"([\d.,]+) dollars", den)
    if m:
        raw = m.group(1).replace(",", ".")
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", raw):  # «2.500» — тысячи
            n = int(raw.replace(".", ""))
            return f"{n} {plural(n, ('доллар', 'доллара', 'долларов'))}"
        num = raw[:-2] if raw.endswith(".0") else raw
        try:
            val = float(num)
        except ValueError:
            return den
        if val == int(val):
            n = int(val)
            return f"{n} {plural(n, ('доллар', 'доллара', 'долларов'))}"
        return f"{num.replace('.', ',')} доллара"
    # «2,500» / «1,250» — тысячи долларов (датасет omit '$')
    m = re.fullmatch(r"([\d]{1,3}(?:,\d{3})+)", den)
    if m:
        n = int(m.group(1).replace(",", ""))
        return f"{n} {plural(n, ('доллар', 'доллара', 'долларов'))}"
    return None  # нераспознано (rand/roubles — ошибки датасета)


def metal_ru(raw):
    if not raw:
        return ""
    key = raw.strip().lower()
    if key in METAL_EXTRA:
        return METAL_EXTRA[key]
    if key == "other":
        return ""
    from onm_common import METAL_RU
    return METAL_RU.get(key, raw.strip())


def fmt_int(n):
    return f"{n:,}".replace(",", " ")


def mintage_note(rows):
    vals = [r["mintage"] for r in rows if r.get("mintage")]
    if not vals:
        return ""
    lo, hi = min(vals), max(vals)
    if lo == hi:
        return f"Тираж {fmt_int(lo)} шт."
    return f"Тиражи {fmt_int(lo)}—{fmt_int(hi)} шт."


def main():
    with open(SRC, encoding="utf-8") as f:
        coins = json.load(f)

    # --- circulating ---
    circ_groups = defaultdict(list)
    for c in coins:
        if c["category"] == "circulation":
            circ_groups[c["denomination"]].append(c)

    circulating = []
    skipped_den = set()
    for den, rows in sorted(circ_groups.items(), key=lambda kv: min(r["year"] for r in kv[1])):
        nom = nominal_ru(den)
        if not nom:
            skipped_den.add(den)
            continue
        metals = sorted({metal_ru(r.get("metal")) for r in rows if metal_ru(r.get("metal"))})
        years = compress_years([r["year"] for r in rows if r.get("year")])
        note = mintage_note(rows)
        circulating.append({
            "nominal": nom,
            "years": years,
            "mints": [],
            "metal": ", ".join(metals),
            "catalog_numbers": "",
            "notes": note,
        })

    # --- commemorative: тематические серии + fallback по номиналу ---
    thematic = defaultdict(list)
    fallback = defaultdict(list)
    for c in coins:
        if c["category"] == "circulation":
            continue
        den = c.get("denomination")
        nom = nominal_ru(den) if den else None
        ser = c.get("series")
        if ser and ser not in SET_TYPES and nom:
            thematic[ser].append(c)
        elif nom:
            fallback[nom].append(c)
        elif den:
            skipped_den.add(den)

    commemorative = []
    for ser, rows in sorted(thematic.items(), key=lambda kv: min(r["year"] for r in kv[1] if r.get("year"))):
        years_list = [r["year"] for r in rows if r.get("year")]
        metals = sorted({metal_ru(r.get("metal")) for r in rows if metal_ru(r.get("metal"))})
        noms = sorted({nominal_ru(r["denomination"]) for r in rows
                       if nominal_ru(r.get("denomination"))})
        note = mintage_note(rows)
        commemorative.append({
            "nominal": ", ".join(noms),
            "series": ser,
            "years": compress_years(years_list),
            "mints": [],
            "metal": ", ".join(metals),
            "catalog_numbers": "",
            "notes": note,
        })
    for nom, rows in sorted(fallback.items(), key=lambda kv: min(r["year"] for r in kv[1] if r.get("year"))):
        years_list = [r["year"] for r in rows if r.get("year")]
        metals = sorted({metal_ru(r.get("metal")) for r in rows if metal_ru(r.get("metal"))})
        note = mintage_note(rows)
        commemorative.append({
            "nominal": nom,
            "series": "",
            "years": compress_years(years_list),
            "mints": [],
            "metal": ", ".join(metals),
            "catalog_numbers": "",
            "notes": note,
        })

    ref = {
        "issuer": "canada",
        "issuer_ru": "Канада",
        "issuer_en": "Canada",
        "sources": [
            "Royal Canadian Mint open data: github.com/Robby955/canadian-coin-database (coins.json, 5791 записей)",
        ],
        "catalog_number_structure": "",
        "circulating": circulating,
        "commemorative": commemorative,
        "unstructured_notes": (
            "Файл построен по открытому датасету Royal Canadian Mint (JSON, 1858—2026). "
            "Оборотные монеты сгруппированы по номиналам; памятные — по тематическим сериям "
            "(Maple Leaf Forever, Lunar Year Series и др.), остальное — по номиналам. "
            "Данные о дворах и каталожных номерах в источнике отсутствуют."
        ),
    }
    if skipped_den:
        ref["unstructured_notes"] += f" Пропущены нераспознанные номиналы: {', '.join(sorted(skipped_den))}."

    save_ref("canada.json", ref)


if __name__ == "__main__":
    main()