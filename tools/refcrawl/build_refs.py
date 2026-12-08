# -*- coding: utf-8 -*-
"""Сборка справочных JSON стран из кэшированного wikitext (wiki/).

Правило проекта: извлекается только то, что написано на странице.
Пока реализован обработчик статей зоны евро («Монеты евро <страна>»):
таблица «Тираж» -> годы чеканки по номиналам (+ двора для Германии),
таблицы «Памятные монеты» -> памятные выпуски.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wikitable import parse_tables  # noqa: E402

WIKI_DIR = os.path.join(HERE, "wiki")
OUT_DIR = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

# суффикс заголовка статьи -> (issuer, issuer_ru, issuer_en)
EURO_META = {
    "Австрии": ("austria", "Австрия", "Austria"),
    "Андорры": ("andorra", "Андорра", "Andorra"),
    "Бельгии": ("belgium", "Бельгия", "Belgium"),
    "Ватикана": ("vatican", "Ватикан", "Vatican City"),
    "Германии": ("germany", "Германия", "Germany"),
    "Греции": ("greece", "Греция", "Greece"),
    "Ирландии": ("ireland", "Ирландия", "Ireland"),
    "Испании": ("spain", "Испания", "Spain"),
    "Италии": ("italy", "Италия", "Italy"),
    "Кипра": ("cyprus", "Кипр", "Cyprus"),
    "Латвии": ("latvia", "Латвия", "Latvia"),
    "Литвы": ("lithuania", "Литва", "Lithuania"),
    "Люксембурга": ("luxembourg", "Люксембург", "Luxembourg"),
    "Мальты": ("malta", "Мальта", "Malta"),
    "Монако": ("monaco", "Монако", "Monaco"),
    "Нидерландов": ("netherlands", "Нидерланды", "Netherlands"),
    "Португалии": ("portugal", "Португалия", "Portugal"),
    "Сан-Марино": ("sanmarino", "Сан-Марино", "San Marino"),
    "Словакии": ("slovakia", "Словакия", "Slovakia"),
    "Словении": ("slovenia", "Словения", "Slovenia"),
    "Финляндии": ("finland", "Финляндия", "Finland"),
    "Франции": ("france", "Франция", "France"),
    "Хорватии": ("croatia", "Хорватия", "Croatia"),
    "Эстонии": ("estonia", "Эстония", "Estonia"),
}

GERMAN_MINTS = {"A": "Берлин", "D": "Мюнхен", "F": "Штутгарт",
                "G": "Карлсруэ", "J": "Гамбург"}


def norm(s):
    return s.replace("\xa0", " ").replace("\u2009", " ").strip()


def load_tables(title, manifest):
    info = manifest[title]
    path = os.path.join(WIKI_DIR, info["file"])
    with open(path, encoding="utf-8") as f:
        return parse_tables(f.read())


def find_table(tables, *heading_parts):
    for t in tables:
        joined = " > ".join(t["headings"])
        if all(part in joined for part in heading_parts):
            return t
    return None


def compress_years(tokens):
    """Список годов -> строка с диапазонами ('1999—2005, 2008').
    Неванильные метки ('2005 SV') сохраняются как есть в конце."""
    plain = sorted({int(t) for t in tokens if re.fullmatch(r"\d{4}", t)})
    special = [t for t in tokens if not re.fullmatch(r"\d{4}", t)]
    parts = []
    if plain:
        start = prev = plain[0]
        for y in plain[1:]:
            if y == prev + 1:
                prev = y
                continue
            parts.append(f"{start}" if start == prev else f"{start}—{prev}")
            start = prev = y
        parts.append(f"{start}" if start == prev else f"{start}—{prev}")
    out = ", ".join(parts)
    if special:
        out = (out + "; " if out else "") + ", ".join(dict.fromkeys(special))
    return out


def mintage_value(cell):
    c = norm(cell).strip("'\"")
    if not c or c.startswith("—") or c.startswith("–"):
        return None
    return c


def build_euro(title, manifest):
    tables = load_tables(title, manifest)
    suffix = title.replace("Монеты евро ", "")
    issuer, ru, en = EURO_META[suffix]

    tir = find_table(tables, "Тираж")
    entries = []
    
    if tir is not None:
        headers = [norm(h) for h in tir["headers"]]
        
        # Determine column structure: Germany has extra МД column after Номинал
        has_mints = any(h.upper() == "МД" for h in headers)
        start_col = 2 if has_mints else 1
        
        denom_cols = list(range(start_col, len(headers)))
        nominals = {c: headers[c] for c in denom_cols}

        # Initialize collections per denomination
        years_by_denom = {c: [] for c in denom_cols}
        mints_by_denom = {c: set() for c in denom_cols}
        
        cur_year = None
        
        # Single pass through table rows
        for row in tir["rows"]:
            if not row or len(row) < 2:
                continue
                
            first = norm(row[0]).strip("'\"")
            
            # Check for year header (first cell starts with 4-digit year)
            m = re.match(r"^(\d{4})", first)
            if m:
                cur_year = m.group(1)
                mint_letter = norm(row[1]) if has_mints else ""
                
                # Process this row's data for all denominations
                for c in denom_cols:
                    idx = c
                    val = mintage_value(row[idx]) if idx < len(row) else None
                    
                    if val is not None:
                        years_by_denom[c].append(cur_year)
                        
                        if has_mints and mint_letter in GERMAN_MINTS:
                            mints_by_denom[c].add(mint_letter)
            
            # Continuation row (first cell is just the mint letter, no year)
            elif not first.startswith(tuple('0123456789')) and has_mints:
                mint_letter = norm(row[0])  # Mint letter IS in first column for continuation rows!
                if mint_letter in GERMAN_MINTS:
                    # Add this mint to ALL denominations that were active in this year
                    # In continuation rows, the МД column is gone, so shift indices by -1
                    for c in denom_cols:
                        idx = c - 1  # Shift left because МД column doesn't exist in these rows
                        val = mintage_value(row[idx]) if idx >= 0 and idx < len(row) else None
                        if val is not None:
                            mints_by_denom[c].add(mint_letter)
        
        # Build final entries with compressed years and sorted mints
        for c in denom_cols:
            ys = years_by_denom[c]
            if not ys:
                continue
            
            mints = []
            for letter in sorted(mints_by_denom[c]):
                mints.append(f"{letter} — {GERMAN_MINTS[letter]}")
            
            entries.append({
                "nominal": nominals[c],
                "years": compress_years(ys),
                "mints": mints,
                "metal": "",
                "catalog_numbers": "",
                "notes": "",
            })

    # памятные монеты: галерейные заголовки «год — тема» или таблица с колонками
    commemorative = []
    for t in tables:
        leaf = t["headings"][-1] if t["headings"] else ""
        joined = " > ".join(t["headings"])
        if "Памятн" not in joined or "Коллекцион" in leaf:
            continue
        headers = [norm(h) for h in t["headers"]]
        if headers and headers[0] in ("Монета", "Название"):
            # таблечный вид: строки [монета, дата, тема, описание]
            for row in t["rows"]:
                date_i = next((i for i, c in enumerate(row)
                               if re.search(r"\d{4}", c)), None)
                if date_i is None:
                    continue
                ym = re.search(r"(\d{4})", row[date_i])
                theme = next((c for c in row[date_i + 1:] if len(c) > 3), "")
                if ym and theme:
                    commemorative.append({
                        "nominal": "", "series": theme,
                        "years": ym.group(1), "mints": [],
                        "catalog_numbers": "", "notes": "",
                    })
        else:
            # галерейный вид: заголовки-подписи монет
            pending_year = None
            items = headers
            if not headers:
                # таблица без строки заголовков: подписи в первых ячейках строк
                items = []
                for row in t["rows"]:
                    cells = [c for c in row if c.strip()]
                    if cells:
                        items.append(cells[0])
            for i, h in enumerate(items):
                m = re.match(r"^(\d{4})\s*(?:[—–-]\s*)?(.*)$", h)
                if m and m.group(2).strip():
                    commemorative.append({
                        "nominal": "", "series": m.group(2).strip(),
                        "years": m.group(1), "mints": [],
                        "catalog_numbers": "", "notes": "",
                    })
                    pending_year = None
                elif re.fullmatch(r"\d{4}", h):
                    pending_year = h
                elif pending_year and h.strip():
                    commemorative.append({
                        "nominal": "", "series": h,
                        "years": pending_year, "mints": [],
                        "catalog_numbers": "", "notes": "",
                    })
                    pending_year = None

    notes = (f"Файл построен по статье ru.wikipedia «{title}»: таблица тиражей "
             "(годы чеканки по номиналам)" + (" и буква обозначения монетного двора"
             if find_table(tables, "Тираж") and any(
                 norm(h).upper() == "МД" for h in find_table(tables, "Тираж")["headers"])
             else "") + ". Металлы в статье не указаны.")
    country = {
        "issuer": issuer,
        "issuer_ru": ru,
        "issuer_en": en,
        "sources": [f"https://ru.wikipedia.org/wiki/{title.replace(' ', '_')}"],
        "catalog_number_structure": "",
        "circulating": entries,
        "commemorative": commemorative,
        "unstructured_notes": notes,
    }
    return issuer, country


def main():
    with open(os.path.join(WIKI_DIR, "manifest.json"), encoding="utf-8") as f:
        manifest = json.load(f)
    os.makedirs(OUT_DIR, exist_ok=True)
    written = []
    for title in manifest:
        if not title.startswith("Монеты евро "):
            continue
        suffix = title.replace("Монеты евро ", "")
        if suffix not in EURO_META:
            print(f"SKIP (нет меты): {title}")
            continue
        issuer, country = build_euro(title, manifest)
        path = os.path.join(OUT_DIR, f"{issuer}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(country, f, ensure_ascii=False, indent=1)
        written.append((issuer, len(country["circulating"]),
                        len(country["commemorative"])))
    for issuer, n_circ, n_comm in sorted(written):
        print(f"{issuer}: circulating={n_circ} commemorative={n_comm}")
    print(f"total files: {len(written)} -> {OUT_DIR}")


if __name__ == "__main__":
    main()