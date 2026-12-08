# CoinDetailCompare — Status Report

**Date:** 2026-12-08  
**Round:** Enrichment of reference catalogs from OpenNumismat DBs (round 2)

## Completed This Round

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

**Totals:** 30 countries, 2768 entries. Smoke: `ReferenceWindow OK countries=30 entries=2768 errors=0`.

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
- **Croatia**: no metal data (absent from all EU DBs); commemorative=0.
- **Poland metals** untranslated Polish ("Brąz (CuSn)") — cleanup candidate.
- Wiki-only non-euro articles not yet processed: Israel, Hungary ×2, Greece pre-euro, Ireland pre-euro, Spain 1868–2001, Bulgaria lev (wiki), UK pound.
- Web-search for text-only catalogs done: Numista API is paid (€100/mo); numismatics.org (OCS/SITNAM) is ancient coins only; OpenNumismat GitHub releases remain the best open source — remaining unexploited: Euro.coint.1999.-.2014.db (190 MB), full_commemorative_ru.db variants.

## Technical Notes
- Reference JSON schema per `ReferenceCatalogService.Parse`: top-level `issuer`, `issuer_ru`, `issuer_en`, `sources[]`, `catalog_number_structure`, `unstructured_notes`, `circulating[]`, `commemorative[]`; entry keys `nominal`, `series`, `years`, `mints[]`, `metal`, `catalog_numbers`, `notes`, `numista_url`.
- Runtime scan picks up user-droppable files in `references\` next to exe.
- Extraction scripts live in `tools/refcrawl/`; DBs in `tools/opennumismat_catalogs/`.

---

**Current HEAD:** pending commit (round 2 enrichment)  
**Backend status:** running (health OK: cuda, vit-h-plus-16)  