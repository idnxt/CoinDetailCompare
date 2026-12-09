# -*- coding: utf-8 -*-
"""Обогащение reference-каталогов ссылками на аверс/реверс из Wikimedia Commons.

Раунд 6 — полный охват ВСЕХ стран из Category:Coins by country of origin:
  * Параллельный краул (CRAWL_WORKERS задач, по одной на страну) с ГЛОБАЛЬНЫМ
    пейсингом запросов (MIN_GAP) и уважением к Retry-After — иначе 429.
  * Инкрементальная обработка: страна обрабатывается и сохраняется СРАЗУ по
    завершении её краула, отчёт пишется по мере поступления данных.
  * Существующие каталоги (31 issuer): крепим ТОЛЬКО отсутствующие ссылки
    (fill-only-missing) — проверенные ссылки раунда 5 не перезаписываем;
    строгий year-гейт, dedup через used-set, RR/non-coin фильтры.
  * Новые страны: создаём новый JSON-справочник {issuer, issuer_ru, issuer_en,
    sources, wikidata, circulating[]} — номиналы/годы из категорий и имён файлов,
    ссылки аверс/реверс при явных маркерах сторон; названия из Wikidata.
  * Euro-канонизация: (0.05, euro) <-> (5, cent) — каталоги пишут '€0,05',
    категории Commons часто '5 euro cent'.
  * Тематические/контейнерные подкатегории корня пропускаются с фиксацией в
    отчёте (coverage-summary: ничего не пропущено молча).

Кэш категорий: tools/refcrawl/_commons_cache.json.
Отчёт: tools/refcrawl/enrich_all_report.txt.
"""
from __future__ import annotations

import json
import os
import re
import ssl
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

CTX = ssl._create_unverified_context()
UA = "CoinDetailCompare/1.0 (catalog enrichment; contact: local)"
API = "https://commons.wikimedia.org/w/api.php"
WD_API = "https://www.wikidata.org/w/api.php"

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(HERE, "_commons_cache.json")
REPORT_PATH = os.path.join(HERE, "enrich_all_report.txt")
REF_DIR = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

ROOT = "Category:Coins by country of origin"
CRAWL_WORKERS = 1          # параллельных задач-стран (пейсинг глобальный)
MIN_GAP = 4.00             # сек между ЛЮБЫМИ двумя API-запросами (~0.25 rps;
                           # после троттлинга 429 09.12 — ещё мягче по указанию)
CACHE_SAVE_EVERY = 100     # сохранять кэш на диск каждые N новых категорий (защита от сбоя)
# Глубина НЕ ограничена: под-под-категории любой степени вложенности парсятся
# полностью (требование раунда 6). Защита от циклов — seen-set; рекурсия поднята.
sys.setrecursionlimit(10000)

# ---------- кэш и API с глобальным пейсингом ----------

_lock = threading.Lock()
_new_since_save = [0]
_cache: dict[str, list[dict]] = {}
if os.path.exists(CACHE_PATH):
    try:
        _cache = json.load(open(CACHE_PATH, encoding="utf-8"))
    except Exception:
        _cache = {}

_req_lock = threading.Lock()
_last_req_ts = [0.0]


def api(params: dict, base: str = API, retries: int = 10) -> dict:
    params.setdefault("format", "json")
    url = base + "?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        with _req_lock:
            gap = MIN_GAP - (time.monotonic() - _last_req_ts[0])
            if gap > 0:
                time.sleep(gap)
            _last_req_ts[0] = time.monotonic()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, context=CTX, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries - 1:
                ra = None
                try:
                    ra = e.headers.get("Retry-After")
                except Exception:
                    pass
                delay = float(ra) if ra and ra.replace(".", "").isdigit() else 8.0 * (attempt + 1)
                time.sleep(min(max(delay, 5.0), 90))
                continue
            return {"_error": f"HTTP {e.code}"}
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(4 * (attempt + 1))
                continue
            return {"_error": f"{type(e).__name__}: {e}"}


def category_members(title: str) -> list[dict]:
    with _lock:
        if title in _cache:
            return _cache[title]
    out, cont = [], {}
    ok = True
    while True:
        p = {"action": "query", "list": "categorymembers", "cmtitle": title,
             "cmlimit": 500, **cont}
        data = api(p)
        if "_error" in data:
            ok = False  # НЕ кэшируем частичный/пустой результат при ошибке API
            break
        out.extend(data.get("query", {}).get("categorymembers", []))
        cont = data.get("continue", {})
        if not cont:
            break
    if ok:
        with _lock:
            _cache[title] = out
            _new_since_save[0] += 1
            if _new_since_save[0] >= CACHE_SAVE_EVERY:
                _new_since_save[0] = 0
                try:
                    with open(CACHE_PATH, "w", encoding="utf-8") as f:
                        json.dump(_cache, f, ensure_ascii=False)
                except Exception:
                    pass
    return out


def crawl_country(root: str, depth: int = 0, seen: set | None = None) -> list[dict]:
    """Полный обход дерева категорий БЕЗ ограничения глубины (под-под-категории
    любой вложенности). Защита от циклов — seen-set; рекурсия поднята до 10000."""
    if seen is None:
        seen = set()
    if root in seen:
        return []
    seen.add(root)
    members = category_members(root)
    files, subcats = [], []
    for m in members:
        if m.get("ns") == 6:
            files.append({"file": m["title"], "path": [root]})
        elif m.get("ns") == 14:
            subcats.append(m["title"])
    out = list(files)
    for sc in subcats:
        for f in crawl_country(sc, depth + 1, seen):
            f["path"] = [root] + f["path"]
            out.append(f)
    return out


# ---------- разбор номиналов ----------

WORD_ONES = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19,
}
WORD_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
             "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}


def words_to_number(text: str) -> float | None:
    total = 0
    found = False
    for w in re.findall(r"[a-z]+", text.lower()):
        if w in WORD_TENS:
            total += WORD_TENS[w]
            found = True
        elif w in WORD_ONES:
            total += WORD_ONES[w]
            found = True
        elif found:
            break
    return float(total) if found else None


UNIT_KEYS = {
    "hryvnia": "hryvnia", "grivna": "hryvnia", "гривна": "hryvnia", "гривны": "hryvnia",
    "гривен": "hryvnia", "гривень": "hryvnia", "hrn": "hryvnia", "hryvni": "hryvnia",
    "kopek": "kopek", "kopeks": "kopek", "kopeck": "kopek", "kopecks": "kopek",
    "kopeyka": "kopek", "копейка": "kopek",
    "копейки": "kopek", "копеек": "kopek", "копійка": "kopek", "копійки": "kopek",
    "kopiyka": "kopek", "kopiyky": "kopek",
    "cent": "cent", "cents": "cent", "цент": "cent", "цента": "cent", "центов": "cent",
    "penny": "penny", "pence": "penny",
    "lev": "lev", "лева": "lev", "левов": "lev", "лев": "lev",
    "leva": "lev", "levs": "lev",
    "стотинка": "stotinka", "стотинки": "stotinka", "стотинок": "stotinka",
    "stotinka": "stotinka", "stotinki": "stotinka",
    "eur": "euro", "euro": "euro", "евро": "euro",
    "карбованец": "karbovanets", "карбованца": "karbovanets",
    "карбованцев": "karbovanets", "карбованцы": "karbovanets",
    "ruble": "ruble", "rouble": "ruble", "рубль": "ruble", "рубля": "ruble",
    "рублей": "ruble", "rubles": "ruble",
    "dollar": "dollar", "dollars": "dollar",
    "доллар": "dollar", "доллара": "dollar", "долларов": "dollar",
    "grosh": "grosh", "grosz": "grosh", "грош": "grosh", "гроша": "grosh",
    "mark": "mark", "марка": "mark", "марок": "mark",
    "zloty": "zloty", "złoty": "zloty",
}


def unit_key(token: str) -> str | None:
    return UNIT_KEYS.get(token.strip().lower())


# Стоп-слова для loose-извлечения единиц (не валюты, а металл/формат/сторона/мусор)
UNIT_STOPWORDS = {
    "coins", "coin", "of", "the", "and", "in", "on", "by", "with", "without",
    "silver", "gold", "copper", "bronze", "nickel", "steel", "aluminum", "brass",
    "cupronickel", "bimetallic", "magnetic", "commemorative", "anniversary",
    "jubilee", "memorial", "monument", "proof", "unc", "bu", "fdc", "findid",
    "obverse", "reverse", "obv", "rev", "front", "back", "tails", "avers",
    "аверс", "обверс", "реверс", "years", "year", "history", "circulation",
    "issue", "type", "version", "catalog", "number", "silvered", "gilded",
    "ag", "au", "cu", "ni", "fe", "sn", "pb", "zn", "al", "pt", "pd", "kg", "mm",
    "png", "jpg", "jpeg", "gif", "svg", "tif", "tiff", "webp", "pdf", "bmp",
    # датировки: AH (хиджра), AD/BC — не валютные единицы
    "ad", "ah", "bc", "bce", "hijri", "ce",
}
# Токены-префиксы дат: число сразу после них — год, а не номинал
DATE_PREFIX_TOKENS = {"ah", "ad", "bc", "bce", "hijri"}
WORD_RE = re.compile(r"^[^\W\d_]+$")


def _loose_unit(tokens: list[str], num_idx: int) -> str | None:
    """Passthrough-единица для неизвестных валют ('apsar', 'lekë', 'qindarka'...):
    первый слово-токен после числа, не стоп-слово. Самосогласовано в пределах
    страны; известные единицы всё равно мапятся через UNIT_KEYS."""
    for tok in tokens[num_idx + 1:]:
        low = tok.lower()
        if WORD_RE.match(low) and len(low) >= 2 and low not in UNIT_STOPWORDS:
            return low
    return None


EURO_RE = re.compile(r"^€\s*(\d+[.,]\d{2})$")
EURO_REV_RE = re.compile(r"^(\d+[.,]\d{2})\s*€$")
FRAC_RE = re.compile(r"^(\d+)\s*/\s*(\d+)\s+([^\W\d_]+)")
PAREN_HINT_RE = re.compile(r"\((\d+(?:[.,]\d+)?)\s+([^\W\d_]+)\)")


def parse_nominal(nominal: str) -> tuple[float | None, str | None]:
    n = nominal.strip()
    m = EURO_RE.match(n)
    if m:
        return float(m.group(1).replace(",", ".")), "euro"
    m = EURO_REV_RE.match(n)  # Литва: '0,01 €'
    if m:
        return float(m.group(1).replace(",", ".")), "euro"
    m = FRAC_RE.match(n)  # СССР: '1/2 копейки'
    if m:
        num = int(m.group(1)) / int(m.group(2))
        uk = unit_key(m.group(3))
        if uk:
            return num, uk
    m = PAREN_HINT_RE.search(n)  # СССР: '1 полтинник (50 копеек)' -> 50 kopek
    if m:
        uk = unit_key(m.group(2))
        if uk:
            return float(m.group(1).replace(",", ".")), uk
    tokens = re.findall(r"[^\W\d_]+|\d+(?:[.,]\d+)?|½|¼", n)
    num = None
    unit = None
    for tok in tokens:
        if tok == "½":
            num = 0.5
            continue
        if tok == "¼":
            num = 0.25
            continue
        if re.match(r"^\d", tok):
            if num is None:
                num = float(tok.replace(",", "."))
            continue
        uk = unit_key(tok)
        if uk:
            unit = uk
    return num, unit


def canon_key(num: float, unit: str) -> tuple[float, str]:
    """Нормализация subdir/major: (0.05, euro) -> (5, cent). Обратное — identity."""
    if unit == "euro" and 0 < num < 1:
        return (round(num * 100), "cent")
    return (num, unit)


def normalize_years(raw) -> str:
    """years может быть строкой или списком (sssr) — приводим к строке."""
    if isinstance(raw, list):
        return ", ".join(str(x) for x in raw)
    return raw or ""


def _strip_prefix(title: str) -> str:
    for pfx in ("File:", "Category:"):
        if title.startswith(pfx):
            return title[len(pfx):]
    return title


RR_RE = re.compile(r"^RR\d{4}", re.IGNORECASE)


def denom_from_filename(filename: str) -> tuple[float | None, str | None]:
    low = _strip_prefix(filename).lower()
    if RR_RE.match(low):
        return None, None
    # Отбрасываем расширение (.png/.jpg/...) — иначе 'png' станет 'единицей';
    # имена файлов по правилам вики несут номинал/название — парсим их активно.
    base = re.sub(r"\.[a-z0-9]{2,5}$", "", _strip_prefix(filename), flags=re.I)
    tokens = re.findall(r"[^\W\d_]+|\d+(?:[.,]\d+)?", base)
    num = None
    unit = None
    num_idx = -1
    for i, tok in enumerate(tokens):
        if re.match(r"^\d", tok):
            prev = tokens[i - 1].lower() if i > 0 else ""
            if prev in DATE_PREFIX_TOKENS:
                continue  # год AH/AD/BC — не номинал (баг '498 ad' в Algeria)
            if "." in tok or "," in tok:
                if num is None:  # дробь вида '0,05' — не год
                    num = float(tok.replace(",", "."))
                    num_idx = i
                continue
            y = int(tok)
            if 1800 <= y <= 2099 and num is None:
                continue  # года не считаем номиналом
            if num is None:
                num = float(tok)
                num_idx = i
            continue
        uk = unit_key(tok)
        if uk:
            unit = uk
    if num is not None and unit is None and num_idx >= 0:
        unit = _loose_unit(tokens, num_idx)
    return num, unit


def denom_from_category(cat_title: str) -> tuple[float | None, str | None]:
    t = cat_title.replace("Category:", "")
    tokens = re.findall(r"[^\W\d_]+|\d+", t)
    ints = [(i, int(tok)) for i, tok in enumerate(tokens) if re.match(r"^\d+$", tok)]
    non_year = [p for p in ints if not (1800 <= p[1] <= 2099)]
    num_idx = -1
    num = None
    pick_from = non_year or ints
    if pick_from:
        num_idx, y = pick_from[0]
        num = float(y)
    unit = None
    for tok in tokens:
        if re.match(r"^\d+$", tok):
            continue
        uk = unit_key(tok)
        if uk:
            unit = uk
    if num is None:
        num = words_to_number(t)
    if num is not None and unit is None and num_idx >= 0:
        unit = _loose_unit(tokens, num_idx)
    return num, unit


# ---------- сторона и год ----------

OBVERSE_MARKERS = [
    "аверс", "обверс", "avers", "obverse", "obv", "front", "лицев", "(a)", " a.",
]
REVERSE_MARKERS = [
    "реверс", "reverse", "rev", "back", "tails", "оборот", "(b)", " b.", "rv",
]


def detect_side(filename: str) -> str | None:
    low = _strip_prefix(filename).lower()
    has_ob = any(mk in low for mk in OBVERSE_MARKERS)
    has_rv = any(mk in low for mk in REVERSE_MARKERS)
    if has_ob and has_rv:
        return None
    if has_rv:
        return "reverse"
    if has_ob:
        return "obverse"
    return None


def extract_year(filename: str) -> int | None:
    m = re.findall(r"(1[89]\d{2}|20\d{2})", _strip_prefix(filename))
    return int(m[-1]) if m else None


COMMEMORATIVE_MARKERS = [
    "commemorative", "anniversary", "bullion", "jubilee", "medal",
    "памятн", "юбилейн",
]

NON_COIN_MARKERS = [
    "monument", "монумент", "replica", "макет", "giant toonie",
    "scale model", "модель",
]


def is_non_coin(filename: str) -> bool:
    low = _strip_prefix(filename).lower()
    return any(mk in low for mk in NON_COIN_MARKERS)


def is_commemorative(filename: str) -> bool:
    low = _strip_prefix(filename).lower()
    if RR_RE.match(low):
        return True
    return any(mk in low for mk in COMMEMORATIVE_MARKERS)


def file_url(title: str) -> str:
    name = title.replace("File:", "", 1)
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name.replace(" ", "_"))


# ---------- индекс и выбор кандидатов ----------

def build_index(items: list[dict], skip_commem: bool = True) -> dict[tuple[float, str], dict[str, list[dict]]]:
    """Индекс (num, unit) -> стороны. skip_commem=True — для существующих каталогов
    (оборотка не contaminated памятными); False — для новых стран (памятные помечаются
    тегом commem и идут в отдельный список)."""
    index: dict[tuple[float, str], dict[str, list[dict]]] = {}
    for item in items:
        if is_non_coin(item["file"]):
            continue
        commem = is_commemorative(item["file"])
        if skip_commem and commem:
            continue
        side = detect_side(item["file"])
        if side is None:
            continue
        year = extract_year(item["file"])
        num = unit = None
        for cat in reversed(item["path"]):
            n, u = denom_from_category(cat)
            if n is not None and u is not None:
                num, unit = n, u
                break
        if num is None or unit is None:
            num, unit = denom_from_filename(item["file"])
        if num is None or unit is None:
            continue
        key = canon_key(num, unit)
        index.setdefault(key, {"obverse": [], "reverse": []})
        index[key][side].append({"file": item["file"], "year": year, "path": item["path"],
                                 "commem": commem})
    return index


def years_set(years_str: str) -> set[int]:
    out = set()
    for m in re.finditer(r"(\d{4})\s*[-–—]\s*(\d{4})", years_str or ""):
        a, b = int(m.group(1)), int(m.group(2))
        if b - a <= 200:
            out.update(range(a, b + 1))
    for m in re.finditer(r"\b(\d{4})\b", years_str or ""):
        out.add(int(m.group(1)))
    return out


def pick(candidates: list[dict], want_years: set[int], used: set[str]) -> dict | None:
    """Строгий гейт (семантика раунда 5): год из диапазона, без fallback на чужой."""
    if not candidates:
        return None
    fresh = [c for c in candidates if file_url(c["file"]) not in used]
    pool = fresh or candidates
    if want_years:
        ym = [c for c in pool if c["year"] and c["year"] in want_years]
        return ym[0] if ym else None
    return pool[0]


def pick_fresh(candidates: list[dict], want_years: set[int], used: set[str]) -> dict | None:
    """Только из неиспользованных; year-гейт строгий, без fallback."""
    fresh = [c for c in candidates if file_url(c["file"]) not in used]
    if not fresh:
        return None
    if want_years:
        ym = [c for c in fresh if c["year"] and c["year"] in want_years]
        return ym[0] if ym else None
    return fresh[0]


# ---------- Wikidata: названия для новых стран ----------

def wd_labels(name_en: str) -> tuple[str | None, str | None, str | None]:
    data = api({"action": "wbsearchentities", "search": name_en, "language": "en",
                "type": "item", "limit": 3}, base=WD_API)
    if "_error" in data:
        return None, None, None
    hits = data.get("search", [])
    if not hits:
        return None, None, None
    ids = [h["id"] for h in hits[:3]]
    gdata = api({"action": "wbgetentities", "ids": "|".join(ids),
                 "props": "labels|descriptions|claims"}, base=WD_API)
    if "_error" in gdata:
        return None, None, None
    country_kw = ("country", "state", "republic", "nation", "sovereign", "city",
                  "federation", "union", "empire", "kingdom", "duchy",
                  "principality", "sultanate", "colony", "territory", "island")
    for qid in ids:
        ent = gdata.get("entities", {}).get(qid)
        if not ent:
            continue
        desc = ent.get("descriptions", {}).get("en", {}).get("value", "").lower()
        if any(k in desc for k in country_kw):
            return (qid,
                    ent.get("labels", {}).get("en", {}).get("value"),
                    ent.get("labels", {}).get("ru", {}).get("value"))
    # Fallback: данные уже загружены (labels|descriptions) — берём en/ru метки,
    # не отбрасывая ru (баг пустых issuer_ru у исторических сущностей)
    h = hits[0]
    ent = gdata.get("entities", {}).get(h["id"], {})
    return (h["id"],
            ent.get("labels", {}).get("en", {}).get("value") or h.get("label"),
            ent.get("labels", {}).get("ru", {}).get("value"))


# ---------- маппинг стран ----------

EXISTING_MAP = {
    "ukraine": "ukraine", "canada": "canada", "russia": "russia",
    "soviet union": "sssr", "united states": "usa",
    "germany": "germany", "france": "france", "italy": "italy",
    "spain": "spain", "poland": "poland", "netherlands": "netherlands",
    "belgium": "belgium", "austria": "austria", "greece": "greece",
    "portugal": "portugal", "bulgaria": "bulgaria", "croatia": "croatia",
    "estonia": "estonia", "latvia": "latvia", "lithuania": "lithuania",
    "finland": "finland", "slovakia": "slovakia", "slovenia": "slovenia",
    "cyprus": "cyprus", "malta": "malta", "luxembourg": "luxembourg",
    "monaco": "monaco", "andorra": "andorra", "san marino": "sanmarino",
    "vatican city": "vatican", "ireland": "ireland",
}

# Контейнеры, несмотря на паттерн 'Coins of X' (содержат другие страны/юнионы)
CONTAINER_SKIPS = {
    "british colonies", "dependencies", "former countries", "micronations",
    "monetary unions", "states with limited recognition",
    "the british crown dependencies", "the british overseas territories",
    "the central african states", "the crusader states",
    "the west african monetary union", "east caribbean states",
}

COUNTRY_RE = re.compile(r"^Category:Coins of (?:the )?(.+)$", re.IGNORECASE)

# COUNTRY_RE съедает ведущее "the " — записи CONTAINER_SKIPS с "the" иначе не
# матчатся (баг: 5 контейнеров попадали в todo как страны). Нормализуем обе формы.
CONTAINER_SKIPS_NORM = CONTAINER_SKIPS | {s.removeprefix("the ").strip()
                                          for s in CONTAINER_SKIPS}

# Раунд 6, дополнение покрытия (выявлено проверкой _container_check): дети
# контейнеров и исторические сущности вне ROOT — без них страны терялись бы.
SUPPLEMENT_CONTAINERS = [
    "Category:Coins of British colonies",
    "Category:Coins of East Caribbean States",
    "Category:Coins of dependencies",
    "Category:Coins of former countries",
    "Category:Coins of micronations",
    "Category:Coins of monetary unions",
    "Category:Coins of states with limited recognition",
    "Category:Coins of the British Crown Dependencies",
    "Category:Coins of the British Overseas Territories",
    "Category:Coins of the Central African States",
    "Category:Coins of the Crusader states",
    "Category:Coins of the West African monetary union",
]
# Контейнеры второго уровня: берём их детей (отдельные государства)
SUPPLEMENT_DEEP = [
    "Category:Coins of historical states of Italy",
]
# Сущности без шаблона 'Coins of X' — добавляются явно
SUPPLEMENT_EXPLICIT = [
    "Category:Abbasid coins",
    "Category:Almoravid coins",
    "Category:Fatimid coins",
    "Category:Umayyad coins",
    "Category:Ancient Roman coins",
    "Category:British East Indies merchant token",
    "Category:Gold Coast ackey",
    "Category:Coins of the Free City of Danzig (1920-1937)",
    "Category:Coins of the Free City of Danzig (Napoleonic)",
]
# Чистые имена для категорий с суффиксами источника/эпохи (иначе ключ/issuer мусорные)
NAME_OVERRIDES = {
    "Category:Coins of Saint Lucia from Gallica": "Saint Lucia",
    "Category:Abbasid coins": "Abbasid Caliphate",
    "Category:Almoravid coins": "Almoravid dynasty",
    "Category:Fatimid coins": "Fatimid Caliphate",
    "Category:Umayyad coins": "Umayyad Caliphate",
    "Category:Ancient Roman coins": "Ancient Rome",
    "Category:British East Indies merchant token": "British East Indies",
    "Category:Gold Coast ackey": "Gold Coast",
    "Category:Coins of the Free City of Danzig (1920-1937)": "Free City of Danzig",
}


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


UNIT_EN = {
    "hryvnia": "hryvnia", "kopek": "kopek", "cent": "cent", "penny": "penny",
    "ruble": "ruble", "dollar": "dollar", "grosh": "grosz", "mark": "mark",
    "zloty": "zloty", "euro": "euro", "lev": "lev", "stotinka": "stotinka",
    "karbovanets": "karbovanets",
}


def nominal_str(num: float, unit: str) -> str:
    u = UNIT_EN.get(unit, unit)
    return f"{num:g} {u}"


# ---------- обработка одной страны ----------

def _fold_unit(u: str) -> str:
    """Свёртка написания юнита: lekë->leke (регистр/диакритика). Нужна для
    сопоставления ключей каталога и index при разных написаниях."""
    return "".join(c for c in unicodedata.normalize("NFD", u.lower())
                   if not unicodedata.combining(c))


def _lenient_nominal(nominal: str) -> tuple[float | None, str | None]:
    """parse_nominal + fallback для loose-юнитов (apsar/lekë/qindar...).

    Строгий парсер не знает этих юнитов (unit_key -> None), из-за чего
    номиналы каталога считались 'отсутствующими' и auto-merge добавлял
    дубликаты тех же номиналов с другими файлами (баг Abkhazia +3)."""
    num, unit = parse_nominal(nominal)
    if num is not None and unit:
        return num, unit
    if num is not None:
        m = re.match(r"^(\d+(?:[.,]\d+)?)\s+(\S+)", nominal.strip())
        if m:
            return num, m.group(2).lower()
    return num, unit


def _ekey(num: float, unit: str) -> tuple[float, str]:
    """Ключ для сопоставления: euro-канон + свёртка юнита (обе стороны — так)."""
    cn = canon_key(num, unit)
    return (cn[0], _fold_unit(cn[1]))


def _auto_merge(path: str, index: dict, lines: list[str]) -> dict:
    """Дозаполнение АВТО-сгенерированного каталога (fill-only-missing).

    Зачем: при повторном прогоне «файл уже существует — пропуск» оставлял
    частичный каталог (созданный, например, во время троттлинга API) навсегда
    неполным. Здесь:
      - существующим circulating-записям добавляются только недостающие ссылки
        (строгий годовой гейт, дедуп через used);
      - номиналы из index, ДЕЙСТВИТЕЛЬНО отсутствующие в каталоге, добавляются
        новыми записями (circ/comm по маркерам памятных).
    Ключи сопоставления мягкие: loose-юниты (_lenient_nominal) + свёртка
    написания (_ekey), иначе '1 apsar' не матчится с index и добавляется дубль.
    Существующие ссылки и ручные правки никогда не перезаписываются."""
    ref = json.load(open(path, encoding="utf-8"))
    used: set[str] = set()
    existing_keys: set[tuple] = set()
    for group in ("circulating", "commemorative"):
        for entry in ref.get(group) or []:
            if entry.get("obverse_url"):
                used.add(entry["obverse_url"])
            if entry.get("reverse_url"):
                used.add(entry["reverse_url"])
            num, unit = _lenient_nominal(entry.get("nominal", ""))
            if num is not None and unit:
                existing_keys.add(_ekey(num, unit))
    # index со свёркнутыми ключами (lekë/leke -> один ключ; кандидаты сливаются)
    index_folded: dict[tuple, dict] = {}
    for (n, u), sides in index.items():
        k = _ekey(n, u)
        if k in index_folded:
            index_folded[k]["obverse"].extend(sides["obverse"])
            index_folded[k]["reverse"].extend(sides["reverse"])
        else:
            index_folded[k] = {"obverse": list(sides["obverse"]),
                               "reverse": list(sides["reverse"])}
    attached = 0
    for entry in ref.get("circulating", []) or []:
        num, unit = _lenient_nominal(entry.get("nominal", ""))
        if num is None or not unit:
            continue
        k = _ekey(num, unit)
        if k not in index_folded:
            continue
        want = years_set(normalize_years(entry.get("years", "")))
        if not want:
            continue  # строгий гейт: без годов не прикрепляем
        # circulating-записям — только НЕ-памятные кандидаты (политика раунда 5:
        # иначе файл с маркером 'commemorative' прилипает к circulating-записи)
        ob = rv = None
        if not entry.get("obverse_url"):
            ob_c = [c for c in index_folded[k]["obverse"] if not c.get("commem")]
            ob = pick_fresh(ob_c, want, used)
        if not entry.get("reverse_url"):
            rv_c = [c for c in index_folded[k]["reverse"] if not c.get("commem")]
            rv = pick_fresh(rv_c, want, used)
        if ob:
            entry["obverse_url"] = file_url(ob["file"])
            used.add(file_url(ob["file"]))
        if rv:
            entry["reverse_url"] = file_url(rv["file"])
            used.add(file_url(rv["file"]))
        if ob or rv:
            attached += 1
    added = 0
    for (num, unit), sides in sorted(index.items()):
        if _ekey(num, unit) in existing_keys:
            continue
        ob_c = [c for c in sides["obverse"] if not c.get("commem")]
        rv_c = [c for c in sides["reverse"] if not c.get("commem")]
        ob = pick_fresh(ob_c, set(), used)
        rv = pick_fresh(rv_c, set(), used)
        group = "circulating"
        if ob or rv:
            years = sorted({c["year"] for c in ob_c + rv_c if c["year"]})
            entry = {"nominal": nominal_str(num, unit)}
            if years:
                entry["years"] = ", ".join(str(y) for y in years[:40])
            if ob:
                entry["obverse_url"] = file_url(ob["file"])
                used.add(file_url(ob["file"]))
            if rv:
                entry["reverse_url"] = file_url(rv["file"])
                used.add(file_url(rv["file"]))
        else:
            ob_x = [c for c in sides["obverse"] if c.get("commem")]
            rv_x = [c for c in sides["reverse"] if c.get("commem")]
            ob2 = pick_fresh(ob_x, set(), used)
            rv2 = pick_fresh(rv_x, set(), used)
            if not ob2 and not rv2:
                continue
            group = "commemorative"
            years = sorted({c["year"] for c in ob_x + rv_x if c["year"]})
            entry = {"nominal": nominal_str(num, unit)}
            if years:
                entry["years"] = ", ".join(str(y) for y in years[:40])
            if ob2:
                entry["obverse_url"] = file_url(ob2["file"])
                used.add(file_url(ob2["file"]))
            if rv2:
                entry["reverse_url"] = file_url(rv2["file"])
                used.add(file_url(rv2["file"]))
        ref.setdefault(group, []).append(entry)
        existing_keys.add(_ekey(num, unit))  # lekë/leke-двойники не добавятся дважды
        added += 1
    with open(path, "w", encoding="utf-8") as f:
        json.dump(ref, f, ensure_ascii=False, indent=1)
    lines.append(f"  авто-каталог дозаполнен: +{attached} ссылок, +{added} номиналов")
    return {"status": "auto_merged", "attached": attached, "entries": added}


def process_country(title: str) -> tuple[str, list[str], dict]:
    m = COUNTRY_RE.match(title)
    short = NAME_OVERRIDES.get(title) or (
        m.group(1).strip() if m else title.replace("Category:", "").strip())
    low = short.lower()
    key = EXISTING_MAP.get(low) or slugify(short)
    lines = [f"\n===== {title} -> {key} ====="]
    stats = {"status": "?", "attached": 0, "entries": 0, "files": 0, "new": False}

    items = crawl_country(title)
    stats["files"] = len(items)
    is_existing = key in EXISTING_MAP.values()
    index = build_index(items, skip_commem=is_existing)
    if not index:
        samples = " | ".join(it["file"].replace("File:", "") for it in items[:6])
        lines.append(f"  DIAG empty index; sample files: {samples}")
    lines.append(f"  files={len(items)} denominations=" + ", ".join(
        f"{n:g}{u}" for (n, u) in sorted(index.keys())[:25]))

    if is_existing:
        issuer = EXISTING_MAP[low]
        path = os.path.join(REF_DIR, issuer + ".json")
        if not os.path.exists(path):
            lines.append(f"  WARN: каталог {issuer}.json не найден — пропуск")
            stats["status"] = "missing_catalog"
            return key, lines, stats
        ref = json.load(open(path, encoding="utf-8"))
        used: set[str] = set()
        for entry in ref.get("circulating", []) or []:
            if entry.get("obverse_url"):
                used.add(entry["obverse_url"])
            if entry.get("reverse_url"):
                used.add(entry["reverse_url"])
        attached = 0
        for entry in ref.get("circulating", []) or []:
            stats["entries"] += 1
            num, unit = parse_nominal(entry.get("nominal", ""))
            if num is None or unit is None:
                continue
            k = canon_key(num, unit)
            if k not in index:
                continue
            want = years_set(normalize_years(entry.get("years", "")))
            if not want:
                lines.append(f"    SKIP {entry.get('nominal')!r}: нет годов — строгий гейт")
                continue
            ob = None
            rv = None
            if not entry.get("obverse_url"):
                ob = pick_fresh(index[k]["obverse"], want, used)
            if not entry.get("reverse_url"):
                rv = pick_fresh(index[k]["reverse"], want, used)
            changed = False
            if ob:
                entry["obverse_url"] = file_url(ob["file"])
                used.add(file_url(ob["file"]))
                changed = True
            if rv:
                entry["reverse_url"] = file_url(rv["file"])
                used.add(file_url(rv["file"]))
                changed = True
            if changed:
                attached += 1
                lines.append(f"    + {entry.get('nominal')!r} "
                             f"obv={'Y' if ob else '-'} rev={'Y' if rv else '-'}")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(ref, f, ensure_ascii=False, indent=1)
        stats["attached"] = attached
        stats["status"] = "enriched"
        lines.append(f"  [{issuer}] добавлено {attached}/{stats['entries']} circulating "
                     f"(существующие ссылки сохранены)")
        return key, lines, stats

    # новая страна -> новый JSON-справочник
    path = os.path.join(REF_DIR, key + ".json")
    if os.path.exists(path):
        try:
            prev_notes = (json.load(open(path, encoding="utf-8")).get("notes") or "")
        except Exception:
            prev_notes = ""
        if prev_notes.startswith("Автоматически из Wikimedia Commons"):
            # авто-каталог предыдущего прогона: дозаполняем недостающее вместо
            # пропуска — иначе частичный каталог (например, созданный во время
            # троттлинга API) остаётся неполным навсегда
            stats.update(_auto_merge(path, index, lines))
            return key, lines, stats
        lines.append("  файл уже существует — пропуск (не перезаписываем)")
        stats["status"] = "exists"
        return key, lines, stats
    qid, label_en, label_ru = wd_labels(short)
    circ = []
    comm = []
    used: set[str] = set()
    for (num, unit), sides in sorted(index.items()):
        ob_c = [c for c in sides["obverse"] if not c.get("commem")]
        rv_c = [c for c in sides["reverse"] if not c.get("commem")]
        ob = pick_fresh(ob_c, set(), used)
        rv = pick_fresh(rv_c, set(), used)
        if ob or rv:
            years = sorted({c["year"] for c in ob_c + rv_c if c["year"]})
            entry = {"nominal": nominal_str(num, unit)}
            if years:
                entry["years"] = ", ".join(str(y) for y in years[:40])
            if ob:
                entry["obverse_url"] = file_url(ob["file"])
                used.add(file_url(ob["file"]))
            if rv:
                entry["reverse_url"] = file_url(rv["file"])
                used.add(file_url(rv["file"]))
            circ.append(entry)
        else:
            # номинал представлен только памятными монетами -> commemorative[]
            ob_x = [c for c in sides["obverse"] if c.get("commem")]
            rv_x = [c for c in sides["reverse"] if c.get("commem")]
            ob2 = pick_fresh(ob_x, set(), used)
            rv2 = pick_fresh(rv_x, set(), used)
            if not ob2 and not rv2:
                continue
            years = sorted({c["year"] for c in ob_x + rv_x if c["year"]})
            entry = {"nominal": nominal_str(num, unit)}
            if years:
                entry["years"] = ", ".join(str(y) for y in years[:40])
            if ob2:
                entry["obverse_url"] = file_url(ob2["file"])
                used.add(file_url(ob2["file"]))
            if rv2:
                entry["reverse_url"] = file_url(rv2["file"])
                used.add(file_url(rv2["file"]))
            comm.append(entry)
    if not circ and not comm:
        lines.append("  нет номиналов со ссылками — каталог не создан")
        stats["status"] = "no_data"
        return key, lines, stats
    doc = {
        "issuer": label_en or short,
        "issuer_ru": label_ru or "",
        "issuer_en": label_en or short,
        # sources — список СТРОК (соглашение раундов 1-5; C# StrList игнорирует
        # объекты, иначе ссылка на источник молча теряется)
        "sources": ["https://commons.wikimedia.org/wiki/" +
                    urllib.parse.quote(title.replace(" ", "_"))],
        "notes": ("Автоматически из Wikimedia Commons: номиналы/годы из названий "
                  "категорий и файлов; ссылки аверс/реверс — только при явных "
                  "маркерах сторон."),
        "circulating": circ,
    }
    if comm:
        doc["commemorative"] = comm
    if qid:
        doc["wikidata"] = qid
    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    stats["status"] = "new_catalog"
    stats["new"] = True
    stats["attached"] = len(circ)
    lines.append(f"  НОВЫЙ каталог {key}.json: {len(circ)} номиналов, wikidata={qid}")
    return key, lines, stats


# ---------- main ----------

def main():
    members = category_members(ROOT)
    subcats = sorted(m["title"] for m in members if m.get("ns") == 14)
    report: list[str] = [f"=== Раунд 6: полный охват {ROOT} ({len(subcats)} подкатегорий) ==="]

    todo, skipped = [], []
    for t in subcats:
        m = COUNTRY_RE.match(t)
        if not m:
            skipped.append((t, "тематическая/не страновая"))
            continue
        short = m.group(1).strip()
        if short.lower() in CONTAINER_SKIPS_NORM:
            why = ("контейнер (дети добавлены в обработку)"
                   if t in SUPPLEMENT_CONTAINERS else "контейнер (группа стран)")
            skipped.append((t, why))
            continue
        todo.append(t)

    # Дополнение покрытия: дети контейнеров + исторические сущности вне ROOT
    seen_titles = set(todo)
    extra: list[str] = []
    for cont in SUPPLEMENT_CONTAINERS:
        for m_ in category_members(cont):
            if m_.get("ns") != 14:
                continue
            t = m_["title"]
            if t in seen_titles or not COUNTRY_RE.match(t) or t in SUPPLEMENT_DEEP:
                continue
            seen_titles.add(t)
            todo.append(t)
            extra.append(t)
    for cont in SUPPLEMENT_DEEP:
        for m_ in category_members(cont):
            if m_.get("ns") != 14:
                continue
            t = m_["title"]
            if t in seen_titles:
                continue
            seen_titles.add(t)
            todo.append(t)
            extra.append(t)
    for t in SUPPLEMENT_EXPLICIT:
        if t in seen_titles:
            continue
        seen_titles.add(t)
        todo.append(t)
        extra.append(t)
    todo.sort()

    report.append(f"к обработке: {len(todo)} "
                  f"(в т.ч. +{len(extra)} из контейнеров/исторических сущностей); "
                  f"пропущено: {len(skipped)}")
    for t, why in skipped:
        report.append(f"  SKIP {t}: {why}")

    summary: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=CRAWL_WORKERS) as ex:
        futs = {ex.submit(process_country, t): t for t in todo}
        done = 0
        for fu in as_completed(futs):
            title = futs[fu]
            try:
                key, lines, stats = fu.result()
            except Exception as e:
                key = slugify(title.replace("Category:", ""))
                lines = [f"\n===== {title} =====", f"  ОШИБКА {type(e).__name__}: {e}"]
                stats = {"status": "error", "attached": 0, "entries": 0}
            report.extend(lines)
            summary[key] = stats
            done += 1
            # инкрементальный отчёт — обрабатываем по мере поступления
            with open(REPORT_PATH, "w", encoding="utf-8") as f:
                f.write("\n".join(report) + "\n")
            if done % 20 == 0:
                print(f"progress {done}/{len(todo)}")

    report.append("\n=== COVERAGE SUMMARY ===")
    counts: dict[str, int] = {}
    for key, st in sorted(summary.items()):
        counts[st["status"]] = counts.get(st["status"], 0) + 1
        report.append(f"  {key}: {st['status']} attached={st.get('attached', 0)} "
                      f"files={st.get('files', 0)}")
    for t, why in skipped:
        report.append(f"  {slugify(t.replace('Category:', ''))}: skipped ({why})")
    report.append("Итого по статусам: " +
                  ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    with _lock:
        json.dump(_cache, open(CACHE_PATH, "w", encoding="utf-8"), ensure_ascii=False)
    print("report ->", REPORT_PATH)


if __name__ == "__main__":
    main()