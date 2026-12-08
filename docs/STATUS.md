# CoinDetailCompare — Status Report

**Date:** 2026-12-08  
**Round:** Reference JSON generation from ru.wikipedia crawl  

## Completed This Round

### ✅ Eurozone Countries (24 files) - DONE
Generated reference JSONs for all eurozone countries using generic handler in `build_refs.py`:
- Austria, Andorra, Belgium, Vatican, Germany, Greece, Ireland, Spain, Italy, Cyprus
- Latvia, Lithuania, Luxembourg, Malta, Monaco, Netherlands, Portugal  
- San Marino, Slovakia, Slovenia, Finland, France, Croatia, Estonia

**Output:** `src\CoinDetailCompare.App\Resources\references\*.json` (24 files)

Each file contains:
- **circulating[]**: 8 denominations per country with years of minting
- **commemorative[]**: Series/theme data extracted from gallery tables and headers
- **Germany special case**: Mint letters (A/D/F/G/J) correctly mapped to cities via continuation row logic

### ✅ Parser Infrastructure - FIXED
- `wikitable.py`: Fixed cell splitting bug (literal separator vs regex alternation)
- `build_refs.py`: Complete eurozone handler with:
  - Mintage table parsing («Тираж» tables)
  - Year compression into ranges ("2002—2017")
  - German mint letter extraction from multi-row-per-year format
  - Commemorative coin extraction (gallery headers + table rows)

## Remaining Work

### ⏳ Non-Euro Articles (12 countries) - NOT STARTED
These require individual handling due to varied/unusual structures:

1. **Монеты Израиля** (Israel) — Complex multi-era tables with embedded templates
2. **Монеты США** (USA) — Extremely unusual label/value row format per coin type  
3. **Монеты Украины** (Ukraine) — Prose bullets for old coins, misaligned 2018 table
4. **Монеты Венгрии** + **Монеты венгерского форинта** (Hungary ×2 articles)
5. **Греческие монеты** (Greece pre-euro) — Only 1KB, minimal data
6. **Монеты Ирландии** (Ireland pre-euro) — Clean tables but decimal system transition
7. **Монеты Испании 1868—2001 годов** (Spain pre-euro) — Large article, clean tables with continuation rows
8. **Монеты Польской Народной Республики** + **Польские монеты 1990—1994 годов** (Poland ×2)
9. **Монеты болгарского лева** (Bulgaria) — 9 tables, era-based structure
10. **Монеты фунта стерлингов** (UK pound) — Small article (5KB)

### Strategy for Remaining Countries
Based on inspection:
- **Clean table structures**: Spain, Bulgaria, Poland PRL → Can build handlers similar to eurozone
- **Prose/messy data**: Ukraine old coins, USA labels → Manual transcription needed
- **Small/minimal data**: Greece (1KB), UK pound (5KB) → May not warrant full extraction

## Next Steps

1. **Build Release** and verify current 24 eurozone files parse correctly via `ReferenceCatalogService`
2. **Restart backend** (`env\venv\Scripts\python.exe run.py`) and check `/health`
3. **Run xaml-smoke test** against live backend with new reference files
4. **Commit + push** current progress (eurozone complete)
5. **Decide priority** for remaining 12 countries based on user needs/value

## Technical Notes

- All reference JSONs follow schema confirmed from `russia.json` and `ReferenceCatalogService.Parse`
- Top-level keys: `issuer`, `issuer_ru`, `issuer_en`, `sources[]`, `catalog_number_structure`, `unstructured_notes`, `circulating[]`, `commemorative[]`
- Entry keys: `nominal`, `series`, `years` (string or array), `mints[]`, `metal`, `catalog_numbers`, `notes`, `numista_url`
- Runtime scan picks up user-droppable files in `references\` next to exe

---

**Current HEAD:** Commit pending (eurozone round complete)  
**Backend status:** Not running (needs restart before smoke test)  