# -*- coding: utf-8 -*-
"""Применение EXACT-матчей Краузе к reference-каталогам.

Берёт ТОЛЬКО уникальных кандидатов с пересечением годов (EXACT) — результат
ручной валидации матчера. AMBIG/NOYEAR/NONE не применяются (ждут дизайна).

Формат catalog_numbers: строка (C# string), номера через "; ", префикс источника
сохраняется: "KM# 997", "Y# 303", "C# 151.3". Существующие значения (OpenNumismat)
дополняются, а не перезаписываются.

Режимы:
  python _apply_krause.py             # dry-run: компактный список в stdout
  python _apply_krause.py --apply     # применить + журнал в _apply_journal.txt
"""
import glob
import io
import json
import os
import re
import sys
from collections import Counter

if getattr(sys.stdout, "encoding", "").lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
REF = r"E:\CoinDetailCompare\src\CoinDetailCompare.App\Resources\references"

sys.path.insert(0, HERE)
from _match_krause import ISSUER_MAP, load_index, match_entry  # noqa: E402


def fmt_ref(ref: str) -> str:
    """'KM#997' -> 'KM# 997' (пробел после решётки для читаемости)."""
    return ref.replace("#", "# ")


# номинал-перечисление нескольких монет («1 доллар, 1 цент, 10 долларов, ...») —
# артефакт авто-каталога, не одна монета; такой KM# присваивать нельзя.
# Требует БУКВУ перед запятой: «2,5 стотинки» — десятичная дробь (не перечисление),
# «1 доллар, 1 цент» — перечисление (буквы «доллар» перед запятой).
MULTI_NOM_RE = re.compile(r"\d+[^\d]*[A-Za-zА-Яа-яЁё][^,]*,\s*\d+")


def is_multi_nominal(nom: str) -> bool:
    if not nom:
        return False
    # евро-форматы «€0,01»/«0,01 €»/«2 EUR» — легитимные, не перечисления
    s = nom.strip()
    if re.match(r"^€\s*\d+[.,]\d+$", s) or \
            re.match(r"^\d+(?:[.,]\d+)?\s*€$", s) or \
            re.match(r"^\d+(?:[.,]\d+)?\s*(eur|euro|евро)$", s, re.I):
        return False
    return bool(MULTI_NOM_RE.search(nom))


def collect(idx, apply_mode, only=None):
    """Возвращает (план, статистика). План: список записей для изменения.

    only — имя каталога (usa/canada/...) или None (все)."""
    plan = []   # (path, name, group, i, entry, ref_display, cand_info)
    stats = {}
    files = sorted(glob.glob(REF + "\\*.json"))
    for p in files:
        name = os.path.basename(p)[:-5]
        if only and name != only:
            continue
        countries = ISSUER_MAP.get(name)
        if not countries:
            continue
        d = json.load(open(p, encoding="utf-8"))
        cnt = {"EXACT": 0, "skip_existing": 0, "multi_nominal": 0,
               "AMBIG": 0, "NOYEAR": 0, "NONE": 0}
        for g in ("circulating", "commemorative"):
            for i, e in enumerate(d.get(g) or []):
                if is_multi_nominal(e.get("nominal", "")):
                    cnt["multi_nominal"] += 1
                    continue
                scored = match_entry(e, idx, name, countries, group=g)
                if not scored:
                    cnt["NONE"] += 1
                    continue
                best_ov = scored[0][0]
                if best_ov <= 0:
                    cnt["NOYEAR"] += 1
                    continue
                tied = [s for s in scored if s[0] == best_ov]
                if len(tied) != 1:
                    cnt["AMBIG"] += 1
                    continue
                cand = tied[0][2]
                ref_disp = fmt_ref(cand["ref"])
                existing = (e.get("catalog_numbers") or "").strip()
                if ref_disp in existing:
                    cnt["skip_existing"] += 1
                    continue
                cnt["EXACT"] += 1
                plan.append((p, name, g, i, e, ref_disp, cand))
        stats[name] = cnt
    return plan, stats


def dry_run(plan):
    cur = None
    for p, name, g, i, e, ref_disp, cand in plan:
        if name != cur:
            print(f"\n### {name}")
            cur = name
        yrs = str(e.get("years", ""))[:36]
        dates = ",".join(cand.get("dates") or [])[:40]
        print(f"  [{g}#{i}] {e.get('nominal','')!r} {yrs!r}"
              f" -> {ref_disp} {cand.get('denom','')[:26]!r}"
              f" p{cand['page']} [{dates}]")


def apply_plan(plan):
    by_path: dict[str, list] = {}
    for item in plan:
        by_path.setdefault(item[0], []).append(item)
    journal = []
    for path, items in by_path.items():
        d = json.load(open(path, encoding="utf-8"))
        for p, name, g, i, e, ref_disp, cand in items:
            # модифицируем объект в СВЕЖЕ загруженном d (e из плана — из
            # другого load, его правки потеряются при записи d)
            target = d[g][i]
            existing = (target.get("catalog_numbers") or "").strip()
            target["catalog_numbers"] = (f"{existing}; {ref_disp}"
                                         if existing else ref_disp)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        journal.append(f"{os.path.basename(path)[:-5]}: +{len(items)} "
                       f"({', '.join(sorted({it[2] for it in items}))})")
    with open(os.path.join(HERE, "_apply_journal.txt"), "a", encoding="utf-8") as f:
        f.write("\n".join(journal) + "\n")
    return journal


def drop_duplicate_refs(plan, stats):
    """Если в рамках одного каталога И ГРУППЫ >=2 записей матчатся в ОДИН и тот
    же ref — не применяем ни одну (невозможно определить, какая запись какому
    номеру соответствует; требует ручного разбора по дизайну).

    Дедуп PER-GROUP: одна и та же монета может быть в списках circulating И
    commemorative справочника (напр. штатный quarter) — это две разные записи,
    обе корректно correspondence одному KM#; их НЕ отбрасываем. Внутри одной
    группы конфликт остаётся ambiguously и отбрасывается."""
    by_key = Counter((name, g, ref) for _, name, g, _, _, ref, _ in plan)
    dropped = 0
    out = []
    for item in plan:
        name, g, ref = item[1], item[2], item[5]
        if by_key[(name, g, ref)] >= 2:
            dropped += 1
            stats[name]["dup_ref"] = stats[name].get("dup_ref", 0) + 1
            continue
        out.append(item)
    return out, dropped


def main():
    apply_mode = "--apply" in sys.argv
    only = None
    if "--catalog" in sys.argv:
        only = sys.argv[sys.argv.index("--catalog") + 1]
    idx = load_index()
    plan, stats = collect(idx, apply_mode, only=only)
    plan, dropped = drop_duplicate_refs(plan, stats)

    print("=== статистика EXACT-кандидатов ===")
    tot = 0
    for name, cnt in sorted(stats.items()):
        tot += cnt["EXACT"] - cnt.get("dup_ref", 0)
        extra = f" dup_ref={cnt.get('dup_ref', 0)}" if cnt.get("dup_ref") else ""
        print(f"{name:22} EXACT={cnt['EXACT']:>4} multi_nom={cnt['multi_nominal']:>3} "
              f"skip_exist={cnt['skip_existing']:>3} AMBIG={cnt['AMBIG']:>4} "
              f"NOYEAR={cnt['NOYEAR']:>4} NONE={cnt['NONE']:>4}{extra}")
    print(f"ИТОГО к применению: {tot} (отброшено dup_ref: {dropped})")

    if apply_mode:
        journal = apply_plan(plan)
        print("\n=== применено ===")
        for line in journal:
            print("  " + line)
    else:
        dry_run(plan)


if __name__ == "__main__":
    main()