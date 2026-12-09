# -*- coding: utf-8 -*-
"""Дедупликация записей справочников.

Правило: записи одинаковые по (nominal, years, series, mints, metal, notes) —
дубликаты одной и той же монеты. Из группы сохраняется запись с наиболее
заполненными URL; недостающие obverse/reverse_url мержатся из дублей.
Разные notes/series (разные дизайны в серии) НЕ считаются дубликатами.

Режимы: python _dedup_refs.py           # dry-run
        python _dedup_refs.py --apply   # применить + журнал
"""
import glob
import io
import json
import os
import sys

if getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"


def key_of(e):
    return (str(e.get("nominal", "")).strip().lower(),
            str(e.get("years", ""))[:24],
            str(e.get("series", "")).strip().lower(),
            tuple(sorted(str(m) for m in (e.get("mints") or []))),
            str(e.get("metal", "")).strip().lower(),
            str(e.get("notes", "")).strip().lower())


def url_score(e):
    return sum(1 for k in ("obverse_url", "reverse_url") if (e.get(k) or "").strip())


def keep_score(e):
    """Ранг для выбора 'лучшей' записи группы: URL, затем каталожный номер."""
    return (url_score(e), 1 if (e.get("catalog_numbers") or "").strip() else 0)


def dedup_catalog(d, apply_mode, log):
    removed = 0
    merged_urls = 0
    for g in ("circulating", "commemorative"):
        items = d.get(g) or []
        if not items:
            continue
        groups: dict[tuple, list] = {}
        for i, e in enumerate(items):
            groups.setdefault(key_of(e), []).append((i, e))
        new_items = []
        for k, grp in groups.items():
            if len(grp) == 1:
                new_items.append(grp[0][1])
                continue
            # выбираем «лучшую» запись (URL, затем каталожный номер),
            # мержим недостающие URL из дублей; при равенстве — первая по индексу
            grp_sorted = sorted(grp, key=lambda x: x[0])
            grp_sorted.sort(key=lambda x: keep_score(x[1]), reverse=True)
            best = dict(grp_sorted[0][1])
            for _, e in grp_sorted[1:]:
                for ukey in ("obverse_url", "reverse_url"):
                    if not (best.get(ukey) or "").strip() and (e.get(ukey) or "").strip():
                        best[ukey] = e[ukey]
                        merged_urls += 1
                removed += 1
            new_items.append(best)
        log.append((g, len(items), len(new_items), removed, merged_urls))
        if apply_mode:
            d[g] = new_items
    return removed, merged_urls


def main():
    apply_mode = "--apply" in sys.argv
    total_removed = 0
    journal = []
    for p in sorted(glob.glob(REF + "\\*.json")):
        name = os.path.basename(p)[:-5]
        d = json.load(open(p, encoding="utf-8"))
        log = []
        removed, merged = dedup_catalog(d, apply_mode, log)
        if removed:
            total_removed += removed
            detail = "; ".join(f"{g}: {old}->{new} (-{rem}, +url{mrg})"
                               for g, old, new, rem, mrg in log if rem)
            journal.append(f"{name}: -{removed} дублей (смержено URL: {merged}) [{detail}]")
            print(f"{name}: -{removed} дублей (смержено URL: {merged})")
            for g, old, new, rem, mrg in log:
                if rem:
                    print(f"    {g}: {old} -> {new} (-{rem}, +url{mrg})")
        if apply_mode and removed:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"\nИТОГО удалено дублей: {total_removed}")
    if apply_mode and journal:
        with open(os.path.join(HERE, "_dedup_journal.txt"), "a", encoding="utf-8") as f:
            f.write("\n".join(journal) + "\n")


if __name__ == "__main__":
    main()
