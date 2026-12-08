# -*- coding: utf-8 -*-
"""Обогащение reference-каталогов ссылками на аверс/реверс из Wikimedia Commons.

Ключевые принципы (раунд 5):
  * GROUP-AWARE: для оборотных записей обходим только категории оборотки
    («Circulation coins of X» / категории-номиналы), для памятных — памятные.
    Иначе в оборотку попадают comemorative/bullion-изображения (проверено на UA).
  * YEAR-PREFERENCE: из нескольких кандидатов выбираем файл с годом из диапазона
    записи; если года нет — берём первый (но только внутри «правильной» группы).
  * DEDUP: не крепим одно и то же изображение к разным записям, пока есть выбор.
  * Конфиден-гейт: сторона определяется явными маркерами в имени файла; если
    стороны нет — запись пропускаем (лучше меньше ссылок, но верных).

Кэш категорий: tools/refcrawl/_commons_cache.json.
"""
from __future__ import annotations

import json
import os
import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request

CTX = ssl._create_unverified_context()
UA = "CoinDetailCompare/1.0 (catalog enrichment; contact: local)"
API = "https://commons.wikimedia.org/w/api.php"

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(HERE, "_commons_cache.json")
REPORT_PATH = os.path.join(HERE, "commons_images_report.txt")
REF_DIR = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"
MAX_DEPTH = 3

# issuer -> {group: [корневые категории Commons]}
# group: "circulating" | "commemorative". Пока обрабатываем circulating.
COUNTRY_CONFIG: dict[str, dict[str, list[str]]] = {
    "ukraine": {
        "circulating": ["Category:Circulation coins of Ukraine"],
    },
    "canada": {
        "circulating": ["Category:Coins of Canada by denomination"],
    },
    # RU: оборотка — только современные (1992+) категории Federation; имперские
    # by-year и RR-каталоги памятных отсекаются строгим год-гейтом + фильтром.
    "russia": {
        "circulating": [
            "Category:Coins of the Russian Federation, 1992-1993",
            "Category:Coins of the Russian Federation, 1997",
            "Category:Obverses of coins of the Russian Federation",
            "Category:Reverses of coins of the Russian Federation",
        ],
    },
}

_cache: dict[str, list[dict]] = {}
if os.path.exists(CACHE_PATH):
    try:
        _cache = json.load(open(CACHE_PATH, encoding="utf-8"))
    except Exception:
        _cache = {}


def api(params: dict, retries: int = 6) -> dict:
    params.setdefault("format", "json")
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, context=CTX, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries - 1:
                time.sleep(4 * (attempt + 1))
                continue
            print(f"  !! HTTP {e.code} {url[:110]}")
            return {}
        except Exception as e:
            print(f"  !! {type(e).__name__}: {e}")
            return {}


def category_members(title: str) -> list[dict]:
    if title in _cache:
        return _cache[title]
    out, cont = [], {}
    while True:
        p = {"action": "query", "list": "categorymembers", "cmtitle": title,
             "cmlimit": 500, **cont}
        data = api(p)
        out.extend(data.get("query", {}).get("categorymembers", []))
        cont = data.get("continue", {})
        if not cont:
            break
        time.sleep(1.0)
    _cache[title] = out
    time.sleep(1.0)
    return out


def crawl(root: str, depth: int = 0, seen: set | None = None) -> list[dict]:
    if seen is None:
        seen = set()
    if root in seen or depth > MAX_DEPTH:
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
        for f in crawl(sc, depth + 1, seen):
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


def parse_nominal(nominal: str) -> tuple[float | None, str | None]:
    n = nominal.strip()
    m = re.match(r"^€\s*(\d+[.,]\d{2})$", n)
    if m:
        return float(m.group(1).replace(",", ".")), "euro"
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


def _strip_prefix(title: str) -> str:
    """Убрать префикс 'File:'/'Category:' — маркеры ищем в чистом имени."""
    for pfx in ("File:", "Category:"):
        if title.startswith(pfx):
            return title[len(pfx):]
    return title


def denom_from_filename(filename: str) -> tuple[float | None, str | None]:
    """Номинал из имени файла (RU by-side cats: '1 Russian Ruble Obverse 2016.png').

    Guard: не принимаем числа-номера каталогов (RR5xxx-xxxx) и года."""
    low = _strip_prefix(filename).lower()
    if RR_RE.match(low):
        return None, None
    tokens = re.findall(r"[^\W\d_]+|\d+(?:[.,]\d+)?", filename)
    num = None
    unit = None
    for tok in tokens:
        if re.match(r"^\d+$", tok):
            y = int(tok)
            # года (18xx/19xx/20xx) не считаем номиналом
            if 1800 <= y <= 2099 and num is None:
                continue
            if num is None:
                num = float(tok)
            continue
        uk = unit_key(tok)
        if uk:
            unit = uk
    return num, unit


def denom_from_category(cat_title: str) -> tuple[float | None, str | None]:
    t = cat_title.replace("Category:", "")
    tokens = re.findall(r"[^\W\d_]+|\d+", t)
    num = None
    unit = None
    for tok in tokens:
        if re.match(r"^\d+$", tok):
            if num is None:
                num = float(tok)
            continue
        uk = unit_key(tok)
        if uk:
            unit = uk
    if num is None:
        num = words_to_number(t)
    return num, unit


# ---------- сторона и год ----------

OBVERSE_MARKERS = [
    "аверс", "обверс", "аверс", "avers", "obverse", "obv", "front", "лицев", "(a)", " a.",
]
REVERSE_MARKERS = [
    "реверс", "reverse", "rev", "back", "tails", "оборот", "(b)", " b.", "rv",
]


def detect_side(filename: str) -> str | None:
    """Сторона по явным маркерам. Если в имени есть МАРКЕРЫ ОБОИХ сторон
    ('Obv and Rev', 'аверс и реверс') — это совмещённое изображение,
    возвращаем None (не крепим ни к аверсу, ни к реверсу)."""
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


# Явно памятные/инвестиционные маркеры — не крепим к оборотным записям.
COMMEMORATIVE_MARKERS = [
    "commemorative", "anniversary", "bullion", "jubilee", "medal",
    "памятн", "юбилейн",
]

# Не-монетные объекты (монументы, макеты, масштабные модели) — не крепим.
NON_COIN_MARKERS = [
    "monument", "монумент", "replica", "макет", "giant toonie",
    "scale model", "модель",
]


def is_non_coin(filename: str) -> bool:
    low = _strip_prefix(filename).lower()
    return any(mk in low for mk in NON_COIN_MARKERS)

# RR-каталожные номера (RR5xxx-xxxx) — это памятные/инвестиционные монеты;
# у них нет слов-маркеров, поэтому отдельно отсекаем по префиксу имени.
RR_RE = re.compile(r"^RR\d{4}", re.IGNORECASE)


def is_commemorative(filename: str) -> bool:
    low = _strip_prefix(filename).lower()
    if RR_RE.match(low):
        return True
    return any(mk in low for mk in COMMEMORATIVE_MARKERS)


def file_url(title: str) -> str:
    name = title.replace("File:", "", 1)
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name.replace(" ", "_"))


# ---------- индекс и сопоставление ----------

def build_index(roots: list[str], skip_commemorative: bool = False) -> dict[tuple[float, str], dict[str, list[dict]]]:
    index: dict[tuple[float, str], dict[str, list[dict]]] = {}
    for root in roots:
        for item in crawl(root):
            if skip_commemorative and (is_commemorative(item["file"]) or is_non_coin(item["file"])):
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
                # fallback: номинал из имени файла (RU by-side cats)
                num, unit = denom_from_filename(item["file"])
            if num is None or unit is None:
                continue
            index.setdefault((num, unit), {"obverse": [], "reverse": []})
            index[(num, unit)][side].append(
                {"file": item["file"], "year": year, "path": item["path"]})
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
    """Строгий гейт: если у записи есть годы — крепим ТОЛЬКО файл с годом из
    диапазона (сначала неиспользованный). Файлы без года и с чужим годом —
    пропускаем (иначе риск крепнуть имперскую/памятную монету к современной
    записи). Если у записи годов нет — берём первый."""
    if not candidates:
        return None
    fresh = [c for c in candidates if file_url(c["file"]) not in used]
    pool = fresh or candidates
    if want_years:
        ym = [c for c in pool if c["year"] and c["year"] in want_years]
        return ym[0] if ym else None
    return pool[0]


def load_ref(filename: str):
    with open(os.path.join(REF_DIR, filename), "r", encoding="utf-8") as f:
        return json.load(f)


def save_ref(filename: str, data):
    with open(os.path.join(REF_DIR, filename), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def enrich(issuer: str, groups: dict[str, list[str]], report: list[str]) -> None:
    filename = issuer + ".json"
    if not os.path.exists(os.path.join(REF_DIR, filename)):
        report.append(f"[{issuer}] нет файла {filename} — пропуск")
        return
    ref = load_ref(filename)
    used: set[str] = set()
    report.append(f"\n===== {issuer} =====")
    total_attached = 0
    for group, roots in groups.items():
        if not roots:
            continue
        index = build_index(roots, skip_commemorative=(group == "circulating"))
        report.append(f"  [{group}] denominations: " + ", ".join(
            f"{n:g}{u}" for (n, u) in sorted(index.keys())))
        for entry in ref.get(group, []):
            num, unit = parse_nominal(entry.get("nominal", ""))
            if num is None or unit is None:
                continue
            key = (num, unit)
            if key not in index:
                continue
            want = years_set(entry.get("years", ""))
            ob = pick(index[key]["obverse"], want, used)
            rv = pick(index[key]["reverse"], want, used)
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
                total_attached += 1
                report.append(f"    + {entry.get('nominal')!r} [{group}] "
                              f"obv={'Y' if ob else '-'} rev={'Y' if rv else '-'}")
    save_ref(filename, ref)
    report.append(f"  прикреплено: {total_attached}")


def main():
    report = []
    for issuer, groups in COUNTRY_CONFIG.items():
        try:
            enrich(issuer, groups, report)
        except Exception as e:
            report.append(f"[{issuer}] ОШИБКА {type(e).__name__}: {e}")
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(_cache, f, ensure_ascii=False)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(report))
    print("report ->", REPORT_PATH)


if __name__ == "__main__":
    main()