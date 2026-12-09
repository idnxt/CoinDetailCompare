# -*- coding: utf-8 -*-
"""Аудит перетеканий стран в распарсенных томах SCOWC.

Два класса бага парсера _parse_scowc.py:
  A) секция на ОДНОЙ странице: её running-заголовок встречается 1 раз ->
     имя не попадает в множество `real` (нужно >=2) -> записи страницы
     наследуют ПРЕДЫДУЩУЮ страну;
  B) хвост предыдущей секции на странице, где running-заголовок уже относится
     к НОВОМУ разделу (BRUNEI-хвост под «BULGARIA 277») -> записи хвоста
     получают страну заголовка страницы.

Аудит A: воспроизводим логику парсера по raw-тексту, находим имена-кандидаты
         с count<2 и показываем записи их страниц с текущим country.
Аудит B: для каждой записи считаем валютный юнит (последний алфавитный токен
         номинала); юнит редок в стране-владельце (<3 записей), но доминирует
         в ДРУГОЙ стране (>=20) -> подозрение на перетекание.
"""
import io, json, os, re, sys
from collections import Counter
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = r"E:\CoinDetailCompare\tools\catpdfs"

PAGE_RE = re.compile(r"^===== PAGE (\d+) =====$")
HDR_A = re.compile(r"^(\d{1,4})\s+([A-Z][A-Z ''\-]{3,}?)\s*$")
HDR_B = re.compile(r"^([A-Z][A-Z ''\-]{3,}?)\s+(\d{1,4})\s*$")
HDR_C = re.compile(r"^([A-Z][A-Z ''\-]{3,}?)\s+(\d{1,4})\s+([A-Z][A-Z ''\-]{3,}?)\s*$")


def page_candidates(path):
    """(pno, name) — первый заголовок-кандидат в верхних 6 строках страницы."""
    pages = []
    cur, lines = None, []
    for line in open(path, encoding="utf-8"):
        m = PAGE_RE.match(line.rstrip("\n"))
        if m:
            if cur is not None:
                pages.append((cur, lines))
            cur, lines = int(m.group(1)), []
        else:
            lines.append(line)
    if cur is not None:
        pages.append((cur, lines))
    cands = []
    for pno, ls in pages:
        for ln in ls[:6]:
            s = ln.strip()
            mc = HDR_C.match(s)
            if mc:
                name = mc.group(3)
            else:
                ma, mb = HDR_A.match(s), HDR_B.match(s)
                if not ma and not mb:
                    continue
                name = ma.group(2) if ma else mb.group(1)
            cands.append((pno, re.sub(r"\s+", " ", name).strip()))
            break
    return cands


def audit_volume(txt, js):
    print(f"\n{'='*70}\n=== {js} ===")
    if not os.path.exists(os.path.join(HERE, txt)):
        print("  нет raw-текста — пропуск")
        return
    cands = page_candidates(os.path.join(HERE, txt))
    cnt = Counter(n for _, n in cands)
    rejected = {n for n, c in cnt.items() if c < 2}
    d = json.load(open(os.path.join(HERE, js), encoding="utf-8"))
    ents = d["entries"] if isinstance(d, dict) else d

    # --- Аудит A: одиночные секции ---
    print(f"  кандидатов={len(cands)} стран(rejected count<2)={len(rejected)}")
    rej_pages = {}
    for pno, n in cands:
        if n in rejected:
            rej_pages.setdefault(n, []).append(pno)
    for n, pgs in sorted(rej_pages.items()):
        onpg = [e for e in ents if (e.get("page") in pgs)]
        cur = Counter(e.get("country") for e in onpg)
        print(f"  [A] '{n}' стр.{pgs}: записей на этих стр.={len(onpg)}, "
              f"текущие страны={dict(cur.most_common(3))}")

    # --- Аудит B: валюта-несовпадение ---
    def unit(denom):
        m = re.search(r"([A-Za-z]+)\s*$", (denom or "").strip())
        return m.group(1).upper() if m else ""
    by_country_unit = Counter()
    for e in ents:
        u = unit(e.get("denom"))
        if u:
            by_country_unit[(e.get("country"), u)] += 1
    unit_total = Counter()
    for (c, u), n in by_country_unit.items():
        unit_total[u] += n
    suspects = []
    for e in ents:
        u = unit(e.get("denom"))
        if not u:
            continue
        own = by_country_unit.get((e.get("country"), u), 0)
        if own >= 3:
            continue
        # другая страна с тем же юнитом >=20
        others = [(c2, n2) for (c2, u2), n2 in by_country_unit.items()
                  if u2 == u and c2 != e.get("country") and n2 >= 20]
        if others:
            suspects.append((e, own, others))
    print(f"  [B] подозрительных записей (юнит редок в стране, доминирует в другой): {len(suspects)}")
    seen = Counter()
    for e, own, others in suspects:
        key = (e.get("country"), unit(e.get("denom")))
        seen[key] += 1
    for (c, u), n in seen.most_common(30):
        ex = [e for e, o, ot in suspects if e.get("country") == c and unit(e.get("denom")) == u]
        pgs = sorted(set(e.get("page") for e in ex))[:8]
        dom = Counter()
        for e2 in ents:
            if unit(e2.get("denom")) == u and e2.get("country") != c:
                dom[e2.get("country")] += 1
        top = ", ".join(f"{k}={v}" for k, v in dom.most_common(3))
        print(f"      {c:16} юнит={u:10} записей={n:3} стр.{pgs} | доминирует: {top}")


for txt, js in (("scowc_1801_1900.txt", "scowc_1801_1900.json"),
                ("scowc_1901_2000.txt", "scowc_1901_2000.json"),
                ("scowc_2001_p.txt", "scowc_2001_p.json")):
    audit_volume(txt, js)

# --- Целевая проверка: CAMBODIA в scowc_2001_p (подозрение на хвост BURUNDI) ---
print(f"\n{'='*70}\n=== CAMBODIA в scowc_2001_p.json, стр. 239-243 ===")
d = json.load(open(os.path.join(HERE, "scowc_2001_p.json"), encoding="utf-8"))
ents = d["entries"] if isinstance(d, dict) else d
for e in ents:
    if e.get("country") == "CAMBODIA" and 239 <= (e.get("page") or 0) <= 243:
        dates = ",".join(map(str, (e.get("dates") or [])[:3]))
        print(f"  p{e.get('page')} {str(e.get('ref')):10} {str(e.get('denom'))[:26]:26} "
              f"{dates[:24]:24} {str(e.get('subject') or '')[:34]}")