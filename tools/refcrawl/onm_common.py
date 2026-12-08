# -*- coding: utf-8 -*-
"""Общие помощники для извлечения данных OpenNumismat -> reference JSON."""
import json
import os

REF_DIR = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"


def compress_years(year_list):
    """Список годов -> строка с диапазонами ('1992—1995, 2001')."""
    years = sorted({int(y) for y in year_list if str(y).strip().isdigit()})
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


def load_ref(filename):
    path = os.path.join(REF_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_ref(filename, data):
    path = os.path.join(REF_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print(f"  saved {filename}: circulating={len(data.get('circulating', []))} "
          f"commemorative={len(data.get('commemorative', []))}")


# Перевод металлов OpenNumismat (EN/BG/UA) -> RU
METAL_RU = {
    # EN
    "copper-covered steel": "сталь, плакированная медью",
    "nordic gold": "скандинавское золото (медный сплав)",
    "nickel brass": "никелевая латунь",
    "copper-nickel": "мельхиор",
    "cupronickel": "мельхиор",
    "copper nickel": "мельхиор",
    "silver": "серебро",
    "gold": "золото",
    "bronze": "бронза",
    "brass": "латунь",
    "steel": "сталь",
    "aluminium": "алюминий",
    "aluminum": "алюминий",
    "bimetallic": "биметалл",
    # BG
    "бронз": "бронза",
    "сребро": "серебро",
    "никел": "мельхиор",
    "мед": "медь",
    # UA
    "нейзильбер": "нейзильбер (мельхиор)",
    "мельхіор": "мельхиор",
    "срібло": "серебро",
    "біметал": "биметалл",
    "биметалл": "биметалл",
}


def metal_ru(raw):
    """Перевести материал; неизвестные — как есть."""
    if not raw:
        return ""
    key = raw.strip().lower()
    return METAL_RU.get(key, raw.strip())


def add_source(ref, source_line):
    srcs = ref.setdefault("sources", [])
    if source_line not in srcs:
        srcs.append(source_line)