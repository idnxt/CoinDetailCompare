# -*- coding: utf-8 -*-
"""Применение ручных привязок из _manual_map.py с sanity-проверками.

Использование: python _apply_manual.py [--dry] [--force]
Проверки: запись существует; catalog_numbers пуст (или --force); год записи
пересекается с годами кандидата в томах (предупреждение, не блок).
"""
import io, sys, json, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"
sys.path.insert(0, HERE)

DRY = "--dry" in sys.argv
FORCE = "--force" in sys.argv

from _manual_map import MANUAL
from _match_krause import load_index, norm_country, ISSUER_MAP, date_years

idx = load_index()
REF_RE = re.compile(r"\b(KM|Y|C|Fr|X)#\s*([\w\.]+)")

by_cat = {}
for (cat, grp, i), cn in MANUAL.items():
    by_cat.setdefault(cat, []).append((grp, i, cn))

total = 0
for cat, items in sorted(by_cat.items()):
    path = os.path.join(REF, cat + ".json")
    if not os.path.exists(path):
        print(f"!! {cat}: нет файла")
        continue
    d = json.load(open(path, encoding="utf-8"))
    countries = ISSUER_MAP.get(cat, [])
    cands_by_ref = {}
    for c in countries:
        for e in idx.get(norm_country(c), []):
            cands_by_ref.setdefault(e.get("ref"), []).append(e)

    applied = 0
    warns = []
    for grp, i, cn in items:
        entries = d.get(grp) or []
        if i >= len(entries):
            warns.append(f"{cat} {grp}#{i}: индекс вне диапазона ({len(entries)})")
            continue
        e = entries[i]
        old = (e.get("catalog_numbers") or "").strip()
        if old and not FORCE:
            warns.append(f"{cat} {grp}#{i}: уже заполнено {old!r} — пропуск")
            continue
        # sanity: годы записи vs годы кандидатов
        entry_years = date_years(str(e.get("years") or ""))
        ok_year = None
        for pfx, num in REF_RE.findall(cn):
            want = f"{pfx}#{num}"
            for cand in cands_by_ref.get(want, []):
                # нормализация: '2006P'/'ND (1967)' -> {'2006'} / {} (иначе ложные
                # срабатывания на датах с суффиксом монетного двора)
                cy = set()
                for dt in (cand.get("dates") or []):
                    cy |= date_years(str(dt))
                if not cy:
                    ok_year = None  # нет данных (пусто или ND) — нейтрально
                elif entry_years and not (entry_years & cy):
                    warns.append(f"{cat} {grp}#{i}: {cn} -> годы не пересекаются "
                                 f"(запись {sorted(entry_years)[:4]} vs cand {sorted(cy)[:4]})")
                    ok_year = False
                else:
                    ok_year = True
        e["catalog_numbers"] = cn
        applied += 1
        total += 1

    if not DRY:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
    print(f"{cat}: применено {applied}/{len(items)}" + (" [DRY]" if DRY else ""))
    for w in warns:
        print(f"   !! {w}")

print(f"\nИТОГО: {total}" + (" (DRY-RUN, не записано)" if DRY else " (записано)"))