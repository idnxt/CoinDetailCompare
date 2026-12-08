# -*- coding: utf-8 -*-
"""Извлечение данных из polskich и российских каталогов OpenNumismat."""
import sqlite3
import json
import os
from collections import defaultdict

CATALOG_DIR = r"E:\CoinDetailCompare\tools\opennumismat_catalogs"
OUT_DIR = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

def compress_years(year_list):
    """Список годов -> строка с диапазонами."""
    years = sorted(set(int(y) for y in year_list if str(y).isdigit()))
    if not years:
        return ""
    
    parts = []
    start = prev = years[0]
    for y in years[1:]:
        if y == prev + 1:
            prev = y
            continue
        parts.append(f"{start}" if start == prev else f"{start}—{prev}")
        start = prev = y
    parts.append(f"{start}" if start == prev else f"{start}—{prev}")
    
    return ", ".join(parts)

def extract_poland():
    """Извлечь польские монеты."""
    db_path = os.path.join(CATALOG_DIR, "polish_coins.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("""
        SELECT title, value, unit, year, material, mintage, mint
        FROM coins
        WHERE country = 'Polska'
        ORDER BY value, year
    """)
    
    coins = [dict(row) for row in cursor.fetchall()]
    print(f"Poland: {len(coins)} coins")
    
    # Группируем по номиналу
    by_nominal = defaultdict(list)
    for coin in coins:
        nominal = f"{coin['value']} {coin['unit']}".strip()
        by_nominal[nominal].append(coin)
    
    circulating = []
    for nominal, coin_list in sorted(by_nominal.items()):
        years = [c["year"] for c in coin_list if c["year"]]
        mints = list(set(c["mint"] for c in coin_list if c["mint"]))
        
        circulating.append({
            "nominal": nominal,
            "years": compress_years(years),
            "mints": mints,
            "metal": coin_list[0].get("material") or "",
            "catalog_numbers": "",
            "notes": "",
        })
    
    reference = {
        "issuer": "poland",
        "issuer_ru": "Польша",
        "issuer_en": "Poland",
        "sources": ["OpenNumismat polish_coins.db"],
        "catalog_number_structure": "",
        "circulating": circulating,
        "commemorative": [],
        "unstructured_notes": f"Extracted from OpenNumismat Polish catalog ({len(coins)} coins).",
    }
    
    out_path = os.path.join(OUT_DIR, "poland.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(reference, f, ensure_ascii=False, indent=1)
    
    print(f"  Generated poland.json: {len(circulating)} denominations")
    conn.close()

def extract_russia_commemorative():
    """Извлечь российские памятные монеты."""
    db_path = os.path.join(CATALOG_DIR, "russia_commemorative.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("""
        SELECT title, value, unit, year, material, mintage, mint, catalognum1
        FROM coins
        WHERE country = 'Россия'
        ORDER BY year, value
    """)
    
    coins = [dict(row) for row in cursor.fetchall()]
    print(f"Russia commemorative: {len(coins)} coins")
    
    # Группируем по номиналу и году
    by_nominal_year = defaultdict(list)
    for coin in coins:
        key = (coin["value"], coin["year"])
        by_nominal_year[key].append(coin)
    
    # Извлекаем памятные монеты (группируем по теме из title)
    commemorative = []
    seen_series = set()
    
    for coin in coins:
        # Извлекаем тему из названия (убираем номинал и год)
        title = coin["title"]
        # Простое извлечение: берём часть после года
        parts = title.split()
        if len(parts) >= 3:
            # Пробуем найти год в названии
            year_str = str(coin["year"])
            idx = title.find(year_str)
            if idx != -1:
                theme = title[idx + len(year_str):].strip()
                # Убираем обозначение монетного двора в конце
                theme = theme.rsplit(" ", 1)[0] if theme.endswith(("ЛМД", "ММД", "СПБ")) else theme
                
                if theme and theme not in seen_series:
                    seen_series.add(theme)
                    
                    commemorative.append({
                        "nominal": f"{coin['value']} {coin['unit']}",
                        "series": theme,
                        "years": str(coin["year"]),
                        "mints": [coin["mint"]] if coin["mint"] else [],
                        "catalog_numbers": coin.get("catalognum1") or "",
                        "notes": "",
                    })
    
    reference = {
        "issuer": "russia_commemorative",
        "issuer_ru": "Россия (памятные)",
        "issuer_en": "Russia (commemorative)",
        "sources": ["OpenNumismat russia_commemorative.db"],
        "catalog_number_structure": "",
        "circulating": [],  # Это только памятные
        "commemorative": commemorative,
        "unstructured_notes": f"Extracted from OpenNumismat Russian commemorative catalog ({len(coins)} coins, {len(commemorative)} unique series).",
    }
    
    out_path = os.path.join(OUT_DIR, "russia_commemorative.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(reference, f, ensure_ascii=False, indent=1)
    
    print(f"  Generated russia_commemorative.json: {len(commemorative)} series")
    conn.close()

def extract_ukraine_commemorative():
    """Извлечь украинские памятные монеты."""
    db_path = os.path.join(CATALOG_DIR, "ukraine_commemorative.db")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("""
        SELECT title, value, unit, year, material, mintage, mint
        FROM coins
        WHERE country = 'Україна'
        ORDER BY year, value
    """)
    
    coins = [dict(row) for row in cursor.fetchall()]
    print(f"Ukraine commemorative: {len(coins)} coins")
    
    # Извлекаем памятные монеты
    commemorative = []
    seen_series = set()
    
    for coin in coins:
        title = coin["title"]
        # Убираем "(м)" в конце если есть
        theme = title.replace(" (м)", "").strip()
        
        if theme and theme not in seen_series:
            seen_series.add(theme)
            
            commemorative.append({
                "nominal": f"{coin['value']} {coin['unit']}".strip(),
                "series": theme,
                "years": str(coin["year"]),
                "mints": [coin["mint"]] if coin["mint"] else [],
                "catalog_numbers": "",
                "notes": "",
            })
    
    reference = {
        "issuer": "ukraine_commemorative",
        "issuer_ru": "Украина (памятные)",
        "issuer_en": "Ukraine (commemorative)",
        "sources": ["OpenNumismat ukraine_commemorative.db"],
        "catalog_number_structure": "",
        "circulating": [],  # Это только памятные
        "commemorative": commemorative,
        "unstructured_notes": f"Extracted from OpenNumismat Ukrainian commemorative catalog ({len(coins)} coins, {len(commemorative)} unique series).",
    }
    
    out_path = os.path.join(OUT_DIR, "ukraine_commemorative.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(reference, f, ensure_ascii=False, indent=1)
    
    print(f"  Generated ukraine_commemorative.json: {len(commemorative)} series")
    conn.close()

if __name__ == "__main__":
    extract_poland()
    extract_russia_commemorative()
    extract_ukraine_commemorative()
    print("\nDone!")