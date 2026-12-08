# CoinDetailCompare — Status Report

**Date:** 2026-12-08  
**Round:** Wikimedia Commons obverse/reverse image links + RU circulating roots (round 5)

## Completed This Round

### ✅ Round 5: obverse/reverse image links from Wikimedia Commons (`tools/refcrawl/commons_images.py`)
- **C# plumbing**: `ReferenceEntry.ObverseUrl`/`ReverseUrl` parsed from `obverse_url`/`reverse_url` keys in reference JSONs (single parse path in `ReferenceCatalogService`). Display functionality NOT implemented yet — links are stored only, per task requirement.
- **Matcher design** (group-aware, strict gating):
  - Circulating entries crawl only circulation categories; commemoratives skipped unless series name present in filename.
  - Strict year gating: a file attaches ONLY if its year is within the entry's declared year set — no fallback to undated/wrong-year files.
  - Dedup via `used` set — RU duplicate nominals (1/5/10 рубль: 1992 historical + 1997+ modern) stay separated correctly.
  - Side detection from explicit filename markers only (аверс/обверс/avers/obverse/front vs реверс/reverse/rev/back/tails); files with BOTH markers ("Obv and Rev" combined images) rejected.
  - Commemorative filter: marker words + `RR\d{4}` catalog-number prefix guard (RR-files have no marker words).
  - Non-coin filter: monument/replica/giant-toonie/scale-model names rejected (Canada $2 "Giant Toonie" monument was leaking in).
  - `File:`/`Category:` prefix stripped before marker matching (was breaking RR-guard and side detection).
  - Denomination from category titles, fallback to filename for RU by-side cats (`1 Russian Ruble Obverse 2016.png`).
  - `"hryvni"` plural added to UNIT_KEYS (UA category-based detection); `years_set` cap raised 80→200 (Canada ranges up to ~130 years).
- **Roots**: UA `Category:Circulation coins of Ukraine`; Canada `Category:Coins of Canada by denomination`; RU — modern Federation cats only (`Coins of the Russian Federation, 1992-1993` / `, 1997` + Obverses/Reverses of coins of the RF), avoiding imperial by-year cats and RR commemoratives.
- **Results** (all URLs verified via API imageinfo): UA 3 entries (1/2/5 гривны, averse/reverse pairs 2018); Canada 6 entries (½ цент skipped — no files; 2 доллара now correctly empty after monument filter); RU 6 entries (5/10 копеек, 1/2/5/10 рублей). 10 гривен UA skipped — entry years are 2020-only, no 2020 file with side markers exists.
- **Tests**: `selftest_matchers.py` → 50 offline checks all pass (`selftest_matchers.txt`). Cache `_commons_cache.json` reusable across runs (gitignored).

### ✅ Workflow verified (round 5)
- Release build clean: solution + xaml-smoke, 0 errors.
- xaml-smoke vs live backend: `ReferenceWindow OK countries=31 entries=2876 errors=0`; end-of-run card-closing crash pre-existing, exit 0.

## Completed This Round (round 4)

### ✅ Merged and enriched reference JSONs (`tools/refcrawl/extract_round2.py`)

| File | circulating | commemorative | Source additions |
|---|---|---|---|
| usa.json | 123 | 132 | us_coins.db + std_comm_ememorative_us.db (real mint names P/D, mintage 252/268 rows) |
| russia.json | 14 | 715 | russia_commemorative.db merged in; `russia_commemorative.json` deleted |
| ukraine.json | 4 | 801 | Ukraine_2022.db + Ukraine.db (КМ.x.y); `ukraine_commemorative.json` deleted |
| sssr.json | 40 | 137 | std_comm_ememorative_su.db (+61 catalog entries over wiki) |
| bulgaria.json | 14 | 0 | NEW file from bulgaria_coins.db (lev/stotinki 1881–1943, KNB) |
| poland.json | 16 | 0 | polish_coins.db (previous round, committed) |
| 24 eurozone files | 8 each | enriched | base_regular_eu.db metals; std_comm_ememorative_eu.db: 137 wiki entries enriched (mintage/metal/mints), 256 new 2 EUR subjects added |

**Totals:** 31 countries, 2876 entries. Smoke: `ReferenceWindow OK countries=31 entries=2876 errors=0`.

### ✅ Round 4: Canada catalog added (`tools/refcrawl/extract_canada.py`)
- New source found via web-search: **Royal Canadian Mint open dataset** (github.com/Robby955/canadian-coin-database, `coins.json`, 5791 entries, 1858–2026; JSON+CSV, text-only).
- Downloaded to `tools/opennumismat_catalogs/canadian_coins.json` (3.3 MB).
- New file `canada.json`: circulating=9 (grouped by denomination, 1858–2026), commemorative=99 (thematic series like Maple Leaf Forever / Lunar Year Series / Silver Maple Leaf grouped by series; set-type & null-series rows grouped by denomination).
- Nominals localized with Russian declension («1 доллар», «2 доллара», «25 долларов», «½ цента», «1 соверен»); metals translated (copper→медь, nickel→никель, platinum→платина, palladium→палладий).
- Mintage ranges in notes («Тиражи 10—388 888 шт.»). Dataset has no mints/catalog numbers → left empty.
- Fixed a latent bug: trailing-zero strip collapsed `$100`/`$50`/`$20` into `$1`/`$5`/`$2`; now distinct (commemorative 89→99).
- Skipped unrecognized denominations (rand/roubles — dataset errors), noted in `unstructured_notes`.

### ✅ Round 4: web-search for more text-only catalogs (results)
- **euro-coins** (github.com/mateuszsikora/euro-coins): structured TS catalog of all 24 eurozone countries incl. Croatia — but it is an ECB **image-URL index only** (year+denomination), no metal/mintage/catalog data → no value-add over existing wiki+DB enrichment.
- **Coin-Catalog/content** (github.com/Coin-Catalog): US penny/nickel markdown entries + images only, tiny scope → skipped (US already covered by us_coins.db).
- Numista API: paid (€100/mo) — still blocked. numismatics.org (OCS/SITNAM): ancient coins only — low priority.
- OpenNumismat GitHub releases remain the best open text source; unexploited leftovers: `Euro.coint.1999.-.2014.db` (probed — circulating-only, no mintage/catalog numbers, wiki years already richer), full_commemorative_ru.db variants (redundant).

### ✅ Round 3: new catalog std_comm_ememorative_us.db (web-search result)
- Downloaded from OpenNumismat GitHub releases (`std-commemorative-us_2014-11-10`, 80.8 MB).
- Strictly better than base_commemorative_us.db for US commemoratives: real mint names (Denver/Philadelphia Mint), mintmarks P/D, mintage filled for 252/268 rows (base had 126/134), subjectshort gives clean per-subject grouping.
- USA commemorative rebuilt from it: 134 → 132 entries (subject-based grouping), mints consolidated to «Филадельфия (P)»/«Денвер (D)», mintage ranges in notes («Тиражи 373 400 000—401 424 000 шт.»).
- std_regular_eu.db also downloaded and probed: no years/mintage/catalog numbers (only physical params) — not used, no value-add.

### ✅ Data-quality fixes applied this round
- **Merge semantics**: same-issuer files REPLACE each other in `ReferenceCatalogService` (line 31) → commemorative DBs merged into country files, source files deleted.
- **Russian declension** of nominals (`nominal_ru`): "5 центов", "10 рублей", "2 гривны", "5 левов", "10 стотинок" — was "5 цент", "10 рубль".
- **US commemorative nominals** filled from DB value/unit (25 центов / 1 доллар / 5 центов / 1 цент).
- **Ukrainian execution suffixes** translated: (м)→мельхиор, (н)→нейзильбер, (c)→серебро, (з)→золото, (бн)/(зс)→биметаллы; packaging tails («у ролику 40 монет», «27 банкнот») stripped.
- **Eurozone cent→euro matching** fixed for metal fill (value=1 unit='Cent' → €0,01).
- **Belgium mints** translated in place ("Royal Mint of Belgium" → Королевский монетный двор Бельгии).
- **SSSR rebuild is deterministic**: DB entries rebuilt each run (stale partial-run rows replaced), wiki entries preserved.
- Mintage text: single value when min==max ("Тираж 2 500 000 шт.").

### ✅ Workflow verified
- Release build clean (SDK at `C:\Users\admin\dotnet`, SDK 8.0.421 — NOT on PATH; use full path).
- xaml-smoke against live backend: errors=0; end-of-run card-closing crash is pre-existing/unrelated.

## Known gaps / next candidates
- **Croatia**: no metal data (absent from all EU DBs); commemorative=0. euro-coins repo confirms 2023/2024/2025 commemorative years but gives only image URLs — subject names would need ECB page scraping.
- **Poland metals** untranslated Polish ("Brąz (CuSn)") — cleanup candidate.
- Wiki-only non-euro articles not yet processed: Israel, Hungary ×2, Greece pre-euro, Ireland pre-euro, Spain 1868–2001, Bulgaria lev (wiki), UK pound.
- Text-only catalog search (round 4): see «Round 4» section above — Canada added; euro-coins/Coin-Catalog are image indexes without tabular data; Numista API paid; numismatics.org ancient-only. OpenNumismat leftovers exhausted or redundant.

## Technical Notes
- Reference JSON schema per `ReferenceCatalogService.Parse`: top-level `issuer`, `issuer_ru`, `issuer_en`, `sources[]`, `catalog_number_structure`, `unstructured_notes`, `circulating[]`, `commemorative[]`; entry keys `nominal`, `series`, `years`, `mints[]`, `metal`, `catalog_numbers`, `notes`, `numista_url`.
- Runtime scan picks up user-droppable files in `references\` next to exe.
- Extraction scripts live in `tools/refcrawl/`; DBs in `tools/opennumismat_catalogs/`.

---

**Current HEAD:** 1870571 (round 5: Commons obverse/reverse image links)  
**Backend status:** running (health OK: cuda, vit-h-plus-16)  