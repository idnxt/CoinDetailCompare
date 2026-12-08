# -*- coding: utf-8 -*-
"""Извлечение раунда 2 из каталогов OpenNumismat -> reference JSON.

Скрипт идемпотентен и запускается целиком:
  1. usa.json            — оборотные (us_coins.db) + памятные (base_commemorative_us.db)
  2. bulgaria.json       — новый файл (bulgaria_coins.db, лев/стотинки 1881-1943)
  3. ukraine.json        — памятные из обеих乌克兰 БД + circulating из вики;
                           заменяет ukraine_commemorative.json
  4. russia.json         — слияние russia_commemorative.json (715 серий);
                           файл-источник удаляется
  5. sssr.json           — дополнение памятных из std_comm_ememorative_su.db
  6. eurozone JSONs      — металлы circulating из base_regular_eu.db;
                           памятные 2 EUR из std_comm_ememorative_eu.db
"""
import json
import os
import re
import sqlite3
from collections import defaultdict

from onm_common import REF_DIR, compress_years, load_ref, save_ref, metal_ru, add_source

CAT = r"E:\CoinDetailCompare\tools\opennumismat_catalogs"
OUT_REPORT = r"E:\CoinDetailCompare\tools\refcrawl\extract_round2_report.txt"
report_lines = []


def rep(msg):
    report_lines.append(msg)
    print(msg)


# ---------------------------------------------------------------------------
# Вспомогательное
# ---------------------------------------------------------------------------
# Русские склонения единиц: (ед. число, род. ед. для 2—4 и дробей, род. мн. для 5+)
UNIT_FORMS = {
    "cent": ("цент", "цента", "центов"),
    "dollar": ("доллар", "доллара", "долларов"),
    "лев": ("лев", "лева", "левов"),
    "стотинка": ("стотинка", "стотинки", "стотинок"),
    "гривна": ("гривна", "гривны", "гривень"),
    "карбованец": ("карбованец", "карбованца", "карбованцев"),
    "рубль": ("рубль", "рубля", "рублей"),
    "копейка": ("копейка", "копейки", "копеек"),
}

# Варианты написания единицы в БД -> канонический ключ UNIT_FORMS
UNIT_ALIAS = {
    "cent": "cent", "dollar": "dollar",
    "лев": "лев", "лева": "лев",
    "стотинка": "стотинка", "стотинки": "стотинка",
    "гривня": "гривна", "гривна": "гривна", "гривні": "гривна", "гривень": "гривна",
    "карбованец": "карбованец", "карбованці": "карбованец", "карбованців": "карбованец",
    "рубль": "рубль", "копейка": "копейка",
}


def plural(n, forms):
    sing, gen_sg, gen_pl = forms
    if n == 1:
        return sing
    if isinstance(n, int) and 2 <= n <= 4:
        return gen_sg
    if isinstance(n, int) and n >= 5:
        return gen_pl
    return gen_sg  # дроби и 0 — родительный единственного ("0,5 доллара")


def nominal_ru(value, unit):
    """Номинал вида '2 гривны', '5 центов', '10 рублей' — с правильным склонением."""
    if value is None:
        return ""
    key = UNIT_ALIAS.get((unit or "").strip().lower())
    try:
        v = float(str(value).replace(",", "."))
        v = int(v) if v.is_integer() else v
    except (TypeError, ValueError):
        return str(value)
    num = str(v).replace(".", ",")
    if not key:
        u = (unit or "").strip()
        return f"{num} {u}" if u else num
    return f"{num} {plural(v, UNIT_FORMS[key])}"


def us_nominal(series):
    """'5 Cent' -> '5 центов', '$1 Dollar' -> '1 доллар'."""
    s = (series or "").strip()
    m = re.match(r"^\$?([\d.]+)\s*(Cent|Dollar)$", s, re.IGNORECASE)
    if m:
        return nominal_ru(m.group(1), m.group(2))
    return s


def clean_text(s):
    """Схлопнуть переводы строк и лишние пробелы."""
    if not s:
        return ""
    return re.sub(r"\s+", " ", str(s)).strip()


def years_of(rows, key="year"):
    out = []
    for r in rows:
        y = r[key]
        if y is None:
            continue
        m = re.match(r"^\d{4}", str(y).strip())
        if m:
            out.append(int(m.group()))
    return compress_years(out)


def db_rows(dbname, sql, params=()):
    conn = sqlite3.connect(os.path.join(CAT, dbname))
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows


# ---------------------------------------------------------------------------
# 1. USA
# ---------------------------------------------------------------------------
# Оборотные серии us_coins.db: series=номинал, title=тип. Памятные (государственные
# программы) вынесены отдельно; в circulating они не попадают.
USA_COMM_TITLE_SKIP = {
    # Lincoln Bicentennial (2009) — памятные 1 центов
    "Birth and Early Childhood", "Formative Years", "Professional Life", "Presidency",
}
# Искажения данных каталога -> исправления
USA_TITLE_FIX = {
    "Dleaware": "Delaware",
    "Illinois50 States": "Illinois",
    "Hawaii State": "Hawaii",
    "Niclel": None,  # не используется для тайтлов
}

MINT_RU_USA = {
    "Philadelphia": "Филадельфия (P)",
    "Denver": "Денвер (D)",
    "San Francisco": "Сан-Франциско (S)",
    "West Point": "Вест-Пойнт (W)",
    "Carson City": "Карсон-Сити (CC)",
    "New Orleans": "Новый Орлеан (O)",
}

METAL_USA = {
    "copper - nickel": "медно-никелевый сплав",
    "copper-nickel": "медно-никелевый сплав",
    "copper – nickel": "медно-никелевый сплав",
    "copper – niclel": "медно-никелевый сплав",  # опечатка каталога
    "copper - tin & zinc": "латунь (медь-цирк-цинк)",
    "copper-tin & zinc": "латунь (медь-цирк-цинк)",
    "steel coated zinc": "сталь, плакированная цинком",
    "zinc-copper": "латунь (медно-цинковый сплав)",
    "silver - copper": "серебро (90%) с медью",
    "silver – copper": "серебро (90%) с медью",
    "silver-copper": "серебро (90%) с медью",
    "silver": "серебро",
    "cupronickel": "мельхиор",
    "copper-plated zinc": "латунь, плакированная медью",
    "copper with manganese brass cladding": "медь с латунным покрытием (манганиновая бронза)",
    "wartime nickel": "военный никель (56% медь, 35% никель, 9% марганец)",
}


def metal_usa(raw):
    if not raw:
        return ""
    key = re.sub(r"\s+", " ", raw.strip()).lower()
    if key in METAL_USA:
        return METAL_USA[key]
    # составы вида '90% - 10%' пропускаем; неизвестное — как есть
    return raw.strip()


def extract_usa():
    rows = db_rows("us_coins.db", "SELECT title, series, year, material, mint FROM coins")
    groups = defaultdict(list)
    for r in rows:
        title = clean_text(r["title"])
        if title in USA_COMM_TITLE_SKIP:
            continue
        title = USA_TITLE_FIX.get(title, title)
        # Morgan 2023/24 — современные репродукции, в основной диапазон не включаем
        year = r["year"]
        if title == "Morgan" and isinstance(year, int) and year >= 2023:
            continue
        groups[(r["series"], title)].append(r)

    circulating = []
    for (series, title), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], min(str(x['year']) for x in kv[1]))):
        years = years_of(rs)
        metals = sorted({metal_usa(r["material"]) for r in rs if r["material"]})
        mints = sorted({MINT_RU_USA.get((r["mint"] or "").strip(), (r["mint"] or "").strip())
                        for r in rs if r["mint"] and r["mint"].strip()})
        entry = {
            "nominal": us_nominal(series),
            "series": title or "(без типа)",
            "years": years,
            "mints": mints,
            "metal": "; ".join(m for m in metals if m),
            "catalog_numbers": "",
            "notes": "Данные OpenNumismat us_coins.db.",
        }
        circulating.append(entry)

    # Памятные: std_comm_ememorative_us.db (7 программ, 1999-2016; реальное имя двора,
    # знак двора P/D и тиражи для 252 из 268 строк — строго лучше base_commemorative_us).
    comm_rows = db_rows("std_comm_ememorative_us.db",
                        "SELECT series, subjectshort, year, value, unit, material, mint, mintmark, mintage FROM coins")
    cgroups = defaultdict(list)
    for r in comm_rows:
        subj = clean_text(r["subjectshort"]) or clean_text(r["title"])
        cgroups[(r["series"], subj)].append(r)

    # имя двора + знак -> единая форма «Филадельфия (P)» / «Денвер (D)»
    MINT_NAME_RU = {"Philadelphia": "Филадельфия", "Denver": "Денвер",
                    "San Francisco": "Сан-Франциско", "West Point": "Вест-Пойнт"}

    def us_mint_label(mint, mark):
        mint = (mint or "").strip()
        mark = (mark or "").strip()
        name = MINT_NAME_RU.get(mint, mint)
        return f"{name} ({mark})" if mark else name

    commemorative = []
    for (series, subj), rs in sorted(cgroups.items(), key=lambda kv: min(x["year"] for x in kv[1])):
        years = years_of(rs)
        metals = sorted({metal_usa(r["material"]) for r in rs if r["material"]})
        mints = sorted({us_mint_label(r["mint"], r["mintmark"])
                        for r in rs if r["mint"] and r["mint"].strip()})
        mig = [to_int_mintage(r["mintage"]) for r in rs]
        mig = [m for m in mig if m]
        notes_parts = []
        if mig:
            lo, hi = min(mig), max(mig)
            if lo == hi:
                notes_parts.append(f"Тираж {lo:,}".replace(",", " ") + " шт.")
            else:
                notes_parts.append(f"Тиражи {lo:,}—{hi:,}".replace(",", " ") + " шт.")
        notes_parts.append("Данные OpenNumismat std_comm_ememorative_us.db.")
        # серия из названия программы
        program_ru = {
            "50 State Quarters": "Программа «50 штатов» (State Quarters)",
            "America the Beautiful Quarters": "Программа «Америка прекрасна» (America the Beautiful)",
            "District of Columbia and U.S. Territories Quarters": "Колумбия и территории США",
            "Lincoln Bicentennial": "200 лет со дня рождения Линкольна",
            "Native American": "Доллар «Нации индейцев»",
            "Presidential $1 Coins": "Программа «Президенты $1»",
            "Western Journey": "Западный путь (Western Journey)",
        }.get(series, series or "")
        commemorative.append({
            "nominal": nominal_ru(rs[0]["value"], rs[0]["unit"]),
            "series": f"{program_ru}: {subj}",
            "years": years,
            "mints": mints,
            "metal": "; ".join(m for m in metals if m),
            "catalog_numbers": "",
            "notes": "; ".join(notes_parts),
        })

    ref = {
        "issuer": "usa",
        "issuer_ru": "США",
        "issuer_en": "United States",
        "sources": ["OpenNumismat us_coins.db", "OpenNumismat std_comm_ememorative_us.db"],
        "catalog_number_structure": "",
        "circulating": circulating,
        "commemorative": commemorative,
        "unstructured_notes": (
            f"Извлечено из каталогов OpenNumismat: {len(circulating)} оборотных серий и "
            f"{len(commemorative)} памятных программ. Дворы: P — Филадельфия, D — Денвер, "
            "S — Сан-Франциско, W — Вест-Пойнт, CC — Карсон-Сити, O — Новый Орлеан."
        ),
    }
    save_ref("usa.json", ref)
    rep(f"usa.json: circulating={len(circulating)} commemorative={len(commemorative)}")


# ---------------------------------------------------------------------------
# 2. Болгария
# ---------------------------------------------------------------------------
METAL_BG = {
    "бронз": "бронза",
    "сребро": "серебро",
    "никел": "мельхиор",
    "медно-никелова сплав": "медно-никелевый сплав",
    "злато": "золото",
    "цинк": "цинк",
    "алуминий": "алюминий",
    "желязо": "железо",
    "алуминиев бронз": "алюминиевая бронза",
    "желязо с медно-никелово покритие": "железо с медно-никелевым покрытием",
}

# В каталоге тиражи подписаны «Бирмингам, Великобритания» и т.п. — город + страна чеканки.
def mint_bg(raw):
    if not raw:
        return ""
    city, _, country = (p.strip() for p in raw.partition(","))
    country_ru = {
        "Великобритания": "Великобритания", "Русия": "Россия", "Белгия": "Бельгия",
        "Австрия": "Австрия", "Франция": "Франция", "Германия": "Германия",
        "Унгария": "Венгрия",
    }.get(country, country)
    return f"{city}, {country_ru}"


def extract_bulgaria():
    rows = db_rows("bulgaria_coins.db",
                   "SELECT title, value, unit, year, material, mint, mintage FROM coins ORDER BY year, value")
    groups = defaultdict(list)
    for r in rows:
        groups[(r["value"], clean_text(r["unit"]))].append(r)

    circulating = []
    for (value, unit), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        years = years_of(rs)
        metals = sorted({METAL_BG.get((r["material"] or "").strip().lower(), r["material"])
                         for r in rs if r["material"]})
        mints = sorted({mint_bg(r["mint"]) for r in rs if r["mint"]})
        notes_parts = []
        # варианты из тайтлов («с черта», «без черта», «ристрайк» и т.п.)
        variants = sorted({clean_text(r["title"]).rsplit(str(r["year"]), 1)[-1].strip()
                           for r in rs if clean_text(r["title"]).rsplit(str(r["year"]), 1)[-1].strip()})
        if variants:
            notes_parts.append("Варианты: " + "; ".join(variants))
        mintage = [r["mintage"] for r in rs if r["mintage"]]
        if mintage:
            lo, hi = min(mintage), max(mintage)
            if lo == hi:
                notes_parts.append(f"Тираж {lo:,}".replace(",", " ") + " шт.")
            else:
                notes_parts.append(f"Тиражи от {lo:,} до {hi:,}".replace(",", " ") + " шт.")
        circulating.append({
            "nominal": nominal_ru(value, unit),
            "series": "",
            "years": years,
            "mints": mints,
            "metal": "; ".join(metals),
            "catalog_numbers": "",
            "notes": "; ".join(notes_parts),
        })

    ref = {
        "issuer": "bulgaria",
        "issuer_ru": "Болгария",
        "issuer_en": "Bulgaria",
        "sources": ["OpenNumismat bulgaria_coins.db"],
        "catalog_number_structure": "",
        "circulating": circulating,
        "commemorative": [],
        "unstructured_notes": (
            f"Извлечено из каталога OpenNumismat: {len(circulating)} номиналов лев/стотинк "
            "1881—1943 (KNB). Монеты чеканились за рубежом (Бирмингам, Санкт-Петербург, "
            "Кремница, Брюссель, Париж, Вена, Поаси, Штутгарт, Будапешт, Лондон, Берлин)."
        ),
    }
    save_ref("bulgaria.json", ref)
    rep(f"bulgaria.json: circulating={len(circulating)}")


# ---------------------------------------------------------------------------
# 3. Украина (замена ukraine_commemorative.json)
# ---------------------------------------------------------------------------
METAL_UA = {
    "нейзильбер": "нейзильбер",
    "мельхіор": "мельхиор",
    "срібло": "серебро",
    "біметал": "биметалл (нейзильбер + латунь)",
    "биметалеві із недорогоцінних металів": "биметалл из недорогоценных металлов",
    "сталь с гальваническим покрытием": "сталь с гальваническим покрытием",
}

# Оборотные монеты 2018+ (ру-вики «Монеты Украины», таблица «Новые монеты 2018»)
UKRAINE_CIRCULATING = [
    {
        "nominal": "1 гривна",
        "series": "",
        "years": "2018—2024",
        "mints": [],
        "metal": "сталь с гальваническим покрытием",
        "catalog_numbers": "",
        "notes": "Оборотные монеты образца 2018 года. Аверс: герб Украины, номинал, декоративный орнамент; гурт рубчатый.",
    },
    {
        "nominal": "2 гривны",
        "series": "",
        "years": "2018—2024",
        "mints": [],
        "metal": "",
        "catalog_numbers": "",
        "notes": "Оборотные монеты образца 2018 года. Реверс: Ярослав Мудрый.",
    },
    {
        "nominal": "5 гривен",
        "series": "",
        "years": "2018—2024",
        "mints": [],
        "metal": "цинковый сплав с гальваническим покрытием",
        "catalog_numbers": "",
        "notes": "Оборотные монеты образца 2018 года. Реверс: Богдан Хмельницкий; гурт рубчатый с гладкими областями.",
    },
    {
        "nominal": "10 гривен",
        "series": "",
        "years": "2020",
        "mints": [],
        "metal": "",
        "catalog_numbers": "",
        "notes": "Оборотная монета образца 2018 года, выпущена 3 июня 2020. Реверс: Иван Мазепа; гурт рубчатый.",
    },
]


def extract_ukraine():
    # Памятные из обеих БД: ukraine_commemorative.db (1995-2022, серия+тайтл) и
    # ukraine_regular.db (1995-2012, каталожные номера КМ.x.y).
    rows = db_rows("ukraine_commemorative.db",
                   "SELECT title, value, unit, year, material, mint, series FROM coins")
    reg_rows = db_rows("ukraine_regular.db",
                       "SELECT title, value, unit, year, material, catalognum1 FROM coins")

    # КМ-номера из regular по тайтлу (для подписи в notes)
    km_by_title = defaultdict(set)
    for r in reg_rows:
        if r["catalognum1"]:
            km_by_title[clean_text(r["title"])].add(r["catalognum1"].strip())

    groups = defaultdict(list)
    for r in rows:
        title = clean_text(r["title"])
        # хвостовые обозначения исполнений: (м)/(н)/(c)/(з)/(зс)/(бн)
        title = re.sub(r"\s*\((?:зс|з|м|н|c|бн)\)\s*$", "", title)
        # описания упаковки/наборов: «у ролику 40 монет», «27 банкнот» и т.п.
        title = re.sub(
            r"\s*\((?:у\s+(?:ролику|конверт\w*|сувенірн\w*|пакуванні)[^)]*"
            r"|\d+\s+банкнот\w*)\)\s*$", "", title)
        series = clean_text(r["series"]) or "Прочие монеты"
        groups[(series, title)].append(r)

    commemorative = []
    for (series, title), rs in sorted(groups.items(), key=lambda kv: (kv[0][0], min(x["year"] for x in kv[1]))):
        years = years_of(rs)
        metals = sorted({METAL_UA.get((r["material"] or "").strip().lower(), r["material"])
                         for r in rs if r["material"]})
        mints = sorted({clean_text(r["mint"]) for r in rs if r["mint"]})
        notes_parts = []
        kinds = sorted({m.group(1) for r in rs
                        for m in [re.search(r"\((зс|з|м|н|c|бн)\)", r["title"] or "")] if m})
        if kinds:
            kind_ru = {
                "м": "мельхиор",
                "н": "нейзильбер",
                "c": "серебро",
                "з": "золото",
                "бн": "биметалл из недорогоценных металлов",
                "зс": "биметалл из драгоценных металлов",
            }
            notes_parts.append("Исполнения: " + ", ".join(kind_ru.get(k, k) for k in kinds))
        kms = sorted(km_by_title.get(title, set()))
        if kms:
            notes_parts.append("КМ: " + ", ".join(kms))
        commemorative.append({
            "nominal": nominal_ru(rs[0]["value"], rs[0]["unit"]),
            "series": series,
            "years": years,
            "mints": mints,
            "metal": "; ".join(m for m in metals if m),
            "catalog_numbers": "",
            "notes": "; ".join(notes_parts),
        })

    ref = {
        "issuer": "ukraine",
        "issuer_ru": "Украина",
        "issuer_en": "Ukraine",
        "sources": [
            "OpenNumismat ukraine_commemorative.db (Ukraine_2022)",
            "OpenNumismat ukraine_regular.db (КМ.x.y)",
            "https://ru.wikipedia.org/wiki/Монеты_Украины",
        ],
        "catalog_number_structure": "",
        "circulating": UKRAINE_CIRCULATING,
        "commemorative": commemorative,
        "unstructured_notes": (
            f"Памятные: {len(commemorative)} серий 1995—2022 из каталогов OpenNumismat "
            "(НБУ). Оборотные: монеты образца 2018 года (ру-вики «Монеты Украины»)."
        ),
    }
    save_ref("ukraine.json", ref)
    rep(f"ukraine.json: circulating={len(UKRAINE_CIRCULATING)} commemorative={len(commemorative)}")

    # Удаляем замещённый файл (тот же данные, но отдельный issuer).
    old = os.path.join(REF_DIR, "ukraine_commemorative.json")
    if os.path.exists(old):
        os.remove(old)
        rep("удалён ukraine_commemorative.json (данные перенесены в ukraine.json)")


# ---------------------------------------------------------------------------
# 4. Россия: слияние russia_commemorative.json в russia.json
# ---------------------------------------------------------------------------
def extract_russia():
    comm_rows = db_rows("russia_commemorative.db",
                        "SELECT title, value, unit, year, material, mint, catalognum1 FROM coins")
    groups = defaultdict(list)
    for r in comm_rows:
        title = clean_text(r["title"])
        # тема = часть после года в тайтле (как в extract_onm.py), но без потери
        # хвостовых обозначений двора — двор уходит в mints.
        year_str = str(r["year"])
        idx = title.find(year_str)
        theme = title[idx + len(year_str):].strip() if idx != -1 else title
        theme = re.sub(r"\s+(ЛМД|ММД|СПБ)\s*$", "", theme).strip()
        groups[(theme or title)].append(r)

    merged = []
    for theme, rs in sorted(groups.items(), key=lambda kv: min(x["year"] for x in kv[1])):
        years = years_of(rs)
        metals = sorted({metal_ru(r["material"]) for r in rs if r["material"]})
        mints = sorted({clean_text(r["mint"]) for r in rs if r["mint"]})
        cats = sorted({r["catalognum1"] for r in rs if r["catalognum1"]})
        merged.append({
            "nominal": nominal_ru(rs[0]["value"], rs[0]["unit"]),
            "series": theme,
            "years": years,
            "mints": mints,
            "metal": "; ".join(m for m in metals if m),
            "catalog_numbers": ", ".join(cats),
            "notes": "",
        })

    ref = load_ref("russia.json")
    # Заменяем вики-заглушку памятных (7 записей без номиналов) на каталог.
    ref["commemorative"] = merged
    add_source(ref, "OpenNumismat russia_commemorative.db")
    note = (f"Памятные монеты: {len(merged)} серий из каталога OpenNumismat "
            "(1992—2020-е). Оборотные — из ру-вики и monety-info.ru.")
    ref["unstructured_notes"] = note
    save_ref("russia.json", ref)
    rep(f"russia.json: commemorative={len(merged)} (слито)")

    old = os.path.join(REF_DIR, "russia_commemorative.json")
    if os.path.exists(old):
        os.remove(old)
        rep("удалён russia_commemorative.json (данные перенесены в russia.json)")


# ---------------------------------------------------------------------------
# 5. СССР: дополнение памятных из std_comm_ememorative_su.db
# ---------------------------------------------------------------------------
def extract_sssr():
    rows = db_rows("std_comm_ememorative_su.db",
                   "SELECT title, value, unit, year, material, series, mint, catalognum1, mintage FROM coins")
    # Тайтл вида: '1 рубль 1965 "20 лет Победы..."' — тема в кавычках.
    groups = defaultdict(list)
    for r in rows:
        title = clean_text(r["title"])
        m = re.search(r'"(.+)"', title)
        theme = clean_text(m.group(1)) if m else title
        series = clean_text(r["series"])
        if series and series != "Без серии":
            theme_full = f"{series}: {theme}"
        else:
            theme_full = theme
        groups[theme_full].append(r)

    entries = []
    for theme, rs in sorted(groups.items(), key=lambda kv: min(x["year"] for x in kv[1])):
        years = years_of(rs)
        metals = sorted({metal_ru(r["material"]) for r in rs if r["material"]})
        mints = sorted({clean_text(r["mint"]) for r in rs if r["mint"]})
        cats = sorted({r["catalognum1"] for r in rs if r["catalognum1"]})
        notes_parts = []
        mig = [to_int_mintage(r["mintage"]) for r in rs]
        mig = [m for m in mig if m]
        if mig:
            lo, hi = min(mig), max(mig)
            if lo == hi:
                notes_parts.append(f"Тираж {lo:,}".replace(",", " ") + " шт.")
            else:
                notes_parts.append(f"Тираж {lo:,}—{hi:,}".replace(",", " ") + " шт.")
        entries.append({
            "nominal": nominal_ru(rs[0]["value"], rs[0]["unit"]),
            "series": theme,
            "years": years,
            "mints": mints,
            "metal": "; ".join(m for m in metals if m),
            "catalog_numbers": ", ".join(cats),
            "notes": "; ".join(notes_parts),
        })

    ref = load_ref("sssr.json")
    # Вики-памятные (76) уже есть; каталожные записи пересобираем заново
    # (идемпотентно: старые версии тех же тем замещаются свежими данными).
    db_by_theme = {e["series"]: e for e in entries}
    kept_wiki = [e for e in ref.get("commemorative", [])
                 if e.get("series") not in db_by_theme]
    ref["commemorative"] = kept_wiki + list(db_by_theme.values())
    add_source(ref, "OpenNumismat std_comm_ememorative_su.db")
    save_ref("sssr.json", ref)
    rep(f"sssr.json: вики-памятных {len(kept_wiki)}, каталожных {len(db_by_theme)} "
        f"(всего {len(ref['commemorative'])})")


# ---------------------------------------------------------------------------
# 6. Еврозона: металлы circulating + памятные 2 EUR
# ---------------------------------------------------------------------------
EU_COUNTRY_FILE = {
    "Andorra": "andorra.json", "Austria": "austria.json", "Belgium": "belgium.json",
    "Cyprus": "cyprus.json", "Estonia": "estonia.json", "Finland": "finland.json",
    "France": "france.json", "Germany": "germany.json", "Greece": "greece.json",
    "Ireland": "ireland.json", "Italy": "italy.json", "Latvia": "latvia.json",
    "Lithuania": "lithuania.json", "Luxembourg": "luxembourg.json", "Malta": "malta.json",
    "Monaco": "monaco.json", "Netherlands": "netherlands.json", "Portugal": "portugal.json",
    "San Marino": "sanmarino.json", "Slovakia": "slovakia.json", "Slovenia": "slovenia.json",
    "Spain": "spain.json", "Vatican City": "vatican.json",
}

METAL_EU = {
    "copper-covered steel": "сталь, плакированная медью",
    "nordic gold": "скандинавское золото (медный сплав)",
    "nickel brass": "никелевая латунь",
    "copper-nickel": "мельхиор",
    "cupronickel": "мельхиор",
    "outer nickel-brass/inner three layered": "биметалл: внешнее кольцо — никелевая латунь, внутренний диск — трёхслойный",
    "outer copper-nickel/inner three layered": "биметалл: внешнее кольцо — мельхиор, внутренний диск — трёхслойный",
}

DE_MINT_RU = {
    "Berlin": "A — Берлин", "Munich": "D — Мюнхен", "Stuttgart": "F — Штутгарт",
    "Karlsruhe": "G — Карлсруэ", "Hamburg": "J — Гамбург",
}


def metal_eu(raw):
    if not raw:
        return ""
    key = re.sub(r"\s+", " ", raw.strip()).lower()
    return METAL_EU.get(key, raw.strip())


MINT_EU_RU = {
    "Royal Mint of Belgium": "Королевский монетный двор Бельгии",
}


def mint_eu(raw):
    if not raw:
        return ""
    m = raw.strip()
    return MINT_EU_RU.get(m, DE_MINT_RU.get(m, m))


def eu_value(value, unit):
    """Номинал в евро: единицы 'Cent' делятся на 100."""
    try:
        v = float(str(value).replace(",", "."))
    except (TypeError, ValueError):
        return None
    if (unit or "").strip().lower() == "cent":
        v /= 100.0
    return round(v, 2)


def to_int_mintage(v):
    """Тираж может быть строкой ('310 000', '15,020,000') — приводим к int."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return int(v)
    digits = re.sub(r"[^\d]", "", str(v))
    return int(digits) if digits else None


def extract_eurozone():
    # 6a. Металлы circulating из base_regular_eu.db
    reg_rows = db_rows("base_regular_eu.db",
                       "SELECT country, value, unit, material, mint FROM coins")
    metals_by_cn = defaultdict(set)   # (страна, номинал в евро) -> {металлы}
    mints_by_country = defaultdict(set)
    for r in reg_rows:
        country = r["country"]
        if country not in EU_COUNTRY_FILE:
            continue
        val = eu_value(r["value"], r["unit"])
        mat = metal_eu(r["material"])
        if val is not None and mat:
            metals_by_cn[(country, val)].add(mat)
        if r["mint"]:
            mints_by_country[country].add(mint_eu(r["mint"]))

    filled_metal = 0
    mints_fixed = 0
    for country, fname in EU_COUNTRY_FILE.items():
        path = os.path.join(REF_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            ref = json.load(f)
        changed = False
        # перевод уже вставленных английских названий дворов (остаток частичного запуска)
        for e in ref.get("circulating", []) + ref.get("commemorative", []):
            new_mints = [MINT_EU_RU.get(m, m) for m in e.get("mints", [])]
            if new_mints != e.get("mints"):
                e["mints"] = new_mints
                changed = True
                mints_fixed += 1
        for e in ref.get("circulating", []):
            # сопоставление по числовому номиналу: '€0,01' -> 0.01
            m = re.search(r"([\d]+[.,]\d+)", e.get("nominal", ""))
            if not m:
                continue
            val = round(float(m.group(1).replace(",", ".")), 2)
            mats = metals_by_cn.get((country, val))
            if mats:
                new_metal = "; ".join(sorted(mats))
                if e.get("metal") != new_metal:
                    e["metal"] = new_metal
                    changed = True
                    filled_metal += 1
        # дворы (данные в БД есть только у Бельгии)
        if country in mints_by_country and ref.get("circulating") \
                and not ref["circulating"][0].get("mints"):
            for e in ref.get("circulating", []):
                e["mints"] = sorted(mints_by_country[country])
            changed = True
        if changed:
            add_source(ref, "OpenNumismat base_regular_eu.db")
            save_ref(fname, ref)
    rep(f"еврозона: металлы заполнены для {filled_metal} записей circulating; "
        f"переведено дворов: {mints_fixed}")

    # 6b. Памятные 2 EUR из std_comm_ememorative_eu.db: при однозначном
    # совпадении по году обогащаем вики-запись, непокрытые темы добавляем.
    comm_rows = db_rows("std_comm_ememorative_eu.db",
                        "SELECT country, series, subjectshort, year, value, material, mint, mintage FROM coins")
    cgroups = defaultdict(list)
    for r in comm_rows:
        if r["country"] not in EU_COUNTRY_FILE:
            continue
        subj = clean_text(r["subjectshort"]) or clean_text(r["series"]) or "(без темы)"
        cgroups[(r["country"], subj)].append(r)

    # сколько групп делят один год (нужно для проверки однозначности)
    groups_per_year = defaultdict(int)
    for (country, _subj), rs in cgroups.items():
        for y in {int(r["year"]) for r in rs if isinstance(r["year"], int)}:
            groups_per_year[(country, y)] += 1

    enriched_total = added_total = skipped = 0
    for (country, subj), rs in sorted(cgroups.items()):
        fname = EU_COUNTRY_FILE[country]
        path = os.path.join(REF_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            ref = json.load(f)

        # идемпотентность: тема уже есть в файле?
        if any(e.get("series") == subj for e in ref.get("commemorative", [])):
            skipped += 1
            continue

        years = years_of(rs)
        ys = sorted({int(r["year"]) for r in rs if isinstance(r["year"], int)})
        metals = sorted({metal_eu(r["material"]) for r in rs if r["material"]})
        mints = sorted({mint_eu(r["mint"]) for r in rs if r["mint"] and r["mint"].strip()})
        mig = [to_int_mintage(r["mintage"]) for r in rs]
        mig = [m for m in mig if m]
        mintage_note = ""
        if mig:
            lo, hi = min(mig), max(mig)
            if lo == hi:
                mintage_note = f"Тираж {lo:,}".replace(",", " ") + " шт."
            else:
                mintage_note = f"Тираж {lo:,}—{hi:,}".replace(",", " ") + " шт."

        # однозначное обогащение: один год, одна группа на этот год,
        # ровно одна вики-запись с этим годом
        target = None
        if len(ys) == 1 and groups_per_year[(country, ys[0])] == 1:
            matches = [e for e in ref.get("commemorative", [])
                       if str(ys[0]) in str(e.get("years", ""))]
            if len(matches) == 1:
                target = matches[0]

        if target is not None:
            if mintage_note and "Тираж" not in (target.get("notes") or ""):
                target["notes"] = ((target.get("notes") or "") + "; " + mintage_note).strip("; ")
            if metals and not target.get("metal"):
                target["metal"] = "; ".join(metals)
            if mints and not target.get("mints"):
                target["mints"] = mints
            add_source(ref, "OpenNumismat std_comm_ememorative_eu.db")
            save_ref(fname, ref)
            enriched_total += 1
        else:
            notes_parts = []
            if mintage_note:
                notes_parts.append(mintage_note)
            notes_parts.append("Данные OpenNumismat std_comm_ememorative_eu.db.")
            ref.setdefault("commemorative", []).append({
                "nominal": "2 EUR",
                "series": subj,
                "years": years,
                "mints": mints,
                "metal": "; ".join(m for m in metals if m),
                "catalog_numbers": "",
                "notes": "; ".join(notes_parts),
            })
            add_source(ref, "OpenNumismat std_comm_ememorative_eu.db")
            save_ref(fname, ref)
            added_total += 1
    rep(f"еврозона: памятные 2 EUR — обогащено {enriched_total}, добавлено {added_total}, "
        f"пропущено дублей {skipped}")


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    extract_usa()
    extract_bulgaria()
    extract_ukraine()
    extract_russia()
    extract_sssr()
    extract_eurozone()
    with open(OUT_REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))
    print("REPORT ->", OUT_REPORT)