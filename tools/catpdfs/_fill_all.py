# -*- coding: utf-8 -*-
"""Заполнение catalog_numbers ВСЕХ записей без номера из SCOWC (v2).

Приоритеты: максимальное наполнение, саммаризация (номера типов, а не
дословные комментарии), отсутствие дубликатов.

Правила назначения:
  1. Кандидаты с пересечением годов (первый проход — групповая фильтрация;
     если у circulating-записи нет пересечения — второй проход допускает
     памятные записи SCOWC, напр. state quarters США).
  2. Если серия записи однозначно матчится в subject одного кандидата —
     берётся он (разрешение спорных памятных).
  3. Иначе назначаются ВСЕ кандидаты с пересечением годов (дедуп по
     (том, ref), сортировка по убыванию пересечения) — саммаризация типа/
     серии; лимит MAX_REFS на запись. Больше лимита — пропуск с причиной.
  4. multi_nominal-артефакты и записи без пересечения годов — пропуск + отчёт.

Режимы: python _fill_all.py           # dry-run + отчёт пропусков
        python _fill_all.py --apply   # применить + журнал
"""
import glob
import io
import json
import os
import sys
from collections import Counter

if getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

sys.path.insert(0, HERE)
from _match_krause import (ISSUER_MAP, entry_years, load_index,  # noqa: E402
                           match_entry, subject_matches)
from _apply_krause import fmt_ref, is_multi_nominal  # noqa: E402

MAX_REFS = 12  # максимум номеров на одну запись (иначе — ручной разбор)


def pick_refs(e, idx, name, countries, g):
    """-> (refs_list|None, reason). refs_list пустой => нечего назначать."""
    yrs = entry_years(e)
    scored = match_entry(e, idx, name, countries, group=g)
    if not scored and g == "circulating":
        # второй проход: запись помечена circulating, но может быть памяткой
        scored2 = match_entry(e, idx, name, countries, group=g,
                              allow_commem=True)
        if scored2:
            scored = scored2
    cands_all = [c for _ov, _t, c in scored]
    # запись без годов: годовой гейт невозможен — берём только единственного
    # кандидата (совпадение по стране+номиналу), иначе пропуск
    if not yrs:
        if len(cands_all) == 1:
            return [fmt_ref(cands_all[0]["ref"])], ""
        return None, ("NO_YEAR_MULTI" if cands_all else "NO_CANDIDATE")
    overlap = [(ov, c) for ov, _t, c in scored if ov > 0]
    if not overlap and g == "circulating":
        scored2 = match_entry(e, idx, name, countries, group=g,
                              allow_commem=True)
        overlap = [(ov, c) for ov, _t, c in scored2 if ov > 0]
    if not overlap:
        return None, ("NO_CANDIDATE" if not cands_all else "NO_YEAR_OVERLAP")
    overlap.sort(key=lambda x: (-x[0], x[1]["ref"]))
    best_ov = overlap[0][0]
    # полное покрытие: если лучший кандидат покрывает ВСЕ годы записи и он
    # единственный на этом уровне — берём только его (типовая монета с ясным
    # типом, напр. Flying Eagle cent 1856-58 -> KM#85, без соседних типов)
    if best_ov == len(yrs):
        overlap = [(ov, c) for ov, c in overlap if ov == best_ov]
    cands = [c for _ov, c in overlap]
    # subject-дизамбигуация: серия однозначно указывает на одного кандидата
    series = str(e.get("series") or "").strip()
    if len(cands) > 1 and series:
        matched = [c for c in cands if subject_matches(series, c.get("subject", ""))]
        if len(matched) == 1:
            return [fmt_ref(matched[0]["ref"])], ""
    if len(cands) > MAX_REFS:
        return None, f"TOO_MANY_CANDIDATES({len(cands)})"
    # дедуп по отображаемому номеру (один ref в разных томах -> один текст)
    seen: set[str] = set()
    refs: list[str] = []
    for c in cands:
        r = fmt_ref(c["ref"])
        if r not in seen:
            seen.add(r)
            refs.append(r)
    return refs, ""


def main():
    apply_mode = "--apply" in sys.argv
    idx = load_index()
    plan = []          # (path, name, g, i, refs_joined)
    skips = Counter()  # reason -> count
    skip_examples = {}
    filled_by_cat = Counter()
    for p in sorted(glob.glob(REF + "\\*.json")):
        name = os.path.basename(p)[:-5]
        countries = ISSUER_MAP.get(name)
        d = json.load(open(p, encoding="utf-8"))
        for g in ("circulating", "commemorative"):
            for i, e in enumerate(d.get(g) or []):
                if (e.get("catalog_numbers") or "").strip():
                    continue  # уже заполнено
                if not countries:
                    skips["NO_SCOWC_COUNTRY"] += 1
                    skip_examples.setdefault("NO_SCOWC_COUNTRY",
                                             (name, g, i, e.get("nominal", "")))
                    continue
                if is_multi_nominal(e.get("nominal", "")):
                    skips["MULTI_NOMINAL"] += 1
                    skip_examples.setdefault("MULTI_NOMINAL",
                                             (name, g, i, e.get("nominal", "")))
                    continue
                refs, reason = pick_refs(e, idx, name, countries, g)
                if refs is None:
                    skips[reason.split("(")[0]] += 1
                    skip_examples.setdefault(reason.split("(")[0],
                                             (name, g, i, e.get("nominal", "")))
                    continue
                if not refs:
                    continue
                plan.append((p, name, g, i, "; ".join(refs)))
                filled_by_cat[name] += 1

    print("=== план заполнения ===")
    # компактный вывод по каталогам с примерами
    by_cat: dict[str, list] = {}
    for p, name, g, i, refs in plan:
        by_cat.setdefault(name, []).append((g, i, refs))
    for name in sorted(by_cat):
        items = by_cat[name]
        print(f"\n### {name}: +{len(items)}")
        for g, i, refs in items[:6]:
            print(f"  [{g}#{i}] -> {refs[:90]}")
        if len(items) > 6:
            print(f"  ... ещё {len(items)-6}")

    print("\n=== пропуски по причинам ===")
    for reason, n in skips.most_common():
        ex = skip_examples.get(reason)
        print(f"  {reason:24} {n:5}  пример: {ex}")

    total = sum(filled_by_cat.values())
    print(f"\nИТОГО к заполнению: {total} записей в {len(filled_by_cat)} каталогах")

    if apply_mode:
        by_path: dict[str, list] = {}
        for p, name, g, i, refs in plan:
            by_path.setdefault(p, []).append((g, i, refs))
        journal = []
        for path, items in by_path.items():
            d = json.load(open(path, encoding="utf-8"))
            for g, i, refs in items:
                target = d[g][i]
                existing = (target.get("catalog_numbers") or "").strip()
                target["catalog_numbers"] = (f"{existing}; {refs}"
                                             if existing else refs)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
            journal.append(f"{os.path.basename(path)[:-5]}: +{len(items)}")
        with open(os.path.join(HERE, "_fill_journal.txt"), "a",
                  encoding="utf-8") as f:
            f.write("\n".join(journal) + "\n")
        print("\n=== применено ===")
        for line in journal:
            print("  " + line)


if __name__ == "__main__":
    main()
