# CoinDetailCompare — Status Report

**Date:** 2026-12-11  
**Round:** Batch 5 partial (session-end bundled commit): PITCAIRN ISLANDS (NEW-COUNTRY, 39 entries) + POLAND (additive merge, +590 refs) + PORTUGAL (additive merge collision-skip, +209 refs). QATAR/ROMANIA НЕ начаты. Recount GREEN: 187 стран / 29587 entries / 23174 filled (78.32%), isolated 186/29537/23174; регрессии r128a-r136 неизменны.
**Статус сессии:** Batch 5 завершён на 3 из 5 стран — PITCAIRN/POLAND/PORTUGAL применены в 3 DIR с readback-верификацией; ручная транскрипция по MANUAL_RULES.md (скрипты только выборка/валидация, блоки по 10 монет, запись сразу в JSON-части); merge-верификация GREEN (legacy-префикс deep-equal vs git HEAD, re-dump байт-воспроизводим, dup-multiset portugal сохранён). Session-end commit+push выполняется сейчас (batch-директива: завершение сессии = разрешённый триггер; 3 страны с 92a7279). QATAR (L163936–L164405) и ROMANIA (L164406–L165690) — новые build'ы, не начаты. Внешние france/germany/french_colonies/great_britain не наши — не включены. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.



## Completed This Round (round 153, batch 5 partial: PITCAIRN + POLAND + PORTUGAL)

### ✅ Round 153 (batch 5 partial): PITCAIRN ISLANDS NEW-COUNTRY + POLAND/PORTUGAL ADDITIVE MERGES — применены, recount GREEN

**Итог (2026-12-11):** Batch 5 (PITCAIRN/POLAND/PORTUGAL/QATAR/ROMANIA) завершён на 3 из 5 стран. Ручная обработка по MANUAL_RULES.md (скрипты — только выборка текста по стране и финальная валидация JSON); блоки по 10 монет, запись сразу в JSON-части без остановок; QATAR/ROMANIA отложены на следующую сессию. Session-end commit+push (3 страны с 92a7279).

**PITCAIRN ISLANDS (NEW-COUNTRY):** секция L157378–L157652; 39 марок (circ=8 / comm=31), все filled, refs уникальны; sha256=0aaf9f52cdcba793042cbf8984114e1364042e92004d77e667a0e93c743aa0dc, 3 DIR байт-идентичны; валидация GREEN.

**POLAND (additive merge):** секция L157653–L162051; ручная транскрипция 590 марок в 19 частях (валидация GREEN, 590 headers); legacy circ=16 frozen (filled=6, 10 empty-catalog gaps сохранены) + comm=0; коллизий нет → добавлено circ+82 / comm+508; итог circ=98 / comm=508 / filled=596; sha256=a1e13dde20392a2cc6fc6309c4ae15a7320f35dd488ac0258c1313573c2df247, 278538 B, notes=226≤300; merge-верификация GREEN (префикс deep-equal vs git HEAD, re-dump байт-воспроизводим).

**PORTUGAL (additive merge, collision-skip):** секция L162052–L163935; ручная транскрипция 236 марок в 24 частях p01–p24 (валидация GREEN; gapcheck 236/236 refs, без дублей/пропусков); legacy circ=8 + comm=32 frozen (filled=33, 7 empty-catalog comm gaps, 5 dup ref pairs, 1 multi-ref «KM# 747; KM# 771; KM# 772» — всё сохранено); все 27 legacy ref-parts коллидируют с SCOWC → пропущены при merge (коллизии задокументированы в notes); добавлено circ+9 / comm+200; итог circ=17 / comm=232 / filled=242; sha256=1e59a3547685afe324571a6ff68210bb7ad19f415b33d8eb54d8b579d2ca814f, 130282 B, notes=249≤300; merge-верификация GREEN (префикс deep-equal, key order сохранён, sources 3→4, re-dump байт-воспроизводим, dup-multiset == legacy).

**Recount gate GREEN (_r140_recount.py wired):** check_pitcairn/check_poland_merge/check_portugal_merge + EXPECT_SHA добавлены; live **187 стран / 29587 entries / 23174 filled (78.32%)**, en_nominal=23488 / en_series=13721 / en_metal=22634; isolated (без great_britain) 186/29537/23174 — MATCH; EXP_ALL/EXP_EN/EXP_EX обновлены под batch-5 (intentional drift +1/+838/+838 = pitcairn 39 + poland 590 + portugal 209); регрессии r128a-r136 shas неизменны.

**MANUAL_RULES.md дополнен (PORTUGAL-ревью, 7 компактных правок):** явный «Series: X Subject: Y» → series=текст Subject; регистр названия серии — по доминирующему написанию источника; mint word L между годом и тиражом (mints stays []); same-year multi-row → один год + notes=''; ND(2007)/ND-2007 → years=AD-год; точная коллизия ref с legacy → пропуск при merge + фиксация числа в notes; lesson: усечённое чтение может скрыть монеты — сверять ref-набор частей с header-map (set-based). Файл gitignored — не коммитится.

**Внешние файлы:** france.json (M) / germany.json (M) / french_colonies.json (??) / great_britain.json (??) — НЕ наши, не тронуты, в commit НЕ включены (явные пути, никогда git add -A).

**Next-move (следующая сессия):** (1) QATAR NEW-COUNTRY build: L163936–L164405 (заголовок «ROMANIA 1141»@164262 — преждевременный); AH-AD двойное датирование → только AD-годы (конвенция Кувейта); schema philippines/pitcairn. (2) ROMANIA NEW-COUNTRY build: L164406–L165690 («RUSSIA 1149»@165563 преждевременный; интро RUSSIA @165691); proof-heavy секция с PF65-строками — PF-line mintage rules. (3) Wire qatar/romania checks в _r140_recount.py после записи (post-write shas). (4) Batch-commit через 10 стран или по запросу/session-end; следующая секция после ROMANIA: RUSSIA (@165691), RWANDA, SAN MARINO, SAUDI ARABIA… (5) Deferred (document-only): Bosnia dual-file flag; Armenian bullion spillover + Belgium SCOWC section; Nagorno-Karabakh uncovered; Latvia/Armenia/Ukraine/USA/Germany gaps; MONACO/MEXICO as-is. Smoke-gate НЕ запускать — recount единственный integrity-гейт.

## Completed This Round (rounds 151-152 batches: 5+5 NEW-COUNTRY)

### ✅ Batch r151 (NIGER/NIGERIA/NORWAY/OMAN/PAKISTAN) + Batch r152 (PANAMA/PAPUA NEW GUINEA/PARAGUAY/PERU/PHILIPPINES) — ВСЕ ПРИМЕНЕНЫ, recount GREEN

**Итог (2026-12-11):** 10 стран NEW-COUNTRY через единый generic pipeline (_pipeline_lib.py + декларативные per-country specs; без отдельных скриптов на страну); все файлы применены в 3 DIR с readback-верификацией; gate --apply ×10 строго последовательно; recount-гейт GREEN. Bundled commit+push при session-end (batch-директива: 10 стран с 732bc49).

**Batch r151 — 86 entries, все filled/unique:** niger 7 (comm=7), nigeria 4 (circ=4), norway 31 (circ=5/comm=26), oman 27 (circ=6/comm=21), pakistan 17 (circ=9/comm=8). Denom-грамматика manual (все деномы UNKNOWN в precedent-corpus): NIGERIA кобо indeclinable / «2 найры»; OMAN байза indeclinable, en faithful sg/pl ('5 байса'/'5 baisa'), OMANI RIAL → («оманский риал», 'omani rial'); NORWAY 10 крон/10 kroner, 1500 KRONER → («1500 крон», '1500 kroner'); PAKISTAN RUPEE → нижний регистр «рупия». Аномалии источника сохранены фатально: norway «Sufferage» typo + KM#462 hole-centered krone; pakistan KM#71 Subject-only commemorative.

**Batch r152 — 192 entries, все filled/unique:** panama 30 (circ=10/comm=20), papua_new_guinea 25 (circ=8/comm=17), paraguay 29 (circ=7/comm=22), peru 77 (circ=16/comm=61), philippines 31 (circ=16/comm=15). Slice: PANAMA 269 (end-cut «PROOF SETS»), PNG 184, PARAGUAY 256, PERU 718, PHILIPPINES 313 (end-cut «MINT SETS»). Running headers НЕ надёжны (PAPUA header внутри Panama tail @155877; PERU header внутри Paraguay @156172; PITCAIRN header внутри Philippines @157219) — intro-anchors rule, все инертны.

**r152 lib additive:** bare_mint regex variant для PERU (bare «LIMA»/«Lima» mint markers между годом и тиражом; NON-capturing marker group → группы stay 3 → dl_token_idx=2 unchanged; все предыдущие variants byte-identical). PERU high-dl chunks GENUINE — base-metal circulating coins чеканятся каждый год (KM#305.4 = 2001–2017, 17 rows); без spec-фиксов. PHILIPPINES на standard variant (единственная «BSP» row @157247 несёт «—» → notes='' в обоих variants).

**r152 hyphen line-break repairs:** clean() склеивает дефисные переносы только в obv/rev → subject/series требуют явных replaces. PERU ×7 («Series: Ibero-\nAmerica» ×6 + «Subject: Lima-\nHuancayo»), PARAGUAY ×1 (KM#215 «Ibero-\nAmerican»). PARAGUAY KM#218 «Inbero-American» — typo ИСТОЧНИКА → извлечён дословно (Braille/Chavez precedent, без комментария). PANAMA/PNG/PHILIPPINES чисты: все переносы инертны (легитимные разделители « - », диапазоны «1936-2016», uncaptured legend text; Panama Note «Aware-\ness» не попадает в поля).

**r152 denom-грамматика (manual ×5 specs, keys = exact source uppercase):** PANAMA — BALBOA (-a) склоняется по nicaragua кордоба→кордоб pattern: («балбоа», 'balboa') / 20 BALBOAS → («20 балбо», '20 balboas'); CENTESIMO(S) indeclinable «сентесимо» (С-транслитерация per Spanish rule). PNG — KINA/TOEA indeclinable («кина»/'kina', «тоэа»/'toea'; источник печатает singular даже с числами → en faithful singular, oman '5 baisa' precedent). PARAGUAY — GUARANI (-i) indeclinable «гуарани»; «MIL (1000) GUARANIES» нормализовано → («1000 гуарани», '1000 guaranies'). PERU — CENTIMO(S) indeclinable «сентимо»; SOL женский род (соль / 2 соли / 5 солей); NUEVO SOL compound согласован по роду («новая соль»/'nuevo sol', «2 новые соли», «5 новых солей»). PHILIPPINES — источник печатает PISO/SENTIMO (не PESO/CENTAVO) → faithful transliteration «писо»/«сентимо», indeclinable.

**Артефакты r152 (repairs À→fl / ¿→fi):** PANAMA c0=1+bf=1, PNG c0=2+bf=3, PARAGUAY c0=4, PERU c0=6+bf=5, PHILIPPINES —. PERU intro «Pacifi c coast» без marker-символа (ligature dropped) — инертен (pre-first-KM#). r2019 апострофы легитимны, не guarded.

**Recount gate GREEN:** live **186 стран / 28749 entries / 22336 filled (77.69%)**, en_nominal=22650 / en_series=13077 / en_metal=21796; isolated (без great_britain) 185/28699/22336 — MATCH; регрессии r128a-r136 (laos..jordan ×3 DIR) shas неизменны.

**Внешние файлы:** france.json (M) / germany.json (M) / french_colonies.json (??) / great_britain.json (??) — НЕ наши, не тронуты, в commit НЕ включены (явные пути, никогда git add -A).

## Completed This Round (round 137 batch: LATVIA + LEBANON + LESOTHO)

### ✅ Round 137 batch: LATVIA ADDITIVE-MERGE + LEBANON/LESOTHO NEW-COUNTRY — ВСЕ ПРИМЕНЕНЫ, recount GREEN

**Итог batch (2026-12-11):** три страны обработаны новым pipeline (_pipeline_lib.py + per-country spec); все файлы применены в 3 DIR с readback-верификацией; recount-гейт GREEN.

**LATVIA (additive merge, r122 Italy pattern):** legacy latvia.json заморожен deep-equal (21 запись: circ=8 + comm=13; pre-state sha=5d61ca34..., 8222 B, indent=1/CRLF/no-trailing-newline); добавлено 131 не-коллидирующих SCOWC refs (comm+101 / circ+30); 17 legacy-номерных refs {150-157,158,171-173,175,176,190,191,195} коллидируют с SCOWC -> legacy-frozen, коллизии задокументированы; 4 empty-catalog legacy записи остаются unfilled. Итог: circ=38 / comm=114 / total=152 / filled=148 / empty=4; merged sha256=e2be3eed018b360b77d4a84834e1d1b942e7379d1dafa68401b45f0a0328ad4d, 69080 B. **Indent-решение: indent=1 PRESERVED** (legacy cohort byte-exact; frozen entries не alterированы; прецедент lithuania.json — второй indent=1 outlier). merged unstructured_notes = legacy 132 + ' ' + 157 = **290 <= 300** (правило r137).

**LEBANON (NEW-COUNTRY):** секция L125910-L125995, slice=86, noise=0/kept=86; 10 марок KM# (circ=9 + comm=1: KM#41 Silver «Amin Maalouf to French Academy»); годы 2002-2012; единственный числовой тираж KM#36a «Тираж 100 000 шт.»; ремонт À->flag ×3 (KM#38/38a/38b). Первичный apply sha=1fd778e9.../11440 B (notes 4386) -> по новому правилу <=300 заметка сокращена до 147 симв., файл удалён из 3 DIR и переприменен: **sha256=bcd7c7f0364423367e83c65bda18ba5176b565d79ea9c103220d1f09b1ba751b, 5375 B**.

**LESOTHO (NEW-COUNTRY):** секция L125996-L126059, slice=64, noise=3/kept=61; 5 марок KM# (circ=4 + comm=1: KM#73 Silver «Central Bank, 25th Anniversary», все 4 полей пустые — источник); годы 2005-2010; числовых тиражей нет (все date-line «—»). Первичный apply sha=d7d15cff.../6906 B (notes 3038) -> сокращён до 137 симв., переприменен: **sha256=291737d56ab423ac79fe2a7f0e249bc9cce3cf6730b25cf0a6e1a4b1b3ddf2e5, 2778 B**.

**ПРАВИЛО-ШАБЛОН r137 (<=300 unstructured_notes):** в _pipeline_lib.py добавлена константа UNSTRUCTURED_NOTES_MAX=300 + guard в build_document: freshly-written notes (spec['unstructured_notes']) обязаны быть <= 300 символов по-умолчанию; per-spec override 'unstructured_notes_max' — только для grandfathered файлов; replay из committed (notes_from_committed) EXEMPT (frozen data не alterируется). Детальная секционная документация живёт в STATUS.md. Применено: latvia spec 5556->157, lebanon 4386->147, lesotho 3038->137. Правило действует для всех будущих и текущих правок/доработок/проверок стран.

**Recount gate GREEN (_r137_recount.py):** latvia.json 3 DIR sha=e2be3eed... + legacy prefix == git HEAD (CRLF-нормализация blob: core.autocrlf=true, blob LF 8001 B -> working tree CRLF 8222 B = sha 5d61ca34...); lebanon/lesotho новые sha + notes <=300; регрессии r128a-r136 (laos/kyrgyzstan/kuwait/korea_south/korea_north/kiribati/kenya/kazakhstan/jersey/jordan × 3 DIR) неизменны. Live census: **158 стран / 27344 entries / 20931 filled (76.55%)**, en_nominal=21245 / en_series=12160 / en_metal=20391; isolated (без great_britain) 157/27294/20931 — все MATCH (+131 entries/+131 filled vs baseline 158/27213/20800).

**Тайминги (wall, incl. interpreter start ~0.05-0.1s):** census latvia 0.06s / lebanon 0.07s / lesotho 0.07s; verify latvia 0.07s, lebanon/lesotho по 0.06s; build --apply lebanon/lesotho по 0.13s; notes-replace 0.07s; rmold 0.05s; latvia apply 0.09s. Авторизация: старые ручные build-скрипты 431 (kuwait) / 523 (kyrgyzstan) / 606 (laos) строк handwritten vs новый spec ~100-150 строк + общая библиотека.

**Внешние файлы:** france.json (M) / germany.json (M) / french_colonies.json (??) / great_britain.json (??) — НЕ наши, не тронуты, в batch-commit никогда не включаются.

**Тип раунда — CHANGED от NEW-COUNTRY к ADDITIVE MERGE (ключевое открытие этой сессии):** изначальная предпосылка «latvia.json отсутствует → прямая паттерн r134 kuwait / r135 kyrgyzstan / r136 laos» ОПРОВЕРГНУТА. glob **/latvia.json нашёл файл в src DIR (не в bin DIR); git status по нему молчит → tracked+clean. `git ls-files src/CoinDetailCompare.App/Resources/references/latvia.json` возвращает путь; `git log` показывает коммиты d06eb98 (Round 14, recovered LV 5c KM#152), a8009d3 (Round 12), c1140d6 (Round 6, multilingual reference catalogs). Файл — legacy-контент, НЕ пустая заготовка → round 137 становится ADDITIVE MERGE по прецеденту r122 Italy (legacy-frozen + non-duplicate SCOWC additions), а не NEW-COUNTRY. Pre-census уже включает latvia legacy в свои 156 стран → после merge country-count останется 156.

**Legacy latvia.json — авторитетная инвентаризация (8222 bytes, 222 строки):** issuer=latvia / issuer_ru=«Латвия» / issuer_en='Latvia'; sources = 3 (ru.wikipedia «Монеты евро Латвии», OpenNumismat base_regular_eu.db, OpenNumismat std_comm_ememorative_eu.db); catalog_number_structure=''. **circulating = 8** записей: KM#150 €0,01 / KM#151 €0,02 / KM#152 €0,05 / KM#153 €0,10 / KM#154 €0,20 / KM#155 €0,50 (скандинавское золото) / KM#156 €1,00 (биметалл никелевая латунь+трёхслойный) / KM#157 €2,00 (биметалл мельхиор+трёхслойный). **commemorative = 13** записей (номинал «2 EUR» у всех): KM#195 (100th Baltic States 2018), KM#172 (EU flag 2015), KM#171 (Black Stork 2015), KM#190 (Kurzeme 2017), KM#191 (Latgale 2017), KM#173 (Latvian EU Presidency 2015), KM#175 (agricultural 2016), KM#158 (Riga European Capital of Culture 2014), KM#176 (Vidzeme 2016) + **4 empty-catalog** comm (catalog_numbers=''): 2021 recognition de iure, 2020 Latgalian ceramics, 2019 The rising sun, 2018 Zemgale. Итого 21 запись; 17 номерных refs + 4 пустых. unstructured_notes описывает wikipedia-таблицу тиражей.

**Коллизии legacy ↔ SCOWC (17 refs):** все 17 legacy-номерных refs {150,151,152,153,154,155,156,157,158,171,172,173,175,176,190,191,195} присутствуют в SCOWC 148 марках (Copper Plated Steel×3=150/151/152; Brass×3=153/154/155; KM#156 bimetal-override; KM#157 Nb-Brass-center; Bi-Metallic×9=158/171/172/173/175/176/190/191/195). Решение по коллизиям — на build-этап следующей сессии; безопасный default по директиве («не изменять committed data без rock-solid проверки») = **legacy-frozen, добавить только 131 не-коллидирующих SCOWC refs, 17 коллизий задокументировать**; selective enrichment legacy-записей SCOWC-полями (years/mints/weight/diameter/obv/rev) — отдельно, только при верифицируемом additive-фиксе. Legacy metal-описания (напр. KM#156 «биметалл: внешнее кольцо — никелевая латунь, внутренний диск — трёхслойный») расходятся с SCOWC-override («биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце») → enrichment потребует отдельного решения, не silent-overwrite.

**Границы секции SCOWC (locked):** START = интро «The Republic of Latvia, the central Baltic state…» L124811; MONETARY SYSTEM «100 Santimu = 1 Lats» L124816–L124817; STANDARD COINAGE L124820; первая марка KM# 15 SANTIMS L124822. END = сдвинутый колонтитул LESOTHO «LESOTHO 853» L125867 (noise, НЕ граница контента) → контент завершается L125909; slice lines[124810:125909] = 1099 строк. Noise=27 (indd ×9 + PAGE ×9 + LATVIA-колонтитулы ×8 + LESOTHO shifted header ×1) → kept=1072. EURO COINAGE header L125614–L125622 инертен; KM#96 EURO-COINAGE inert tail.

**Марки (148, все unique):** порядок каталога НЕмонотонный. Machine-verified SRC ORDER pin (recon line 32): len==148, first='15', last='194', md5(','.join(refs))==`28570c9def7feb5a7ff673138c69d199`. Build парсит эту строку (eval list literal) + asserts len/first/last/md5. Первые refs: 15, 21, 16, 17, 22.1, 13, 70, 12…; хвост: …186, 187, 188, 189, 196, 194.

**Токены (recon line 73):** Subject:101, Series:1, Obv:141, Rev:138, Edge:49, Note:3, Shape:8, Lettering:59, Legend:15 (Ruler/Issuer = 0). Lettering×59 = 47 Edge-Lettering + 12 bare refs (KM#55/64/79/85/89/92/93a/98/107/111/130/132). Shape×8 (KM#84 «7-sided», KM#194 «Square», KM#182 «Decagon»); Note×3 (KM#22.1 «1.5mm thick.», KM#131/KM#59); Legend×15 (KM#16 Obv. «LATVIJAS REPUBLIKA», KM#178 Rev. «ZEME», KM#182 Rev. NACIONĀLAIS UZŅĒMĒJS + Edge «Plain, 12mm facet lengths»). Полей edge/note-source/shape в схеме нет → задокументировать в unstructured_notes (прецедент r136 laos / iraq / ukraine / kuwait).

**Деномы (23 types, recon line 74):** LATS×92 (bare), SANTIMS×1 (bare), 5 EURO×24, 2 EURO×10, 10/20/50 SANTIMU×1 each, 2/5 LATI, 20 LATI+20 LATU, 2.5 EURO×2, 20 EURO, EURO CENT / EURO bare, 2/5/10/20/50 EURO CENT. **DENOM_EXPECT FINALIZED (23 pairs):** bare — «LATS»→«лат»/'lats', «SANTIMS»→«сантим»/'santims', «EURO CENT»→«евроцент»/'euro cent', «EURO»→«евро»/'euro'; numbered — «2 SANTIMI»→«2 сантима», «5 SANTIMI»→«5 сантимов», «N SANTIMU»→«N сантимов» (10/20/50/100), «2 LATI»→«2 лата», «5/20 LATI»+«20 LATU»→«N латов», euro-cent 2→«2 евроцента», 5/10/20/50→«N евроцентов»; «2.5 EURO»→«2,5 евро» (decimal-comma ru), «2/5/20 EURO»→«N евро». en = lowercased source verbatim incl. declension forms («20 latu», «10 santimu»). Bare-denom decision LOCKED: NO standalone denom sub-headers (источник печатает bare «LATS»×92 + «SANTIMS»×1 без числа; прецеденты kuwait «филс», kyrgyzstan «сом»).

**Металлы (17 types, sum=148, recon line 75):** 0.925 Silver×85, Copper-Nickel×27, Bi-Metallic×9, 0.9999 Gold×5, Brass×3, Copper Plated Steel×3, Nickel-Brass×3, Copper Clad Steel×2, 0.999 Gold×2, 0.999 Silver×1, + composite Bi-Metallic forms (Perlucor/Dark Blue Niobium/Granite/Nickel-Brass-cetner-typo/Dark Purple/Niobium-within). **METAL_EXPECT FINALIZED (12 converter-verified pairs, сверены против _r77_drc_conv.py code):** '0.925 Silver'→(«серебро», '0.925 Silver')×85; 'Copper-Nickel'→(«медно-никелевый сплав (мельхиор)', verbatim)×27; 'Bi-Metallic'→(«биметалл», verbatim)×9; '0.9999 Gold'→(«золото», verbatim)×5; 'Brass'→(«латунь», 'Brass')×3; 'Copper Plated Steel'/'Copper Clad Steel'→(«сталь, плакированная медью», verbatim)×3/×2; 'Nickel-Brass'→(«никелевая латунь», 'Nickel-Brass')×3; '0.999 Gold'→(«золото», verbatim)×2; '0.999 Silver'→(«серебро», verbatim)×1; 'Bi-Metallic Nickel-Brass center in Copper-Nickel ring'→converter bm output («биметалл: никелевая латунь в центре, медно-никелевый сплав (мельхиор) в кольце» / en verbatim)×2 [KM#38+KM#157]; 'Bi-Metallic Dark Purple'→(«биметалл», verbatim)×1 [KM#90]. Sum=148 ✓. **METAL_OVERRIDE FINALIZED ×5:** KM#62 ru «биметалл: тёмно-синий ниобий в центре, серебро в кольце» / en verbatim; KM#114 ru «биметалл: ниобий в центре, серебро в кольце» / en verbatim ('center within' ломает bm regex → tm fall-through); KM#126 ru «биметалл: гранит в центре, серебро в кольце»; KM#156 ru «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце» / en verbatim WITH 'cetner' typo; KM#178 ru «биметалл: перлюкор в центре, серебро в кольце» / en verbatim. KM#90 override НЕ нужен (tm branch даёт bare «биметалл»).

**Классификация (precious|Subject|Series → comm, r80/r84):** precious=97 = plain 93 (0.925 Silver×85 + 0.999 Gold×2 + 0.999 Silver×1 + 0.9999 Gold×5) + override-refs-with-silver ×4 (KM#62/114/126/178); KM#156 override NOT silver → не precious. Арифметика переверифицирована (ранее 96-count был арифметической ошибкой; верная сумма 1+85+2+1+5+1+1+1=97). themed=102 DISJOINT: Subject×101 + Series×1 = KM#50 «Ice Hockey»; overlap=0. comm=110 / circ=38 + явный 38-ref circ list (recon line 77): 15,21,16,17,22.1,13,12,54,58,61,67,65,66,74,85,86,92,93,107,101,106,108,117,118,119,127,135,136,142,38,150,151,152,153,154,155,156,157.

**Датирование/тиражи:** dl_counter {4:1, 3:2, 1:103, 2:11, 0:31}; year-len {4:1, 3:2, 1:139, 2:6}, диапазон 2001–2018. mintage tokens (dl==1): dash=16, numeric=87. **Multi-year mintage rendering LOCKED (r133/canada convention):** custom mint_note — dl=0→'' ; dl=1 dash→'' ; dl=1 numeric→«Тираж N шт.» (fmt_mintage, space-grouped); multi all-dash→'' ; multi all-numeric→«Тиражи {min}—{max} шт.»; mixed dash+numeric→''. Значения: KM#15 [30M,20M,25M,75M]→«Тиражи 20 000 000—75 000 000 шт.»; KM#21 [18M,30M,50M]; KM#16 [8M,15M,10M]; KM#22.1 [7M,10M]; KM#13 [4M,5M]; KM#12 [7M,25M]. notes split: non-empty=93 (87 numeric dl=1 + 6 range refs) / empty=55 (dl0 Est ×31 + dl=1 dash ×16 incl. KM#72/KM#157 + DL≥2 '' ×8 [KM#71 + KM#150–156]). **format_years (converter code verified):** sorted+dedup; single→plain; consecutive→em-dash «2003—2004» (KM#71/72), «2007—2008» (KM#12); non-consecutive→comma-join: KM#15 "2003, 2005, 2007, 2008", KM#21/16 "2006, 2007, 2009", KM#22.1/13 "2007, 2009", KM#38 "2003, 2009".

**Est / ND / unmatched:** Est ×32 refs (recon line 81: 70,49,50,52,53,55,56,57,60,72,75,62,63,64,68,69,77,81,78,79,82,83,88,89,91,137,59,130,167,170,174,188). **Est ×32 vs dl0 ×31 RESOLVED:** KM#72 exception — dash DL ('ND (2003) —', dl=1) AND unmatched «2004 Est. 5000» L124989 → notes='' + Est value в unstructured_notes; dl0_refs == sorted(EST_REFS − {'72'}). ND chunks ×2: KM#71/KM#72 [2003,2004]. PF chunks ×101. **Unmatched non-Est ×2 (of 34 total):** KM#38 L125583 «2003 Sets only 30,000 ————12.00» (dl=1 numeric 2,000,000 → «Тираж 2 000 000 шт.» + 2003 line в unstructured_notes) и KM#157 L125675 «2014 Proof 5,000 —————» (dl=1 dash→'').

**Артефакты (recon line 33):** C0=23 / BF=16 / FB01=0 / R2019=9. ALL C0/BF — ligature corruptions → REPAIRS [('À ','fl'), ('¿ ','fi')] (напр. «\u00c0 anked»→«flanked», «re\u00c0 ection»→«reflection», «\u00bf gurine»→«figure», «Fire\ufb01 ghting»-тип). U+00E9 «décor» (KM#144) легитимен — НЕ guarded. R2019×9 легитимные апострофы сохранены дословно. **Curly quotes ×2:** «Rainis» = KM#68 Subject «Janis Plieksans "Rainis"» (L125056); «Dance» = KM#181 rev (L125853) — сохранены дословно, НЕ guarded. Пост-ремонт глобальный guard: U+00C0/U+00BF/U+FB01 ×0 во всех строковых полях записей.

**Особенности источника сохранены фатально (верность источнику приоритетна):** «cetner» (KM#156 en metal), «Styilized» (KM#51 rev; obv «Stylized design»), «Listene/Lestene» (KM#144), «Sets only 30,000» (KM#38), LATI/LATU declensions, MONETARY SYSTEM «Santimu»; KM#96 EURO-COINAGE inert tail; «5 EURO»×24 real Latvian 0.925 Silver commemoratives — источник авторитетен.

**Empty-field census (probe3):** obverse пусто ×7 (KM#133/134/143/160/162/163/164); reverse пусто ×10 (KM#133/134/143/158/171/172/173/160/162/163); weight пусто ×1 (KM#126); diameter пусто ×2 (KM#50/182); multi-Obv=0. SPOT dump ×22 refs captured field-by-field (probe5: KM#12/13/15/16/17/21/22.1/38/50/51/62/71/72/90/96/114/126/144/150/156/157/178/182); dash_refs(16) = [51,72,76,80,87,139,140,141,142,145,138,157,171,172,173,163]; num_refs(87) полный список в probe5 line 106. KM#196='4,000', KM#194='4,000'.

**Pre-census (свежий прогон _r135_pre_census.py → _out_r137_precensus.txt):** full countries=156 entries=27198 filled=20785 en_nominal=21099 en_series=12065 en_metal=20245; isolated (без внешнего great_britain.json) 155/27148/20785. Нулевой внешний дрейф с post-r136 baseline → pre-census чист. latvia.json уже входит в 156 (legacy) → после merge country-count не изменится.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), germany.json (modified), french_colonies.json (untracked), great_britain.json (untracked). Batch-commit — только явные пути, никогда git add -A.

**Batch-директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии). KUWAIT(r134)=1-я, KYRGYZSTAN(r135)=2-я, LAOS(r136)=3-я страна нового batch накоплены uncommitted → **session-end commit выполняется сейчас** (завершение сессии = разрешённый триггер): явные пути docs/STATUS.md + kuwait.json + kyrgyzstan.json + laos.json (src DIR); LATVIA(r137) build отложен → в этот commit НЕ входит. 10-я страна нового batch завершится на round 146 → следующий полный batch-commit ~round 147.

**Next-move (после batch r151-r152, session-end):** (1) Batch 5 = PITCAIRN ISLANDS + QATAR НЕ начат (директива: завершить batch 4 → статус → commit → конец сессии); следующий batch по той же схеме: specs + census/pins/verify/apply/gate последовательно + recount. (2) Legacy merge batch: PALAU/POLAND/PORTUGAL (additive-merge pattern r137 latvia / r141 lithuania-luxembourg, indent preservation). (3) Deferred (document-only): Bosnia dual-file flag (решение пользователя); Armenian bullion spillover + Belgium SCOWC section (Commons-schema решение); Nagorno-Karabakh uncovered; Latvia 4 / Armenia 3 / Ukraine 300 / USA 12 / Germany 15 / Poland 10 gaps; MONACO/MEXICO as-is (non-SCOWC legacy). Smoke-gate НЕ запускать по директиве — recount единственный integrity-гейт.

## Completed This Round (round 136)

### ✅ Round 136: LAOS — NEW-COUNTRY build из SCOWC 2001-Date text-layer (laos.json: 74 записей, circ=0 + comm=74)

**Тип раунда — NEW-COUNTRY:** laos.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply; pre-census _r135_pre_census.py подтвердил нулевой внешний дрейф с r135: full 155/27124/20711, isolated 154/27074/20711). Протокол = r134 kuwait / r135 kyrgyzstan: schema из 8 ключей верхнего уровня (issuer, issuer_ru, issuer_en, sources, catalog_number_structure, circulating, commemorative, unstructured_notes), indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Имя файла и issuer:** `laos.json`; поля: issuer=laos, issuer_ru=«Лаос», issuer_en='Laos' — в countries.json записи LAOS нет (registry = 40 стран) → прямой паттерн r134 kuwait. catalog_number_structure='' — суффиксной структуры марок в секции нет.

**Границы секции (locked):** START = интро «The Lao Peoples Democratic Republic, located on the Indo-Chinese Peninsula…» L124370; END = интро Латвии «The Republic of Latvia, the central Baltic state» L124811 → контент секции завершается L124810 (последняя строка — дата KM#144 «2006 — PF65 9,750»). Монетный срез lines[124369:124810] = 441 строк; после NOISE_RE-фильтра — 432 (отфильтрованы 9: indd ×3 L124387/124499/124668, PAGE-маркеры ×3 L124388/124500/124669 и колонтитулы ×3: «842 LAO» L124389, «  LAO 843 » L124501, «844 LAO» L124670 — паттерн r128a…r135).

**Структура секции:** интро (L124370–L124375: площадь 91 428 кв. миль / 236 800 км², население 3,6 млн, столица Вьентьян, сельское хозяйство — 95% населения, экспорт олова/лесоматериалов/кофе) + MONETARY SYSTEM «100 Att = 1 Kip» (L124376–L124377) + продолжение имени страны «PEOPLES DEMOCRATIC / REPUBLIC» (L124378–L124379, разрыв переносом) + заголовок STANDARD COINAGE (L124380) — инертны. Хвост PROOF SETS инертен (L124805–L124810): строка даты KM#144 «2006 — PF65 9,750» + заголовок «PROOF SETS» L124806 + FB01-заголовок «Identiﬁ cation» L124807 + строки PS7/PS8/PS9 L124808–L124810 (ссылки KM#74-76 / KM#74-77 / KM#78, 83 — в середине строки) → STRICT_KM_RE привязан к началу строки, marks не порождаются (подтверждено probe2 tail).

**Марки (74, все уникальны):** порядок каталога НЕмонотонный по номерам — machine-verified SRC ORDER: первые 7: 159, 160, 151, 152, 162, 165, 168; последние 4: 90, 135, 99, 144 (full-list REF_ORDER anchor верифицирован против дампа recon). Ручной черновой список пропустил KM#150/157/104/105 (все 1000 KIP между KM#161 и KM#106) — machine-verified SRC ORDER (74 уникальных марок) принят как canonical pin.

**Классификация (правило precious|Subject|Series → comm, r80/r84):** circulating=0; commemorative=74. precious=74 — ВСЕ металлы драгоценные: 0.999 Gold ×36 + 0.925 Silver ×16 + 0.999 Silver ×13 + 0.9999 Gold ×3 (KM#89/90/99) + голый Silver ×3 (KM#126/98/138) + 0.583 Gold ×1 (KM#158) + 0.585 Gold ×1 (KM#168) + голый Gold ×1 (KM#127). themed=35 только через Subject (токенов Series: = 0), union=comm=74, circ=0 (прецедент congo_republic — секция полностью из драгоценных металлов).

**Датирование:** по одному году в каждом чанке (year-len {1:74}), диапазон 2001–2014. dl-len {1:51, 0:23}: dls=[] естественный у 23 Est-чанков — DATE_LINE_RE требует год→(—|число), а «Est.» его разрывает. ND(2009) ×2 (KM#102 L124775, KM#103 L124782: «ND (2009)  1,000») — YEAR_RE механически извлекает years=[2009] → рендер plain 2009; тираж-токен «1,000» числовой → «Тираж 1 000 шт.».

**Тиражи:** числовых токенов ×22 → notes «Тираж N шт.» (пробелы-группировки, без запятых — конвенция корпуса; fmt_mintage(int)); EM-тире ×29 → notes=''; Est. ×23 → notes='' + значения задокументированы в unstructured_notes (прецеденты colombia KM#301, congo_republic, east_caribbean_states): KM#116=2300, 121=888, 122=15000, 123=3800, 127=28000, 128=3800, 131=888, 132=6888, 133=6888, 141=888, 145=6888, 146=6888, 147=688, 152=5000, 157=10000, 158=1000, 161=15000, 163=10000, 164=2888, 165=5000, 166=2888, 167=8888, 168=5000. Итого notes непустые у 22 записей; EST_VALUES-пины механически сверены против дампа probe2 Est-lines (все 23 совпали).

**Деномы (единая семья KIP, 10 varieties):** кип несклоняем → «N кип»/'N kip', числа plain без пробелов-группировок (прецеденты armenia «100000 dram», alderney «1000 фунтов»). Счёт: 500×7, 1000×15, 2000×4, 5000×6, 10000×11, 15000×14, 50000×2, 60000×1, 100000×10, 1000000×4. DENOM_EXPECT карта + `^\d+ KIP$` assert в build-скрипте.

**Металлы (8 varieties, sum=74):** все конвертер-верифицированы; конвенция секции: ru metal — plain precious («серебро»/«золото»), en metal_en — пропись пробы дословно ("0.925 Silver" и т.п.). Metal overrides ×5 (извлечение отбрасывает finish/base-metal описания; восстановлены дословно по прецеденту australia/benin/canada; полнота подтверждена keyword-сканом probe7 по всем 74 чанкам): KM#127 «Gold Plated Bronze» (L124560) → ru «бронза, плакированная золотом» (прецедент azerbaijan); KM#164 «0.999 Silver 1.9981 oz. ASW selective gilt and with jade inlay» (L124528–L124529); KM#166 «0.999 Silver 1.8211 oz. ASW Gilt with Jade Insert» (L124540–L124541); KM#168 «0.585 Gold 0.0094 oz. AGW with 24K Goldplated» (L124422–L124423); KM#169 «0.999 Silver 1.9978 oz. ASW partially gilt» (L124545). ru остаётся plain precious; en сохраняет описание finish.

**Веса арифметически верифицированы (probe3):** KM#88 155.52 g ×0.925 = 4.625 oz ASW ✓, KM#89/90/99/115/135/144 — все сходятся → ремонтов веса НЕТ. KM#88 (60000 KIP, 155.52 g, 65 mm, серебро) — подлинно крупный формат.

**Edge ×11 / Note ×4 / Shape ×1 / Issuer ×2 / Legend ×3:** полей edge/note-source/shape в схеме нет → задокументированы в unstructured_notes (прецедент iraq/ukraine/kuwait r134). Edge: KM#85–90/94–96/98–99 все «Reeded». Note ×4 (KM#104–107): «Central gilt warrior is detachable and stands upright.» Shape ×1 (KM#146 «Shape: 13.92») — опечатка каталога (у KM#120 идентичные спеки с «13.92 mm.») → diameter='' дословно. Issuer/Legend (KM#98/99: «Bank of Lao PDR», Obv./Rev. Legend «THE LAO PEOPLE’S DEMOCRATIC REPUBLIC» / «GODDESS OF THE SEA» — L124687–L124690 / L124795–L124797) — поля в схеме нет → задокументировано.

**Пустые поля (авторитетная перепись probe4):** obverse пусто ×39 (KM# 113/114/117–129/131/134–147/151–154/166–170), reverse пусто ×5 (KM# 141/166/167/168/170), diameter пусто ×12 (KM# 107/116/123/126/128/134/135/138/141/144/146/170), weight пусто ×3 (KM# 98/126/138). Мульти-Obv: 0; фигурные кавычки open=1 close=1 (KM#99 rev «Fo Guang Pu Zhao» — U+201C/U+201D сохранены дословно).

**Артефакты и ремонты:** U+00C0 ×1 — полевой ремонт «À ower» → «flower» (KM#117 rev, L124655; конвенция croatia r81, паттерн «À »→«fl»). U+00BF ×4 — полевые ремонты «¿ sh» → «fish» (KM#117 L124655 / KM#119 L124552 / KM#120 L124593 / KM#121 L124736). U+FB01 ×1 — инертный заголовок PROOF SETS «Identiﬁ cation» (L124807), в поля не попадает. U+2019 ×3 — легитимные апострофы, сохранены дословно: KM#151 rev «Lion’s head» (L124398), KM#98 Obv. Legend (L124688), продолжение легенды KM#99 (L124797). Пост-ремонт глобальный guard: U+00C0/U+00BF/U+FB01 ×0 во всех строковых полях записей.

**Особенности источника сохранены фатально (верность источнику приоритетна):** «Chilasoma» (KM#117 rev L124654) при корректном «Cichlasoma» у KM#119/120/121 — источник непоследователен; «staute» (KM#163 rev L124517), «Naitonal» (KM#164 obv L124529), «Majextic» (KM#127 rev), «Vietrane» (KM#170 subject — «That Luang Vietrane elephants, 450th Anniversary»), «lenght» (KM#143 rev L124761 «Mazu half lenght left»), «Zining» (KM#150 rev L124466), «Don seated» (KM#140 rev L124613), «Two redshank dress apes» (KM#113 rev L124583), «President Print Souphanouvong, 100th Anniversary of Birth» (KM#102/103 subject — «Print» сохранено дословно).

**SPOT-пины (22 refs поле-за-полем):** KM#88/98/99/102/113/117/119/120/121/127/140/143/144/146/150/151/163/164/166/168/169/170 — denom/subject/metal/weight/diameter/obv/rev/years/notes сверены с дампом probe6/probe8 (полные чанки) и dry-run assert'ами; theme-агрегат subject=35/series=0/union=35; notes непустые=22.

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=41059, sha256 **6e6bc0d219e7846ba5ae50758bc1815ba7faf3bbb0731004ef8bcc571363ae61**; parse-back == doc; circ=0 + comm=74 = filled=74, refs уникальны; series-поле у 35 записей; forbidden-token guard (case-insensitive) на выводе — OK; глобальный artifact-leak guard ×0. Применён во все 3 директории с absence-guard + sha-guard'ом, readback sha+parse verified.

**Recount GREEN:** live countries=156 entries=27198 filled=20785 (76.42%) errors=0; **изолированно (без внешнего great_britain.json) = 155/27148/20785** — дельта против pre-r136 baseline (+1/+74/+74). en nominal=21099 (+74), en series=12065 (+35 — тематические записи Лаоса), en metal=20245 (+74). Regression: kyrgyzstan.json (sha c56b8371…), kuwait.json (44517040…), korea_south.json (c8e6f044…), korea_north.json (7bc4157c…), kiribati.json (c39cbd31…), kenya.json (e1532295…), kazakhstan.json (a60b2649…), jersey.json (bce2ccc1…), jordan.json (b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), french_colonies.json (untracked), germany.json (modified), great_britain.json (untracked). Pre-census подтвердил нулевой внешний дрейф с r135. Recount-гейт учитывает great_britain.json через изолированный census; будущий batch-commit — только явные пути, никогда git add -A.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → KUWAIT (r134) = 1-я страна нового batch, KYRGYZSTAN (r135) = 2-я, LAOS (r136) = 3-я; 10-я страна нового batch завершится на round 143 → следующий batch-commit ~round 144.

**Следующая секция SCOWC:** Round 137 LATVIA (интро «The Republic of Latvia, the central Baltic state» L124811; MONETARY SYSTEM «100 Santimu = 1 Lats» L124816–L124817; первая марка KM# 15 SANTIMS L124822).

## Completed This Round (round 135)

### ✅ Round 135: KYRGYZSTAN — NEW-COUNTRY build из SCOWC 2001-Date text-layer (kyrgyzstan.json: 70 записей, circ=9 + comm=61)

**Тип раунда — NEW-COUNTRY:** kyrgyzstan.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply; pre-census _r135_pre_census.py подтвердил нулевой внешний дрейф с r134: full 154/27054/20641, isolated 153/27004/20641). Протокол = r134 kuwait: schema из 8 ключей верхнего уровня (issuer, issuer_ru, issuer_en, sources, catalog_number_structure, circulating, commemorative, unstructured_notes), indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Имя файла и issuer:** `kyrgyzstan.json`; поля: issuer=kyrgyzstan, issuer_ru=«Кыргызстан», issuer_en='Kyrgyzstan' (countries.json KG L9). catalog_number_structure='' — суффиксной структуры марок в секции нет.

**Границы секции (locked):** START = интро «The Kyrgyz Republic, (formerly Kirghiz S.S.R., a Union Republic of the U.S.S.R.), is an independent state since Aug. 31, 1991…» L123895; END = интро Лаоса «The Lao Peoples Democratic Republic…» L124370 → контент секции завершается L124369 (последняя строка MINT SETS «MS1 2008 (6) — KM#11-16 — 30.00»). Монетный срез lines[123894:124369] = 475 строк; после NOISE_RE-фильтра — 463 (отфильтрованы 12: indd ×4 L123959/124085/124163/124250, PAGE-маркеры ×4 L123960/124086/124164/124251 и колонтитулы ×4: собственные «838 KYRGYZSTAN» L123961, «  KYRGYZSTAN 839 » L124087, «840 KYRGYZSTAN» L124165 + СМЕЩЁННЫЙ колонтитул следующей страны «  LAO 841 » L124252 — паттерн r128a/JERSEY…r134/KUWAIT).

**Структура секции:** интро (L123895–L123899: независимость с 31 августа 1991, член ООН и СНГ, последняя союзная республика, объявившая суверенитет; столица Бишкек, ранее Фрунзе) + MONETARY SYSTEM «100 Tiyin = 1 Som» (L123900–L123901 — инертна) + заголовки разделов REPUBLIC (L123902) и STANDARD COINAGE (L123903) — инертны. MINT SETS в конце секции (L124367–L124369: таблица «KM# Date Mintage Identiﬁ cation Issue Price Mkt Val» + строка MS1 2008 (6) — KM#11-16 — 30.00) инертна для извлечения: STRICT_KM_RE привязан к началу строки («MS1 ...» не совпадает), год «2008» в MS1-строке не в начале строки → YEAR_RE/DATE_LINE_RE его не ловят (подтверждено дампом probe2: KM# 68 years=[2015], dls=1). PROOF SETS в секции нет.

**Марки (70, все уникальны):** порядок каталога НЕмонотонный по номерам — первые 17: 11, 12, 13, 14, 19, 21, 35, 31, 33, 45, 47, 51, 57, 58, 70, 72, 76; последние 4: 77, 42, 56, 68 (full-list REF_ORDER anchor верифицирован против дампа probe2; KM# 43 стоит на позиции 44 между 41 и 39).

**Классификация (правило precious|Subject|Series → comm, r80/r84):** circulating=9; commemorative=61. precious=47: 0.925 Silver ×43 + 0.825 Silver ×1 + Silver ×1 + 0.999 Gold ×2 (is_precious по silver|gold|platinum|palladium). themed=54 (Subject ×49 + Series ×15, пересечение ×8 → union 54); themed не-precious ×14; union=comm=61. circ=9 в порядке источника: KM# 11, 12, 13, 14, 47, 15, 16, 52, 43 — базовые металлы БЕЗ токенов Subject/Series. Особенность классификации: KM# 47 (Khan-Tengri Peak) и KM# 52 (Man with Komuz) — медно-никелевая база без Subject/Series → circ по механическому правилу (прецедент denmark/czech); содержательно это памятные выпуски, но schema-правило приоритетно.

**Датирование:** по одному году в каждом чанке (year-len {1:70}), диапазон 2001–2018 (KM# 4 = 2001 … KM# 78 = 2018). dl-len {1:63, 0:7}: dls=[] естественный у 7 чанков — DATE_LINE_RE требует год→(—|число), а «Sets only» (KM# 11 L123909) и «Est.» (KM# 48) его разрывают; «ProoÀ ike» ×5 (KM# 19/21/35 = 2008, KM# 31/33 = 2009, строки L123934/123940/123946/123952/123958) тоже разрывает → ручной захват.

**Тиражи:** числовых токенов ×52 → notes «Тираж N шт.» (пробелы-группировки, без запятых — конвенция корпуса; fmt_mintage(int)); EM-тире ×11 (KM# 12/13/14/15/16/36/43/49/50/75/77) → notes=''; аномальные "ProoÀ ike" ×5 → ручной захват r97-техника (assert '5,000' на каждой строке) → «Тираж 5 000 шт.»; консервативные пропуски ×2 (KM# 11 «Sets only 95,000», KM# 48 «Est.») → notes='. Итого notes непустые у 57 записей. MINT_SPOT-пины: KM# 42 → «Тираж 13 000 шт.», KM# 45 → «Тираж 5 000 шт.», KM# 72 → «Тираж 4 000 шт.», KM# 36/50 → '', KM# 19/31 → аномалия, KM# 11/48 → ''.

**Деномы (9 varieties, SOM/TIYIN-семьи):** голый SOM ×14 → «сом»/'som' + голый TIYIN ×1 (KM# 11) → "тийин"/'tiyin' (прецедент korea-south r133 голый WON «вона», kuwait r134 голый FILS); 3 SOM ×1 → "3 сома"/'3 som'; 5/10/100/200 SOM ×4/×45/×2/×1 → «N сомов»/'N som' (en инвариантен — прецедент azerbaijan «5 манатов»→"5 manat"); 10/50 TIYIN ×1 каждый → «10/50 тийинов»/'10/50 tiyin' (множественное программно +«ов» к базе «тийин»).

**Металлы (8 varieties, sum=70):** все конвертер-верифицированы (ru_metal/en_metal agree): Aluminum-Bronze → «алюминиевая бронза» ×1; Brass Plated Steel → «латунированная сталь» ×2; Copper-Nickel → «медно-никелевый сплав (мельхиор)» ×16; Nickel Plated Steel → «никелированная сталь» ×4; 0.825 Silver / 0.925 Silver / голый Silver → «серебро» ×1/×43/×1; 0.999 Gold → «золото» ×2. Override не потребовалось. oz.-токены ASW/AGW отсечены конвенцией r127.

**Edge ×13 / Note ×11 / Shape ×2:** Edge и Note (например «Prev. KM #8» у KM# 11) — полей edge/note-source в схеме нет → задокументированы в unstructured_notes (прецедент iraq/ukraine/kuwait r134). Shape (KM# 74 «Square», KM# 75 «Octagonal» — строка L124337–124338 разорвана переносом) — поля shape в схеме нет → задокументировано. НЕТ Obv у 16 чанков (KM# 8/9/18/22/24/25/26/27/28/29/31/32/33/34/35/42 = 70−54 токенов Obv), НЕТ Rev у 6 (KM# 9/22/31/32/33/34 = 70−64) — поля obverse/reverse пустые в записи.

**Артефакты и ремонты:** U+00C0 ×12 — 5 инертных в date-регионе («ProoÀ ike», не попадают в поля) + 7 полейных ремонтов единообразно «À »→«fl» (конвенция croatia r81): KM# 5 rev, KM# 38 rev, KM# 44 rev, KM# 49 obv, KM# 63 obv, KM# 73 rev, KM# 56 obv. U+00BF ×1: KM# 27 rev «Mother ¿ eld» → «Mother field» (L124142). Цифровой артефакт «Econo0mic» ×1: KM# 65 subject → «Eurasian Economic Union» (L124301). U+FB01 ×1 — инертный заголовок MINT SETS «Identiﬁ cation» (L124368), в поля не попадает. Пост-ремонт глобальный guard: U+00C0/U+00BF/U+FB01/«Econo0mic» ×0 во всех строковых полях записей.

**Особенности источника сохранены фатально (верность источнику приоритетна):** «Mountian» (KM# 45/46 rev), «calvary» (KM# 58/62 rev), «Chynqyz Aytmatov» (KM# 24 rev) vs «Chinqiz Aitmatov’s work’s» (KM# 25, U+2019 + притяжательное -'s) vs «Chingiz Aitmatov’s works» (KM# 26) vs «Chinqiz Aitmatov’s works» (KM# 27/28/29), «Great Chanat» (KM# 59), «Kyrgystan» (KM# 56 rev), «Kumranjan Datka» (KM# 50) vs «Kurmanjan Datka» (KM# 56), «spriral» (KM# 75 obv), «medow» (KM# 49 rev); International Year of the mountains (KM# 5, строчная m) vs …Mountains (KM# 6). Вес 31.10 g у KM# 38/41 (нестандартный для 10 SOM — обычно 28.28 g); диаметр 38.5 mm у KM# 28/29; 38.61 mm у KM# 42/74/75/77.

**SPOT-пины (14 refs поле-за-полем, пост-ремонт значения):** KM# 5/11/19/23/27/38/42/43/47/52/56/65/68/75 — denom/subject/series/metal/weight/diameter/obv/rev/years/notes сверены с дампом probe2 (после repair()); theme-агрегат subject=49/series=15/union=54; notes непустые=57.

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=43114, sha256 **c56b83711fb96d1b3bcd8ade4a5ae2ee51ab42f5a365ab871f81fbdcb8d48cd9**; parse-back == doc; circ=9 + comm=61 = filled=70, refs уникальны; series-поле у 54 записей; forbidden-token guard (case-insensitive «numista») на выводе — OK; глобальный artifact-leak guard ×0. Применён во все 3 директории с absence-guard + sha-guard'ом, readback sha+parse verified.

**Recount GREEN:** live countries=155 entries=27124 filled=20711 (76.36%) errors=0; **изолированно (без внешнего great_britain.json) = 154/27074/20711** — дельта против pre-r135 baseline (+1/+70/+70). en nominal=21025 (+70), en series=12030 (+54 — тематические записи Кыргызстана), en metal=20171 (+70). Regression: kuwait.json (sha 44517040…), korea_south.json (c8e6f044…), korea_north.json (7bc4157c…), kiribati.json (c39cbd31…), kenya.json (e1532295…), kazakhstan.json (a60b2649…), jersey.json (bce2ccc1…), jordan.json (b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), french_colonies.json (untracked), germany.json (modified), great_britain.json (untracked). Pre-census подтвердил нулевой внешний дрейф с r134. Recount-гейт учитывает great_britain.json через изолированный census; будущий batch-commit — только явные пути, никогда git add -A.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → KUWAIT (r134) = 1-я страна нового batch, KYRGYZSTAN (r135) = 2-я; 10-я страна нового batch завершится на round 143 → следующий batch-commit ~round 144.

**Следующая секция SCOWC:** Round 136 LAOS (интро «The Lao Peoples Democratic Republic» L124370; смещённый колонтитул «  LAO 841 » L124252 уже отфильтрован как noise в r135).

## Completed This Round (round 134)

### ✅ Round 134: KUWAIT — NEW-COUNTRY build из SCOWC 2001-Date text-layer (kuwait.json: 22 записи, circ=10 + comm=12)

**Тип раунда — NEW-COUNTRY:** kuwait.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply). Протокол = r133 korea_south: 12-key schema, indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Имя файла и issuer:** `kuwait.json`; поля: issuer=kuwait, issuer_ru=«Кувейт», issuer_en='Kuwait'. Прецедента issuer для Кувейта в корпусе нет — первая страновая запись Кувейта.

**Границы секции (locked):** START = интро «The State of Kuwait, a constitutional monarchy located…» L123701; END = интро Кыргызстана «The Kyrgyz Republic…» L123895 → контент секции завершается L123894 (последняя строка PROOF SETS «PS6 2008 (6) — KM#9b-14b — —»). Монетный срез lines[123700:123894] = 194 строк; после NOISE_RE-фильтра — 191 (отфильтрованы 3: indd-строка L123814, PAGE-маркер «===== PAGE 838 =====» L123815 и СМЕЩЁННЫЙ колонтитул следующей страны «  KYRGYZSTAN 837 » L123816 — колонтитул страницы Кыргызстана попал в разворот Кувейта; паттерн r132 «KOREA-SOUTH 833» внутри секции КНДР). Собственных колонтитулов KUWAIT в этой секции НЕТ.

**Структура секции:** интро (L123701–L123705: Аравийский полуостров, северо-западный угол Персидского залива, площадь 6 880 sq. mi / 17 820 sq. km, население 1,7 млн, столица Кувейт; нефть — основа экономики, 95% экспорта) + RULERS (L123706–L123709: династия Ас-Сабах; Джабир ибн Ахмад 1977–2006; сабах аль Ахмад ас-Сабах с 2006) + MONETARY SYSTEM «1000 Fils = 1 Dinar» (L123710–L123711 — инертна, до первого KM#) + SOVEREIGN EMIRATE (L123712) + MODERN COINAGE (L123713). Первый mark KM# 9a L123714; последняя строка L123894.

**Марки (22, все уникальны):** порядок каталога монотонный — 9a, 9b, 10, 10a–10c, 11, 11a–11c, 12, 12a–12c, 13, 13a–13c, 14, 14a–14c (full-list anchor верифицирован). PROOF SETS (L123891–L123894: PS5 2008 (6) — KM#9a-14a — 600; PS6 2008 (6) — KM#9b-14b — —) находятся внутри чанка KM# 14c и инертны для извлечения: STRICT_KM_RE привязан к началу строки (mark=None на set-строках, включая заголовок «KM# Date Mintage…»), KW_YEAR_RE требует AH-префикс («2008 (6)» не совпадает). MINT SETS в секции нет.

**Классификация (правило precious-only — токенов Subject/Series в секции НЕТ):** circulating=10; commemorative=12. precious=12: 6 серебряных proof-выпусков 0.925 Silver (KM# 9a/10a/11a/12a/13a/14a) + 6 золотых proof-выпусков 0.917 Gold (KM# 9b/10b/11b/12b/13b/14b); themed=0; circ=10 базовых металлов: Nickel-Brass ×2 (KM# 10/11), Brass Plated Steel ×2 (10c/11c), Copper-Nickel ×3 (12/13/14), Stainless Steel ×2 (12c/13c), Nickel Plated Steel ×1 (14c).

**Датирование и тиражи:** двойная AH-AD датировка «AH1429-2008» — год хиджры отброшен, извлечён AD-год после дефиса (KW_YEAR_RE = строчно-привязанный AH-префикс; прецедент bahrain r46; не ловит годы правителей «1977-2006» и PROOF SETS «2008 (6)»). Диапазон 2001–2016. year-len counter {1:12, 3:2, 4:2, 6:1, 8:1, 9:3, 10:1}; dls=79; notes=0. **Аномалии источника (верность источнику):** KM# 12 — 11 date-lines но 10 уникальных лет (AH1423-2002 и AH1424-2002 оба соответствуют AD 2002, два года хиджры → один григорианский год); KM# 10 — 10 date-lines но 9 уникальных лет (AH1427 соответствует и AD 2006, и AD 2007). dl-len {1:12, 3:2, 4:2, 6:1, 8:1, 9:2, 10:1, 11:1} = 79. Тиражи: все 79 date-lines имеют токен «—» (×73) или «Proof» (×6, чанки b-суффиксов) — числовых тиражей в секции нет → notes='' у всех 22 записей; format_years: полностью последовательных многолетних наборов нет → все через запятую.

**Деномы (6 varieties, FILS-семья):** голый FILS ×2 (KM# 9a/9b) → «филс»/'fils' (прецедент korea-south r133 голый WON «вона»; мужской корень по bahrain); 5/10/20/50/100 FILS ×4 каждый → «N филсов»/'N fils' (bahrain дословно; n%10 ∈ {0,5} → всегда «филсов»). nominal_en строчными.

**Металлы (7 varieties, sum=22):** все конвертер-верифицированы (ru_metal/en_metal agree): 0.925 Silver → «серебро» ×6; 0.917 Gold → «золото» ×6; Nickel-Brass → «никелевая латунь» ×2; Brass Plated Steel → «латунированная сталь» ×2; Copper-Nickel → «медно-никелевый сплав (мельхиор)» ×3; Stainless Steel → «нержавеющая сталь» ×2; Nickel Plated Steel → «никелированная сталь» ×1. Override не потребовалось. oz.-токены ASW/AGW отсечены конвенцией r127.

**Edge ×3 / Note ×1 / Ruler ×18:** Edge (KM# 12 L123790, KM# 13 L123831, KM# 14 L123863 — везде «Edge: Reeded») — поля edge в схеме нет → документировано в unstructured_notes (прецедент iraq/ukraine). Note ×1 (KM# 12 L123791 «Note: Varieties exist.») исключён из записи и задокументирован (прецедент Kenya r130/Jamaica r125). Ruler ×18 токенов («Ruler: Jabir Ibn Ahmad») — поля ruler в схеме нет → документированы; у записей с c-суффиксом (KM# 10c/11c/13c/14c) токена Ruler в источнике НЕТ.

**Артефакты:** U+FB01 ×1 — инертный заголовок PROOF SETS (лигатура fi в слове «Identification», L123892): не ремонтируется, в поля не попадает (глобальный guard ×0). U+00C0/U+00BF ×0 — ремонт не потребовался.

**Особенности источника сохранены фатально (верность источнику приоритетна):** KM# 12c — НЕТ веса в источнике («Stainless Steel, 20 mm.» без граммового значения) → weight=''; KM# 12c obverse — обрезанная легенда «Value» (строка L123819 обрывается перед Rev:); KM# 10c obv «Value in circle» (не «within circle») сохранён дословно; KM# 12a/12b rev «Dhow, dates below» — паттерн a/b НЕпоследователен на 20 FILS (9a/10a/11a — «Ship with sails», но 12a/12b — «Dhow»).

**SPOT-пины (10 refs поле-за-полем):** KM# 9a/9b/10/10c/12/12a/12c/13/14/14c — denom/metal/weight/diameter/obv/rev/years сверены с источником вручную, включая пост-аномальные значения (KM# 10c «Value in circle», KM# 12c weight='' + obv «Value», KM# 12a/12b «Dhow»).

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=16671, sha256 **44517040ae6e4a31fd6522db927ca08750170658866c0e7791b32baf8508b48d**; parse-back == doc; circ=10 + comm=12 = filled=22, refs уникальны; forbidden-token guard (case-insensitive) на выводе — OK; глобальный artifact-leak guard ×0. Применён во все 3 директории с sha-guard'ом, readback sha+parse verified.

**Recount GREEN:** live countries=154 entries=27054 filled=20641 (76.30%) errors=0; **изолированно (без внешнего great_britain.json) = 153/27004/20641** — дельта против post-r133 baseline = **+1 страна / +22 entries / +22 filled**. en nominal=20955, en series=11976 (не изменился — у Кувейта нет series), en metal=20101. Regression: korea_south.json (sha c8e6f044…), korea_north.json (sha 7bc4157c…), kiribati.json (sha c39cbd31…), kenya.json (sha e1532295…), kazakhstan.json (sha a60b2649…), jersey.json (sha bce2ccc1…), jordan.json (sha b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), french_colonies.json (untracked), germany.json (modified), great_britain.json (untracked). Recount-гейт учитывает great_britain.json через изолированный census; будущий batch-commit — только явные пути, никогда git add -A.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → KUWAIT = 1-я страна нового batch (batch 1c1551b покрыл rounds 124–133: ivory_coast, jamaica, japan, jersey, jordan, kazakhstan, kenya, kiribati, korea_north, korea_south). Следующий batch-commit ~round 143 (~10 стран накопится).

**Следующая секция SCOWC:** Round 135 KYRGYZSTAN (интро «The Kyrgyz Republic» L123895; monetary system «100 Tiyin = 1 Som» L123900–L123901).

## Completed This Round (round 133)

### ✅ Round 133: KOREA-SOUTH — NEW-COUNTRY build из SCOWC 2001-Date text-layer (korea_south.json: 50 записей, circ=9 + comm=41)

**Тип раунда — NEW-COUNTRY:** korea_south.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply). Протокол = r132 korea_north: 12-key schema, indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Имя файла и issuer (решение):** `korea_south.json` — пара с korea_north.json, каталожный порядок SCOWC; ReferenceCatalogService.cs грузит по полю `issuer` (filename — только fallback), поэтому имя файла не влияет на загрузку. Поля: issuer=korea_south, issuer_ru=«Южная Корея», issuer_en='South Korea' — зеркало r132 («Северная Корея»/«North Korea»); существующего issuer-прецедента для Южной Кореи в корпусе нет (только тексты liberia series).

**Границы секции (locked):** START = интро «The Republic of Korea, situated in northeastern Asia…» L123293; END = интро Кувейта «The State of Kuwait…» L123701 → контент секции завершается L123700 (последняя строка PROOF SETS «PS10 2001 (6) 2,002 KM#90-95 — 2,500»). Монетный срез lines[123292:123700] = 408 строк; после NOISE_RE-фильтра — 399 (отфильтрованы 9: indd ×3, PAGE-маркеры ×3, колонтитулы KOREA-SOUTH ×3). Смещённых колонтитулов в этой секции НЕТ (в отличие от r132/KOREA-NORTH): все три — собственные («834 KOREA-SOUTH», «KOREA-SOUTH 835», «836 KOREA-SOUTH»).

**Структура секции:** интро (L123293–L123299: южная половина Корейского полуострова, площадь 38 025 sq. mi / 98 480 sq. km, население 42,5 млн, столица Сеул; экономика — сельское хозяйство и лёгкая/средняя промышленность; экспорт нефтяных танкеров, автомобилей, фанеры, электроники и текстиля) + NOTE «For earlier coinage see Korea.» (L123300 — инертен, до первого KM#) + MINT «KOMSCO - Korea Minting and Security Printing Corporation» (L123301–L123302; страновой маркер двора → mints=[] у всех записей; прецедент r132 «Pyongyang») + REPUBLIC (L123303) + REFORM COINAGE «10 Hwan = 1 Won» (L123304–L123305 — инертна, до первого KM#). Первый mark KM# 31 L123307; последняя строка L123700.

**Марки (50, все уникальны):** порядок источника немонотонный по номерам KM. Первые 20: 31, 32, 33.2, 33.2a, 103, 34, 35.2, 27, 89, 112, 127, 115, 116, 124, 125, 90–93, 98; последние 20: 97, 102, 104–106, 108, 109, 129, 95, 114, 120, 107, 110, 111, 121–123, 130, 131, 132. MINT SETS (L123693–L123697: MS8 2001 (7) — KM#27, 31, 32, 33.2, 34, 35.2, 89; цены 10.00/22.50) + PROOF SETS (L123698–L123700: PS10 2001 (6) 2,002 KM#90-95 — 2,500) находятся внутри чанка KM# 132 и инертны для извлечения: STRICT_KM_RE привязан к началу строки (mark=None на всех set-строках), DATE_KS не захватывает «2001 (7)»/«2001 (6)» (скобка разрывает совпадение токена); регион KM# 132 = годы [2014] / dls [('2014','30,000')] только.

**Классификация (правило r101/r102/r118/r120/r122: precious|Subject|Series → comm):** circulating=9; commemorative=41. precious=37 (is_precious по \b(silver|gold|platinum|palladium)\b); themed=33 (Subject ×29 + Series ×9 токенов; пересечение с precious = 29), union=comm=41, circ=9 — чистые базовые металлы без тематики: KM# 31/32/33.2/33.2a/103/35.2/27/112/116. Theme-поле = subject-or-series (r126/r127 convention) → entry['series']/entry['series_en'].

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=34138, sha256 **c8e6f044e9e87e594666f8dae9ad9a5b285a3e780365f1798ecc075f7ad66cc1**; parse-back == doc; circ=9 + comm=41 = filled=50, refs уникальны; forbidden-token guard (case-insensitive) на выводе — OK; глобальный artifact-leak guard ×0. Применён во все 3 директории с sha-guard'ом (перезапись только точного предыдущего r133-sha), readback sha+parse verified.

**Датирование и тиражи:** простые AD-годы (юльчэ-система КНДР здесь отсутствует); KS_YEAR_RE привязан к началу строки; диапазон 2001–2014; year-len counter {1:42, 4:1 KM#33.2a, 5:1 KM#33.2, 8:1 KM#103, 12:5 (KM# 27/31/32/34/35.2)}; записей без года нет. **НОВАЯ multi-year конвенция тиражей** (прецедентный скан probe2/3 + per-file разбивка statusprobe: корпус до r133 — 156 записей с multi-year years + непустыми notes; доминирует range-формат X—Y ×99 — canada ×91 (russia ×4, usa ×2, finland/portugal ×1), «от-до» ×12 все bulgaria): single-year numeric ×29 → «Тираж N шт.» (r98-эвристика: единственный год + единственная date-line + числовой токен); multi-year с числовыми date-lines ×8 → range min≠max → «Тиражи X—Y шт.»: KM# 31/32 «Тиражи 20 000—130 000 шт.», KM# 33.2 «Тиражи 100 000 000—345 000 000 шт.», KM# 103 «Тиражи 40 800 000—210 000 000 шт.», KM# 34 «Тиражи 50 000 000—169 000 000 шт.», KM# 35.2 «Тиражи 205 000 000—490 000 000 шт.», KM# 27 «Тиражи 45 000 000—170 000 000 шт.»; min==max → одиночный «Тираж N шт.» (прецедент bulgaria KM#22.1): KM# 33.2a «Тираж 109 200 000 шт.». EM-тире ×13 → notes=''. mtype counter {numeric:29, range:7, range-single:1, EM:13} = 50; noted=37. Struct pairs (years,dls): {(12,12):5, (8,8):1, (5,5):1, (4,4):1, (1,1):42} — у всех multi-year чанков dls == years count. Формат: обычные пробелы, тысячи сгруппированы.

**Деномы (14 varieties, все WON-семья, женский род):** голый WON ×1 → «вона»; все числовые ≥5 → «N вон» (случаев 2–4 «воны» в секции нет): 5/10/50/100/500/1000/2000/5000/10000/15000/20000/30000/50000 WON. Счётчик: 10000 WON ×11, 20000 WON ×11, 30000 WON ×6, 50000 WON ×6, 10 WON ×3, 1000 WON ×3, 2000 WON ×2, 5000 WON ×2, остальные ×1 каждый. nominal_en строчными («N won», голый «won») — прецедент r132 korea_north («2 won», «won»); заглавного «WON» в корпусе нет.

**Металлы (12 varieties, sum=50):** конвертер-верифицированные (ru_metal/en_metal agree): Aluminum → «алюминий» ×1; Aluminum-Bronze → «алюминиевая бронза» ×2; Brass → «латунь» ×3; Copper → «медь» ×1; Copper-Nickel → «медно-никелевый сплав (мельхиор)» ×3; Copper-Nickel-Zinc → «медно-никель-цинковый сплав» ×1; Silver ×3 / 0.900 Silver ×1 / 0.999 Silver ×25 → «серебро»; 0.999 Gold ×8 → «золото» (проба сохранена в metal_en — прецедент jersey r127/r128a/kiribati r131). **Два кастомных override** (конвертер теряет информацию): KM# 103 «Copper Clad Aluminum» → «алюминий, плакированный медью» (конвертер даёт «алюминий», теряя медную плакировку; грамматика canada «цинк, плакированный медью» — базовый металл первым; прямого прецедента корпуса нет); KM# 127 Tri-Metallic → конвертер generic-путь даёт «триметалл: медь, никель и цинк» (теряет структуру колец) → структурный пин по образцу france KM#1008.2 («... в центре, ... во внутреннем кольце, ... во внешнем кольце») с полными протокольными именами: «триметалл: медь в центре, медно-никелевый сплав (мельхиор) во внутреннем кольце, медно-никель-цинковый сплав во внешнем кольце» (fiji KM#154–163 «трёхметалл: медный центр…» — старый адъективный вариант с ё; france новее и протокол-консистентен). oz.-токены ASW/AGW отсечены конвенцией r127.

**Артефакты и опечатки источника:** U+00C0 ×1 (L123614, KM# 95 «À anked»→«flanked») + U+00BF ×3 единообразно «¿ »→«fi» (L123563 KM# 97 «Paci¿ c»→«Pacific»; L123620 KM# 114 «¿ reworks»→«fireworks»; L123663 KM# 122 «¿ nish»→«finish») — БЕЗ особого случая (в отличие от r132 KM#1141 «Ar¿ can»). U+FB01 ×2 — обе в инертных заголовках таблиц MINT/PROOF SETS («Identiﬁ cation», L123694/L123699): не ремонтируются, в поля не попадают (глобальный guard ×0). После ремонта артефактов не осталось (assert ×0). Опечатки/особенности источника сохранены фатально (верность источнику приоритетна): «Vista Pacific Economic Cooperation and value below» (KM# 97 obv — обрезанная формулировка источника), «running thru» (KM# 122 rev), «High Jumping athlete» (KM# 122 obv), «Nude soccer player» (KM# 95 rev), «Mascots Yeony and Suny» (KM# 127 obv), «Manchurian crane» (KM# 27 obv).

**Legend ×3 / Note ×4 / Shape ×3:** Legend (KM# 104/105/132) — везде паттерн «Obv. Legend: THE BANK OF KOREA…» → не извлекается в obverse (stop-токен «Obv. Legend:» в NEXT_AFTER_OBV; прецедент Jordan r128b); Legend KM# 132 содержит «Pope Francis's Visit to Korea - 2014-.THE BANK OF KOREA.5000 WON» — инертен. Note ×4 исключены из записей (прецедент Kenya r130/Jamaica r125), задокументированы в unstructured_notes: KM# 103 «Prev. KM #106.» + KM# 102 «Prev. KM #103.» (аномалия cross-reference — KM# 102 (серебро 20000 WON, 2005) ссылается на KM# 103, который является медно-алюминиевым 10 WON 2006—2013, т.е. более поздним и НЕ серебряным; KM# 103 (10 WON) ссылается на KM# 106 — серебряный 20000 WON 2008, тоже более поздний; вероятно опечатка источника, сохранено дословно), KM# 34 «Die varieties exist.», KM# 105 «Prev. KM #102.» Shape ×3 исключены: KM# 104 «Round with square center hole», KM# 105/106 «12-sided».

**SPOT-пины (17 refs поле-за-полем):** KM# 31/27/33.2a/103/89/90/95/97/104/105/106/114/116/122/127/131/132 — denom/metal/weight/diameter/subject/series/obv/rev/years/notes сверены с источником вручную (probe3/4/5 chunk dumps), включая post-repair значения: «Nude soccer player flanked by other players» (KM# 95 после À-repair), «Vista Pacific Economic Cooperation…» (KM# 97 после ¿-repair), «Stadium, fireworks, soccer ball» (KM# 114), «Athlete running thru finish line tape in color» (KM# 122).

**Recount GREEN:** live countries=153 entries=27032 filled=20619 (76.28%) errors=0; **изолированно (без внешнего great_britain.json) = 152/26982/20619** — дельта против post-r132 baseline = **+1 страна / +50 entries / +50 filled**. en nominal=20933, en series=11976, en metal=20079. Regression: korea_north.json (sha 7bc4157c…), kiribati.json (sha c39cbd31…), kenya.json (sha e1532295…), kazakhstan.json (sha a60b2649…), jersey.json (sha bce2ccc1…), jordan.json (sha b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), french_colonies.json (untracked), germany.json (modified), great_britain.json (untracked). Все mtime внешних файлов предшествуют r132-recount и не менялись с тех пор (preprobe: france 18:15:24, french_colonies 18:15:27, germany 20:18:16, great_britain 20:22:17 — все до korea_north 20:23:25). Recount-гейт учитывает great_britain.json через изолированный census; будущий batch-commit — только явные пути, никогда git add -A.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → KOREA-SOUTH = 10-я страна → **batch-commit из-за** после round 133. Накоплено 10 стран: ivory_coast, jamaica, japan, jersey, jordan, kazakhstan (modified), kenya, kiribati, korea_north, korea_south + STATUS.md (modified). Явные пути только.

**Следующая секция SCOWC:** Round 134 KUWAIT (интро «The State of Kuwait» L123701).

## Completed This Round (round 132)

### ✅ Round 132: KOREA-NORTH — NEW-COUNTRY build из SCOWC 2001-Date text-layer (korea_north.json: 1051 записей, circ=529 + comm=522)

**Тип раунда — NEW-COUNTRY:** korea_north.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply). Протокол = r131 kiribati: 12-key schema, indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Имя файла (решение):** `korea_north.json` — сохраняет порядок каталога SCOWC (KOREA-NORTH → KOREA-SOUTH), пара с будущим `korea_south.json`; прецедент `austria_hungary.json` (каталожный порядок). ReferenceCatalogService.cs грузит по полю `issuer` (filename — только fallback), поэтому имя файла не влияет на загрузку; directional-конвенций в коде нет (`north_*` файлов не существует).

**Границы секции (locked):** START = интро «The Democratic Peoples Republic of Korea, situated in northeastern Asia…» L117478; END = интро Корея-Юг «The Republic of Korea…» L123293 → контент секции завершается L123292. Монетный срез lines[117477:123292] = 5815 строк; после NOISE_RE-фильтра — 5707 (отфильтрованы 108: indd ×36, PAGE-маркеры ×36, колонтитулы KOREA-NORTH/KOREA-SOUTH в обе стороны ×36).

**Ловушка смещённого колонтитула (прецедент Jersey r128a / Kazakhstan r129 / Kenya r130 / Kiribati r131):** колонтитул «KOREA-SOUTH 833» (L123143) стоит ВНУТРИ секции КНДР — контент за ним (KM# 1203–1216, серии «East gate of Pyeongyang», World Cup Soccer, South Africa 2010) принадлежит KOREA-NORTH. Границами секций служат интро-абзацы, а не колонтитулы/PAGE-маркеры.

**Структура секции:** интро (L117478–L117484: северная половина Корейского полуострова, площадь 46 540 sq. mi / 120 540 sq. km, население 20 млн, столица Пхеньян; экономика — тяжёлая промышленность и сельское хозяйство; экспорт металлов, минералов и сельхозпродукции) + MONETARY SYSTEM «100 Chon = 1 Won» (L117485–L117486) + MINT «Pyongyang» (L117487–L117488; маркеров дворов в date-lines нет → mints=[] у всех записей) + DATING юльчэ-система (L117489–L117494: «Kim II Sung» — написание источника сохранено фатально, «born in 1911» — утверждение источника; «Quel» = месяц, «Quil» = день, «9 Quel 3 Quil refers to September 3rd»; западные даты в скобках после юльчэ) + PEOPLES REPUBLIC (L117495) + DECIMAL COINAGE (L117496). Первый mark KM# 183 L117498; последняя date-строка L123291.

**Марки (1051, все уникальны):** порядок источника немонотонный по номерам KM. Первые 20: 183–197, 499, 157, 157a, 158, 158a; последние 20: …1250–1261, 1214, 1215, 1216. Подраздела PROOF SETS в секции нет. Shape ×8 и Lettering ×1 токены не извлекаются (конвенция); «Rev. Legend:» не извлекается в reverse (прецедент Jordan r128b NEXT_AFTER_REV).

**Классификация (правило r101/r102/r118/r120/r122: precious|Subject|Series → comm):** circulating=529; commemorative=522. precious=472 (is_precious по \b(silver|gold|platinum|palladium)\b, включая биметалл KM# 477/950); themed=143 (Subject ×129 + Series ×14 «European Union Euro Commemoratives»/«Endangered Wildlife», пересечений нет). **Это фиксирует коррекцию устаревшей оценки 520/531** — probe16 supersedes ранний estimate; фактический pipeline-census = comm=522/circ=529. Theme-поле = subject-or-series (r126/r127 convention) → entry['series']/entry['series_en'].

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=434098, sha256 **7bc4157c484854c8ccfffd12a6953a1de1e2a4d6927a57436676e41a8c8f401f**; parse-back == doc; circ=529 + comm=522 = filled=1051, refs уникальны; forbidden-token guard (case-insensitive) на выводе — OK. Применён во все 3 директории с absence-assert'ом, readback sha+parse verified.

**Датирование и тиражи:** юльчэ-форматы JU/ND с западным годом. YEAR_LINE_RE_KN привязан к началу строки (убивает ложные срабатывания на «Est. 2001» в мintage-значениях); диапазон 2001–2012. year-len counter {1:1049, 2:1, 0:1}: KM# 355 — голый «ND» без западного года → years='' (единственная запись без года); KM# 776 — две настоящих date-lines 2001 и 2007 → «2001, 2007» (единственный genuine multi-year). DATE_LOCKED regex (2 группы: год, токен; без mint-marker группы — census маркеров ноль). Чисковых тиражей ×41 → notes «Тираж N шт.» (r98-эвристика: единственный год + единственная date-line + числовой токен): KM# 158/159 (2,000), 160a (200), 202–212 серия (100–3,000), 220/221 (10,000), 428–439 EU Euro Commemoratives (3,000 ×12), 441/447 (5,000), 442/448 (2,000), 444 (2,000), 445/446 (5,000), 1194/1198/1199 (7,500), 1196.1 (401), 1196.2 (7,100). **Задокументированное исключение KM# 443** — две date-lines одного года 2008 (EM-тире + proof-тираж 5,000): единственный числовой токен сохранён как «Тираж 5 000 шт.»; это единственный multi-date-line чанк кроме KM# 776 (две EM-строки) и KM# 355 (без dls). KM# 471 «2002 (91)» → год 2002, юльчэ-скобка отброшена (единственная parenthetical date-line в всей секции — probe15/16 verified, скрытых числовых тиражей за «(NN)» нет). EM-тире ×874 → notes=''; без числового тиража ×136 (в т.ч. Est.-регионы ×113; оценочные тиражи proof-выпусков НЕ захватываются — конвенция r131/kiribati) → notes=''. mtype counter {numeric:41, EM:874, est_or_none:136} = 1051. Формат fmt_mintage: обычные пробелы, тысячи сгруппированы.

**Деномы (28 varieties):** CHON-семья (мужской род, всего 20): голый CHON ×3 → «чон»; 1/2 CHON ×12 → «½ чона» (знак ½ в ru; en сохраняет исходную форму «1/2 chon» — прецедент aruba); 2 CHON ×1 → «2 чона»; 5/10/50 CHON → «N чонов». WON-семья (женский род, всего 1031): голый WON ×359 → «вона»; 2 WON ×43 / 3 WON ×2 → «N воны»; 5+ WON → «N вон» (…60000 вон ×18). Счётчик деномов GREEN: CHON=20/WON=1031. Конвертер ru_denom/en_denom FRANC-only → CHON/WON-логика живёт в build script.

**Металлы (16 varieties, sum=1051):** Aluminum ×233 + 0.999 Aluminum ×1 → «алюминий»; Brass ×320 + 0.999 Brass ×1 → «латунь»; Copper ×3 → «медь»; Copper-Nickel ×21 → «медно-никелевый сплав (мельхиор)»; Silver ×13 + 0.900/0.925/0.999 Silver → «серебро»; Gold-ветки 0.900/0.916/0.999/0.9999 → «золото» (проба сохранена в metal_en — прецедент jersey r127/r128a/kiribati r131). **Биметалл — уточнение r84** (порт из get_chunks L82–87): KM# 477 «Bi-Metallic Silver center in Brass ring» → «биметалл: серебро в центре, латунь в кольце»; KM# 950 «0.999 Bi-Metallic 0.999 oz. Gold center in Silver ring» → после отсечения oz-токена «0.999 Bi-Metallic Gold center in Silver ring» → «биметалл: золото в центре, серебро в кольце». Вес KM# 950 = 31.11 g (единственное совпадение W_RE; многократных весов в срезе нет — scan ×0). oz.-токены ASW/AGW отсечены конвенцией r127.

**Артефакты и опечатки источника:** U+00C0 ×60 occurrences / 57 строк → repair «À »→«fl» (anked/ower/ying/ame/ute/ag/owers/oating/ight); U+00BF ×29 / 29 строк → особый случай ПЕРВЫМ: KM# 1141 L121719 «Ar¿ can elephants» → «Two African elephants» (hexdump-проверено; единообразный repair дал бы мусор «Arfican»), затем «¿ »→«fi» uniformly ×28 (le/gures/rst/ve/cation/sher). После ремонта артефактов не осталось (assert ×0). Опечатки источника сохранены фатально (верность источнику приоритетна): Bejing ×23 (Subject-линии KM# 1100/1107/1108/1112–1123/1178–1185), styilized ×3 + stylized ×1 (KM# 157/157a/298), scocer ×1 (KM# 894) + soccer ×2, staue ×1 (KM# 1093) vs statue ×5, Myogilsand/Myogilsang ×1 каждый (KM# 644/645), Johg-Il ×1 (KM# 290), Deng Zio Ping/Deng Xio Ping ×1 каждый, Anniversay ×1 vs Anniversary ×15, Lake PLacid ×1 vs Placid ×1, Tschaikowsky ×2, Uzgn ×1 (Subject «Uzgn Monument»), Rontgen ×2 + Roentgen ×1, Jabob van't Hoff ×1, «Worker's Party,60th Anniversary» (пропущен пробел), Pyeongyang ×177 vs «Pyeongyong» ×13, перекрёстные опечатки Humboldt (KM# 1196.1 Rev «Alexander von Humboldt» + legend «.Humoldt»; KM# 1196.2 Rev «Alexander von Humbolt» + legend «.Humboldt»), URSUS MARITIMUS (KM# 445) vs MAITIMUS (KM# 446), варианты Kim II Sung/Kim Il Sung/Il-Sung/Il-Seung.

**Note-токенов ×12 — исключены из записей** (прецедент Kenya r130/Jamaica r125), задокументированы в unstructured_notes: «Year of the Rabbit» (KM# 248); Prev.-перекрёстки ×9 (KM# 306 обрезанный «Note: Prev.»; KM# 308/313/330/331/332/336/337/338); Humboldt ×2 (KM# 1196.1 «Error spelling of ship's name», KM# 1196.2 «Ship's name corrected.»). Все Note-строки стоят в Edge/Legend-линиях до «Date Mintage» → инертны для парсинга региона; OBV/REV-regex останавливаются на Note:.

**REFORM COINAGE** (L122699–L122700, «100 (Old) Won = 1 (new) Won») — подсекция внутри чанка KM# 1177 после date-line; инертен для извлечения (нет годов/токенов), задокументирован в unstructured_notes.

**SPOT-пины (17 refs поле-за-полем):** KM# 183/355/443/471/477/950/428/439/445/446/1141/1170/1177/1196.1/1196.2/160a/776 — denom/metal/weight/diameter/subject/series/obv/rev/years/notes сверены с источником вручную (включая «Two African elephants» KM# 1141 после special-repair, «National flag, star above» KM# 1177 после À-repair, «Alexander von Humbolt» KM# 1196.2 verbatim).

**Recount GREEN:** live countries=152 entries=26982 filled=20569 (76.23%) errors=0; **изолированно (без внешнего great_britain.json) = 151/26932/20569** — дельта против post-r131 baseline (150/25881/19518) = **+1 страна / +1051 entries / +1051 filled**. en nominal=20883, en series=11943, en metal=20029. Regression: kiribati.json (sha c39cbd31…), kenya.json (sha e1532295…), kazakhstan.json (sha a60b2649…), jersey.json (sha bce2ccc1…), jordan.json (sha b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Внешняя работа (не наша, сохранена нетронутой):** france.json (modified), french_colonies.json (untracked, 30 entries/0 filled), germany.json (modified, 217 entries/202 filled), great_britain.json (untracked, 50 entries/0 filled, создан 2026-12-10 20:22 ПОСЛЕ r131 recount). Recount-гейт учитывает great_britain.json через изолированный census (+1/+50/+0); будущий batch-commit — только явные пути, никогда git add -A.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r132 НЕ коммитится, накапливается. Накоплено 9 стран: ivory_coast, jamaica, japan, jersey, jordan, kazakhstan (modified), kenya, kiribati, korea_north + STATUS.md (modified). KOREA-SOUTH будет 10-й → batch-commit из-за.

**Следующая секция SCOWC:** Round 133 KOREA-SOUTH (интро «The Republic of Korea» L123293).

## Completed This Round (round 131)

### ✅ Round 131: KIRIBATI — NEW-COUNTRY build из SCOWC 2001-Date text-layer (kiribati.json: 36 записей, circ=1 + comm=35)

**Тип раунда — NEW-COUNTRY:** kiribati.json отсутствовал во всех 3 директориях (подтверждено absence-assert'ом при apply). Протокол = r130 kenya: 12-key schema, indent=2, CRLF, NO trailing newline. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Границы секции (locked):** START = интро «The Republic of Kiribati (formerly the Gilbert Islands)…» L117259; END = интро КНДР «The Democratic Peoples Republic of Korea, situated in…» L117478 → контент секции завершается L117477. Монетный срез lines[117258:117477] = 219 строк; после NOISE_RE-фильтра — 216 (отфильтрованы 3: indd [L117345], PAGE-маркер «===== PAGE 798 =====» [L117346], смещённый колонтитул «KOREA-NORTH 797» [L117347]).

**Ловушка смещённого колонтитула (прецедент Jersey r128a / Kazakhstan r129 / Kenya r130):** колонтитул «KOREA-NORTH 797» (L117347) стоит ВНУТРИ секции Кирибати — за PAGE-маркером 798; контент за ним (KM# 58…57 — Christmas/ANZAC/Olympics-темы) принадлежит KIRIBATI, интро КНДР начинается только L117478. Границами секций служат интро-абзацы, а не колонтитулы/PAGE-маркеры.

**Структура секции:** интро (L117259–L117271: 30 коралловых атоллов и островов, площадь 332 sq. mi / 717 sq. km, население 64 200, столица Байрики на Тараве; Гилбертские острова + Ocean Island + Центральные/Южные Линейские острова + Феникс острова; Кэнтон и Эндербури оспариваются с США; натуральное хозяйство, экспорт копры и фосфатов в Австралию и Новую Зеландию; член Содружества; Президент — глава государства и правительства) + MONETARY SYSTEM «100 Cents = 1 Dollar» (L117272–L117273) + REPUBLIC / DECIMAL COINAGE (L117274–L117275). Легенд MINT MARKS нет, маркеров дворов в date-lines нет → mints=[] у всех записей.

**Марки (36, все уникальны):** порядок источника немонотонный по номерам KM: 40, 60, 62, 68, 78, 69, 70, 74, 75, 79, 54, 55, 58, 59, 61, 63, 65, 66, 71, 72, 73, 80, 83, 84, 85, 86, 87, 67, 76, 82, 53, 56, 64, 77, 52, 57 (первый mark KM# 40 L117277; последняя date-строка L117477). Подраздела PROOF SETS в секции нет.

**Классификация (правило r80: precious|Subject → comm):** circulating=1 {40}; commemorative=35. precious=35 — все монеты кроме KM# 40 Brass (Silver Plated Copper KM# 60 — is_precious=True через \bsilver\b в metal_en); themed=20: «London Olympics, 2012» ×2, «Holy Family» ×2, ANZAC Day ×3 (Trumpet/Rifle/Soldier), Rudolph ×2 («red-nose»/«red-nosed» — написание-вариант источника сохранён verbatim), Jingle Bells, Christmas Bells, Christmas Star, Ships and explorers, Elizabeth II 60th Anniversary of reign / 90th Birthday of Prince Philip, «2016 Olympics - Sailing», QE II Royal Visit, Sydney defeats Emden, Longest reigning Monarch, WWI - Gallipoli, Simpson & donkey. union=comm=35, circ=1 — order-пины GREEN.

**Датирование и тиражи:** простые AD-годы 2003–2015, у каждой монеты один год. Всего 36 date-lines (парсятся ТОЛЬКО после заголовка «Date Mintage» в каждом чанке): числовых тиражей ×6 (r98/r103-эвристика: единственный год + единственная date-line + числовой токен [2]; r77 mintage_note устарел для 3-группового DATE_LINE_RE) → notes: KM# 58/63 «Тираж 10 000 шт.» (2011, 10,000), KM# 53/56 «Тираж 1 500 шт.» (2005/2006, 1,500), KM# 52/57 «Тираж 500 шт.» (2005/2006, 500); EM-тире ×12 → notes=''; «Est. N» ×18 (оценочные тиражи) НЕ захватываются DATE_LINE_RE → notes='' (конвенция east_caribbean_states/r103: новая конвенция «оценка» не вводилась).

**Легенды и edge:** KM# 83 «Rev. Legend: Leaving for War 1914» — legend stop-token, НЕ извлекается в поле reverse (конвенция Jordan r128b NEXT_AFTER_OBV); год 1914 вне фильтра 2001–2018 и не в начале строки → ложного date-line нет. Edge: KM# 40 «Edge: Reeded» — не извлекается в отдельное поле (конвенция). Note-токенов нет (×0). Токены: Subject ×20, Obv ×23, Rev ×23, Edge ×1.

**Артефакты и опечатки источника:** U+00C0 ×2 — «MayÀ ower» → repair «À »→«fl» даёт «Mayflower, 1620» (Rev KM# 61, L117363); «RiÀ e» → «Rifle» (Subject KM# 73, L117397) — тот же паттерн, что Kenya r130/Jordan r128b; U+00BF ×0; ﬁ-лигатура (U+FB01) ×0. Артефакты лигатур с пробелом в интро: «Pacifi c» (L117261), «fi shing» (L117268) — только интро, на записи не влияют. Опечатка источника сохранена фатально: «Rev: Gorilla» (KM# 40) — аномален для Кирибати, но верность источнику приоритетна.

**Деномы (8 пинов):** 5 CENTS → «5 центов»/«5 cents»; DOLLAR bare ×4 → «доллар»/«dollar» (barbados/belize прецедент); 5/10/20/50/150/200 DOLLARS → «N долларов»/«N dollars» (род. мн.; barbados/belize прецедент). Счётчик деномов GREEN: {5 CENTS ×1, DOLLAR ×4, 5 DOLLARS ×5, 10 DOLLARS ×17, 20 DOLLARS ×3, 50 DOLLARS ×3, 150 DOLLARS ×1, 200 DOLLARS ×2}.

**Металлы (7 пинов):** Brass ×1 → «латунь»; Silver Plated Copper ×1 → «медь, плакированная серебром» (ветка конвертера benin/central_african_republic); 0.999 Gold ×10 + 0.585 Gold ×2 → «золото» (проба сохранена в metal_en — прецедент jersey r127/r128a); 0.925 Silver ×13 + 0.999 Silver ×1 + 0.500 Silver ×8 → «серебро». oz.-токены ASW/AGW отсечены конвенцией r127; appearance-квалификаторы после oz отсечены единообразно и задокументированы: «AGW 24K Gold Plated» (KM# 68), «with 24Kt gold plating» (KM# 78), «partially gilt with ruby» (KM# 74/79), «with gold plating and crystal» (KM# 76).

**SPOT-пины (10 refs поле-за-полем):** KM# 40/60/61/63/68/73/77/83/52/87 — denom/metal/weight/diameter/subject/obv/rev сверены с источником вручную (включая «Mayflower, 1620» KM# 61 после repair, «ANZAC Day - Rifle» KM# 73 после repair, «Rev: Gorilla» KM# 40 verbatim).

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=21891, sha256 **c39cbd31fa31abb735e7fe627af25af88082d26e32370679b4c06d9f0e489aa0**; parse-back == doc; circ=1 + comm=35 = filled=36, refs уникальны; forbidden-token guard (case-insensitive) на выводе — OK. Применён во все 3 директории с absence-assert'ом (kiribati.json не существовал нигде), readback sha+parse verified.

**Recount GREEN:** live countries=150 entries=25881 filled=19518 (75.41%) errors=0; дельта против post-r130 baseline (149/25845/19482) = **+1 страна / +36 entries / +36 filled**. en nominal=19832 (+36), en series=11800 (+20 — 20 themed-записей с series_en), en metal=18978 (+36). Regression: kenya.json (sha e1532295…), kazakhstan.json (sha a60b2649…), jersey.json (sha bce2ccc1…), jordan.json (sha b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r131 НЕ коммитится, накапливается. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующая секция SCOWC:** Round 132 KOREA-NORTH (интро «The Democratic Peoples Republic of Korea, situated in» L117478).

## Completed This Round (round 130)

### ✅ Round 130: KENYA — NEW-COUNTRY build из SCOWC 2001-Date text-layer (kenya.json: 16 записей, circ=4 + comm=12)

**Тип раунда — NEW-COUNTRY:** kenya.json отсутствовал во всех 3 директориях (подтверждено glob-поиском до build и absence-assert'ом при apply). Протокол = r128b jordan: 12-key schema, indent=2, CRLF, NO trailing newline (формат сверен byte-уровнем с jordan.json и japan.json). Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Границы секции (locked):** START = интро «The Republic of Kenya, located on the east coast of Central Africa…» L117127; END = интро Кирибати «The Republic of Kiribati (formerly the Gilbert Islands)…» L117259 → контент секции завершается L117258. Монетный срез lines[117126:117258] = 132 строк; после NOISE_RE-фильтра — 129 (отфильтрованы 3: indd [L117219], PAGE-маркер «===== PAGE 797 =====» [L117220], колонтитул «796 KENYA» [L117221]).

**Ловушка смещённого колонтитула (прецедент Jersey r127 / Kazakhstan r129):** колонтитул «796 KENYA» (L117221) стоит ПОСЛЕ PAGE-маркера «===== PAGE 797 =====» (L117220), т.е. на странице, контент которой ещё принадлежит KENYA (KM# 33/44/44a/44b/38/43). Границами секций служат интро-абзацы, а не колонтитулы/PAGE-маркеры — тот же дефект семьи, что у Jersey/Kazakhstan.

**Структура секции:** интро (L117127–L117134: площадь 224 961 sq. mi / 582 650 sq. km, население 20,1 млн, столица Найроби; экспорт — кофе, чай, нефтепродукты; независимость 11 дек. 1963, республика с 1964) + MONETARY SYSTEM «100 Cents = 1 Shilling» (L117135–L117136) + REPUBLIC / STANDARD COINAGE (L117137–L117138). Легенд MINT MARKS нет, маркеров дворов в date-lines нет → mints=[] у всех 16 записей.

**Марки (16, все уникальны):** порядок источника немонотонный по номерам KM: 39, 40, 41, 34, 37.1, 37.2, 35.1, 35.2, 36.1, 36.2, 33, 44, 44a, 44b, 38, 43 (первый mark KM# 39 L117139; последняя date-строка L117258). Суб-нумерованные refs (37.1/37.2, 35.1/35.2, 36.1/36.2, 44a/44b) — легитимные варианты каталога, обработаны STRICT_KM_RE. Подраздела PROOF SETS в секции нет.

**Классификация (правило r80: precious|Subject → comm):** circulating=4 {37.2, 35.2, 36.2, 33}; commemorative=12 {39, 40, 41, 34, 37.1, 35.1, 36.1, 44, 44a, 44b, 38, 43}. precious=5: KM# 44 «Nickel-Brass gold plated» (is_precious=True через \bgold\b в metal_en), KM# 44a/38 «0.925 Silver», KM# 44b «0.999 Gold», KM# 43 «0.9167 Gold». themed=8: Subject «First President» ×7 (KM# 39/40/41/34/37.1/35.1/36.1) + «40th Anniversary Independence» ×1 (KM# 38). union=comm=12, circ=4 — order-пины GREEN.

**Датирование:** простые AD-годы (2005/2009/2010/2013), ND-формат «ND(2003)» у KM# 33, диапазон «1963-2003» у KM# 38/43 (юбилейные монеты — период независимости). Year-filter расширен до 1960–2018 (захват 1963; Jordan-диапазон 2001–2018 отбросил бы его). format_years([1963,2003]) → «1963, 2003» (нецепная тройка/пара — comma-join); KM# 34 = «2005, 2009, 2010». Всего 22 date-lines, все тиражи — эм-тире (EM) → notes='' у всех 16 записей.

**Отсечение ложного date-line:** «2003.» на L117228 — продолжение Note-текста KM# 33 («Issued December 11, 2003.»), а не date-line. Решение: date-lines парсятся ТОЛЬКО после заголовка «Date Mintage» в каждом чанке (per-chunk parsing). Ложный токен отсечён полностью.

**Токены и извлечение:** Subject ×8, Obv ×16, Rev ×16, Edge ×8, Note ×7, Lettering ×1. Note-токены ×7 исключены из записей (прецедент Jamaica r125 / Jordan r128b), задокументированы в unstructured_notes: «Initially a planned issue, abandoned prior to release for circulation» (KM# 39/40), «Larger numeral and smaller shield» (KM# 37.2), «Larger value and smaller shield» (KM# 35.2), «Larger value and smaller shield than 36.1» (KM# 36.2), «Issued December 11, 2003» (KM# 33), «Set in lucite block» (KM# 44). KM# 37.1/35.1/36.1 имеют «Obv. Legend: REPUBLIC OF KENYA» — легенда НЕ захвачена в obverse (stop-token по конвенции Jordan NEXT_AFTER_OBV). Edge Lettering KM# 33 «40 YEARS OF INDEPENDENCE» (L117226–L117227) — не извлекается в отдельное поле (конвенция: документируется здесь).

**Артефакты и опечатки источника:** U+00C0 ×3 (L117233/117238/117244, «Map and À ag» → repair «À »→«fl» даёт «Map and flag», Rev KM# 44/44a/44b — тот же паттерн, что Jordan r128b «À ag»→«flag»); U+00BF ×0; ﬁ-лигатура (U+FB01) ×0. Опечатки источника сохранены фатально: «Mwee Jomo Kenyatta» (KM# 41 Rev, вместо «Mzee»); «Kenyata» (KM# 34 Rev, вместо «Kenyatta»).

**Деномы (11 пина):** 5/10/50 CENTS → «N центов»/«N cents» (род. мн.); SHILLING → «шиллинг»/«shilling» (ед. ч.); 5/10/20/40/50/1000/5000 SHILLINGS → «N шиллингов»/«N shillings» (род. мн.). Счётчик деномов GREEN: {5 CENTS ×1, 10 CENTS ×1, 50 CENTS ×1, SHILLING ×1, 5 SH ×2, 10 SH ×2, 20 SH ×2, 40 SH ×1, 50 SH ×3, 1000 SH ×1, 5000 SH ×1}.

**Металлы (9 пинов):** Copper Clad Steel ×2 (KM# 39/40 — в источнике НЕТ weight/diameter → пустые строки) → «сталь, плакированная медью» (egypt/jordan); Nickel Plated Steel ×2 (41/34) → «никелированная сталь»; Bi-Metallic Aluminum-Bronze center in Copper-Nickel ring ×4 (37.1/37.2/36.1/36.2) → «биметалл: алюминиевая бронза в центре, медно-никелевый сплав (мельхиор) в кольце»; Bi-Metallic Copper-Nickel center in Aluminum-Bronze ring ×2 (35.1/35.2) → «биметалл: …в центре, алюминиевая бронза в кольце»; Bi-Metallic Copper-Nickel center in Nickel-Brass ring ×1 (33) → «…никелевая латунь в кольце»; **Nickel-Brass gold plated ×1 (KM# 44) → кастомный пин «никелевая латунь, позолоченная»** — конвертер ru_metal даёт «золото» через генерическую ветку «gold in core» (неверно для золочёного базового металла); override проверен по metal_en='Nickel-Brass gold plated'; is_precious=True → comm; 0.925 Silver ×2 → «серебро»; 0.999 Gold ×1, 0.9167 Gold ×1 → «золото» (проба сохранена в metal_en — прецедент jersey r127/r128a). oz.-токены ASW/AGW отсечены конвенцией r127.

**SPOT-пины (10 refs поле-за-полем):** KM# 39/41/34/37.1/44/44a/44b/38/43/33 — denom/metal/weight/diameter/subject/obv/rev сверены с источником вручную (включая «Bust of Mwee Jomo Kenyatta left» KM# 41, «Map and flag» KM# 44/44a/44b после repair, «Bust of President H. E. Mwai Kibaki facing» KM# 38).

**Сериализация/применение:** json.dumps indent=2, ensure_ascii=False → CRLF replace, без trailing newline (assert'ы на каждый инвариант); bytes=15463, sha256 **e153229573b57b3e73d56eb681bdd6be867a2606874a6d0adad98c2c5eed8ad9**; parse-back == doc; circ=4 + comm=12 = filled=16, refs уникальны; forbidden-token guard (case-insensitive) на выводе — OK. Применён во все 3 директории с absence-assert'ом (kenya.json не существовал нигде), readback sha+parse verified.

**Recount GREEN:** live countries=149 entries=25845 filled=19482 (75.38%) errors=0; дельта против post-r129 baseline (148/25829/19466) = **+1 страна / +16 entries / +16 filled**. en nominal=19796 (+16), en series=11780 (+8 — 8 themed-записей с series_en), en metal=18942 (+16). Regression: kazakhstan.json (sha a60b2649…), jersey.json (sha bce2ccc1…), jordan.json (sha b422d60c…) — shas неизменны. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r130 НЕ коммитится, накапливается. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующая секция SCOWC:** Round 131 KIRIBATI (интро «The Republic of Kiribati (formerly the Gilbert Islands)» L117259).

## Completed This Round (round 129)

### ✅ Round 129: KAZAKHSTAN — audit/аддитивный merge закоммиченного r16-файла kazakhstan.json (+7 пропущенных марок → 314 записей)

**Тип раунда — AUDIT/MERGE (переквалификация):** kazakhstan.json уже существовал и был закоммичен (r16: «greatbritain 573, kazakhstan 307»), git-clean, slim 8-key schema (nominal/nominal_en/years/mints/metal/metal_en/catalog_numbers/notes — без weight/diameter/obverse/reverse, в отличие от 12-key jordan.json). Новые записи приведены к существующему slim-schema. Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

**Границы секции (locked):** интро «The Republic of Kazakhstan» L115122; END = интро Кении «The Republic of Kenya» L117127 → контент завершается L117126 (последняя date-строка «2010 —————3,000», 5 эм-тире). Срез = 2005 строк; noise=48 (indd×16 + PAGE×16 + headers×16); marks=315. MONETARY SYSTEM «100 Tyin = 1 Tenge» L115133–L115134; первый mark KM# 23 TENGE L115138.

**Diff-probe (v2, нормализованный):** файл хранит refs вида «KM# N» (с префиксом), source-extraction даёт голое N — v1 сравнивал полные строки с голыми номерами → все ~250 refs ложно «missing» (баг нормализации формата). v2 нормализует обе стороны: **в источнике, нет в файле = ровно 7** (KM# 154/155/156/157/158/203/204); **в файле, нет в источнике = 0**. Структура файла до merge: circ=7 + comm=300 = 307; два keyset (×201 с series/series_en, ×106 без); multi-ref записей нет; дублей внутри файла нет.

**Первопричина — boundary-дефект r16:** r16 строил по PDF-страницам range(780, 796) — исключил PDF-страницу 796, чей running-заголовок «KENYA 795» (L117082) смещён относительно контента (ловушка смещённого колонтитула, та же семья дефектов, что Jersey r127). Страница 796 содержит последние 7 марок KAZAKHSTAN: L117083–L117126. Все 7 — «Irbis — Snow Leopard» bullion из подразделов SILVER/GOLD BULLION COINAGE: KM# 158 (10 TENGE, 311.05 g, 0.999 Silver, 2009/2010/2016), KM# 157 (10 TENGE, 3.11 g, 0.999 Gold, 2009—2010), KM# 156 (20 TENGE, 7.78 g, 0.999 Gold, 2009), KM# 155 (50 TENGE, 15.55 g, 0.999 Gold, 2009), KM# 154 (100 TENGE, 31.11 g, 0.999 Gold, 2009/2014), KM# 204 (100 TENGE, 155.50 g, 0.999 Gold, 2010), KM# 203 (200 TENGE, 62.20 g, 0.999 Gold, 2010).

**Merge (_r129_merge.py v2, аддитивный):** функции r16 извлечены VERBATIM через ast из _r16_build.py (гарантия конвенции без copy-drift). 7 записей добавлены в конец commemorative (порядок источника: после KM# 159). Key order = шаблон committed no-series записей [nominal, nominal_en, years, mints, metal, metal_en, catalog_numbers, notes]. notes='' у всех — date-строки вида «2009 —————550» (год + run эм-тире + число) не матчат mintage-regex r16 (требует число сразу после года) → консистентно с committed KM# 159/160/161 (та же форма «-----N»).

**Конвенция-находка — purity-ветка ru_metal мертва:** r16 применяет regex ^(0\.\d+)\s+(Silver|Gold|Platinum)$ к lowercased входу → альтернативы с заглавных букв никогда не матчатся → ветка пробы недостижима. Ground truth (ast-извлечённые функции + committed-файл): «0.999 Silver»→«серебро», «0.999 Gold»→«золото»; в файле лишь 6 различимых ru-металлов (биметалл, золото, медно-никелевый сплав (мельхиор), медно-никель-цинковый сплав, никелевая латунь, серебро) — ни одного с пробой. v1-пины ожидали «серебро (0.999 проба)» → assert-провал вскрыл расхождение; v2-пины исправлены на ground truth. format_years сверен: [2009,2010]→«2009—2010» (em-dash U+2014), [2009,2010,2016]→«2009, 2010, 2016», [2009,2014]→«2009, 2014».

**Пины (7/7 поле-за-полем):** независимые литералы сверены с ast-извлечённым выводом r16 + конвенциями committed-файла: nominal («N тенге» / «N tenge» — латиница в nominal_en; v2 также поймала собственную опечатку в пинах: у KM# 154/204/203 nominal_en был написан кириллицей), years, metal/metal_en, catalog_numbers, notes='', mints=[], отсутствие series (bullion-чанки без Subject-токена — assert'ом).

**Аддитивное доказательство:** strip-merge реконструкция (comm[:300] + старый unstructured_notes) воспроизводит исходный sha **10386f5150d53c2e999b597dafeae1f6a412b7eb87cdf55f68ac53f81678e393** byte-exact → нулевое изменение существующего контента, байт-формат идентичен (indent=1, ensure_ascii=False, CRLF). Уникальность refs: 314 unique из 314.

**Аномалии источника (задокументированы в CORRECTION-параграфе, добавлен в unstructured_notes):** (1) дубль KM# 245 — две различные законные монеты с одним ref: L115823 (100 TENGE, 1.24 g, 0.999 Gold, тираж 8,000, Subject «Asian Winter Games in Astana and Almaty») vs L117020 (5000 TENGE, 1000.00 g, 0.925 Silver, тираж 225, Subject «Asian Winter games...» — строчная 'g' в источнике). Правило r16 «keep first» → файл содержит первый вариант; второй не добавлен (иначе дубль каталожного номера). Единственный дубль во всей секции (315 марок, 314 уникальных). (2) KM# 246 отсутствует и в дампе, и в файле — пробел нумерации самого каталога; KM# 247 присутствует. (3) метка «стр. 779–7940785» в sources — артефакт printed_label r16: regex \s+(\d+) захватил номер страницы «794», слитно со служебными цифрами «0785» indd-строки на PDF-странице 795; sources не изменены (committed-данные).

**Сериализация/применение:** формула r16: indent=1, ensure_ascii=False, trailing \n, CRLF. Файл: 95420→**99288 bytes**, sha256 **a60b26498de90aa7a64f22282aae061a03aad2c8d0f5d3faccee1438aa2cfa16**, CRLF=3556 bareLF=0; circ=7 + comm=307 = **filled=314**; precious (regex \b(silver|gold)\b в metal_en) 205→**212**. Применён во все 3 директории (src Resources\references — единственный git-tracked; bin-директории untracked), readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует в CORRECTION-прозе (case-insensitive assert).

**Recount GREEN:** live countries=148 entries=25829 filled=19466 (75.36%) errors=0; дельта против post-r128b baseline (148/25822/19459) = **+0 стран / +7 entries / +7 filled** (merge в уже насчитанную страну — kazakhstan.json входил в 148). en nominal=19780 (+7), series=11772 (+0 — у новых записей нет series), metal=18926 (+7). jersey.json (sha bce2ccc1…) и jordan.json (sha b422d60c…) regression OK. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r129 НЕ коммитится, накапливается. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующая секция SCOWC:** Round 130 KENYA (интро «The Republic of Kenya» L117127 — граница верифицирована assert'ом merge-скрипта: lines[117126].startswith('The Republic of Kenya')).

## Completed This Round (round 128)

### ✅ Round 128: JORDAN — NEW country file jordan.json из SCOWC 2001-Date (секция L114949–L115121): 19 записей (circulating=5 + commemorative=14) + r128a JERSEY boundary-fix merge (+35 marks → jersey.json = 172 записей)

**Тип раунда — TWO-PART:** (a) r128a — аддитивный merge-фикс дефекта границы JERSEY в уже построенном jersey.json; (b) r128b — NEW-COUNTRY BUILD jordan.json (файл отсутствовал во всех трёх директориях → build-протокол с pre-check «файл не существует», assert absence перед записью). Источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt.

#### r128a — JERSEY boundary defect + additive merge (фикс)

**Дефект:** r127 закрыл секцию JERSEY по running-заголовку «JORDAN 777» (L114739), но колонтитулы в дампе смещены относительно контента — истинная граница секции определяется интро-абзацами. Jersey фактически продолжается до L114948; 35 continuation-марок KM# на L114740–L114931 были пропущены r127.

**Фикс (_r128a_merge.py, аддитивный):** 35 марок смержены в uncommitted jersey.json с нулевым пересечением с существующими 137 refs: 5 POUNDS ×12 (KM# 208/211/211a/212/212a/213/213a/214/214a/215/216/217), 10 POUNDS ×5 (143/154/159/161/192), 25 POUNDS ×17 (112/114/116/118/120/151/125/152/153/155/156/157/158/162/196/209/210), 50 POUNDS ×1 (122). Dry-run GREEN → apply OK: новый sha **bce2ccc1e643f2e6746ae42618e547ebe996f089ede8ad7da7bb8a6d1dab2a1e**, 93012 bytes, применён в 3 директории, readback sha+parse verified.

**Итог jersey.json:** circulating=12 + commemorative=160 = **filled=172**; precious=110 (+29 к r127), themed=147 (+30), notes=39 (+8: KM# 143/112/114/116/118/120/125/122). Аномалия источника KM# 214a «0.925 Copper-Nickel» сохранена фатально. Диапазон sources исправлен на L113850–L114948; CORRECTION-параграф добавлен в unstructured_notes и заменяет устаревшие r127-утверждения о границах (r127-секция ниже оставлена как есть — история не переписывается).

**Таблицы наборов:** PIEDFORT (P3/P4) и MINT SETS (MS7 «Jersey KM#126, Guernsey KM#155, Alderney KM#43») — только документирование, записи не извлекаются (прецедент Jamaica r125).

**NOISE_RE bug-find:** при разведке Jordan обнаружен дефект regex-фильтра noise (пропущены `|`-разделители между альтернативами → склейка в одну гигантскую альтернативу). Исправленный regex перепроверен: continuation-срез Jersey L114740–L114931 содержит **0 noise-строк** (merge r128a sound), Jordan-срез — ровно 6.

**Recount после r128a GREEN:** live 147/25803/19440; census без jersey.json точно воспроизводит post-japan baseline **146/25631/19268** → аддитивный сдвиг +1/+172/+172 доказан.

#### r128b — JORDAN NEW-COUNTRY BUILD

**Границы секции (locked):** интро «The Hashemite Kingdom of Jordan» L114949; END = интро Казахстана «The Republic of Kazakhstan (formerly Kazakhstan S.S.R.)» L115122 → контент секции завершается L115121. Монетный срез lines[114960:115121] = 161 строк; NOISE удалил ровно 6 (indd ×2 L114969/L115095, «===== PAGE 779/780 =====» L114970/L115096, колонтитулы «778 JORDAN» L114971 и «KAZAKHSTAN 779» L115097) → kept=155.

**КЛЮЧЕВАЯ ОСОБЕННОСТЬ — смещение колонтитулов (прецедент r128a):** «KAZAKHSTAN 779» (L115097) стоит на странице, контент которой ещё принадлежит Jordan (KM# 91/96/85); границами секций служат интро-абзацы, а не колонтитулы.

**Структура:** интро L114949–L114953 (площадь 37 738 sq. mi / 91 880 sq. km, население 3,5 млн, столица Амман; экспорт — фосфаты, томаты, апельсины) + RULER «Abdullah Ibn Al-Hussein, 1999-» L114954–L114955 + MONETARY SYSTEM «100 Piastres = 1 Dinar» L114956–L114957 + KINGDOM/DECIMAL COINAGE L114958–L114959. Легенды MINT MARKS нет, маркеров дворов в date-lines нет → mints=[] у всех записей (политика discard-unverified-data).

**Marks=19 в порядке источника (≠ numeric, неллинейный):** 78.1, 73, 74, 83, 79 | 75, 86, 92, 94, 84, 88, 90, 93, 95, 87, 89, 91, 96, 85. Первый mark KM# 78.1 QIRSH (Piastre) L114961; REF_ORDER literal сверен assert'ом с извлечением.

**Покрытие/классификация:** 19/19 marks → 19 записей. Locked-правило r80/r84/r109/r122 (precious|themed → comm): circulating=5 — KM# 78.1/73/74/83/79 (базметаллы без Subject); commemorative=14 = precious=10 (серебро ×6, золото ×4) + 4 тематических базметалла (KM# 75 Brass, 86/92/94 Bronze); все precious также тематические → union=comm=14, themed=14.

**Номиналы (11 различимых):** QIRSH (Piastre)→«кирш (пиастр)»/«qirsh (piastre)» (прецедент скобочных деномов canada «1 доллар (Луи)»/ecuador «центаво (Un)»); 5/10 PIASTRES→«N пиастров»/«N piastres» (прецедент egypt); 1/4, 1/2 DINAR→«1/4, 1/2 динара»/«1/4, 1/2 dinar» (прецедент libya); 3 DINARS→«3 динара»/«3 dinars» (род. ед. для 2–4; ср. libya «1/4 динара»); 5/10/20/50/60 DINARS→«N динаров»/«N dinars» (прецедент iraq). Дистрибуция: QIRSH ×1, 5 PIASTRES ×1, 10 PIASTRES ×1, 1/4 DINAR ×1, 1/2 DINAR ×1, 3 DINARS ×1, 5 DINARS ×3, 10 DINARS ×5, 20 DINARS ×1, 50 DINARS ×3, 60 DINARS ×1.

**Металлы (10 различимых, проба сохранена в metal_en — прецедент jersey r127/r128a):** Copper Plated Steel→«сталь, плакированная медью» ×1 (прецедент egypt); Nickel Plated Steel→«никелированная сталь» ×2 (прецедент egypt); Nickel-Brass→«никелевая латунь» ×1 (прецедент libya); Bi-Metallic Copper-Nickel center in Brass ring ×1 (KM# 79)→«биметалл: медно-никелевый сплав (мельхиор) в центре, латунь в кольце», metal_en дословно (прецедент djibouti KM# 42); Brass→«латунь» ×1; Bronze→«бронза» ×3; 0.999 Silver→«серебро» ×6; 0.999 Gold ×2, 0.9999 Gold ×1, 0.917 Gold ×1→«золото». oz.-токены ASW/AGW отсечены конвенцией r127 (split по \s+\d oz.).

**Датирование AH/AD (прецедент egypt r86):** JORDAN_YEAR_RE расширяет YEAR_RE опциональным префиксом «AH<3-4 цифр><дефис|//|/>». Форматы: «AH1430-2009» (дефис) ×27, «AH1423//2002» (двойной слэш — НОВЫЙ вариант; у egypt был одиночный слэш «AH1429/2008») ×1 (KM# 75), plain AD («2014», «2016») ×10. Хиджра-год отброшен как не-AD (конвенция r86). Всего 38 date-lines: EM-тиражи ×31 (включая свёрнутые runs «————» ×5: L114982/L114995/L115006/L115016 — все «AH1436-2015» оборотных монет, и L115046 «2016» KM# 94), numeric-тиражи ×7. Est-токенов в секции НЕТ. Годы 2002–2016; KM# 78.1 = «2009, 2011, 2013» (нецепная тройка AH1430/1432/1434); KM# 73/74/83/79 — цепные перечисления AD-годов по формату format_years.

**Тиражи/notes (конвенция Jamaica r125 — только тиражи):** notes=7: KM# 75 «Тираж 2 000 шт.», KM# 84/85 «Тираж 250 шт.», KM# 86/87 «Тираж 500 шт.», KM# 88 «Тираж 2 250 шт.», KM# 89 «Тираж 1 750 шт.». Правило: ровно один год + одна date-строка с numeric тиражом > 0 → fmt_mintage; EM (свёрнутые runs) → пусто.

**Note-токены исключены из записей (прецедент Jamaica r125), задокументированы в unstructured_notes:** ×4 «Note: Not yet released to circulation» (L114983 KM# 73, L114996 KM# 74, L115007 KM# 83, L115017 KM# 79 — оборотные монеты не выпущены в обращение) и ×1 «Note: Only 500 sold to collectors. Rest were taken by Amman municipality as official gifts» (L115025–L115026, KM# 75; перенос «Am-\nman» обработан clean(), артефакт «as of¿ cial» → «as official»). Тираж KM# 75 в таблице = 2 000 (примечание уточняет: только 500 проданы коллекционерам).

**Таблица PROOF SETS (L115118–L115121):** PS14 2006 (2) 250 «KM#84-85» — 3,500; PS15 2008 (2) «KM#86-87» — 425. Не извлекается как записи по конвенции (прецедент Jamaica r125: таблицы наборов — только документирование); refs «KM#84-85»/«KM#86-87» без пробела после «KM#» не совпадают со STRICT_KM_RE → ложных чанков нет.

**Артефакты текстового слоя:** U+00C0 ×3 («À ag»→«flag», Rev KM# 94/95/96), U+00BF ×1 (L115026 «as of¿ cial gifts» — в Note-строке, вне извлечения); ﬁ-лигатура (U+FB01) ×1 в заголовке PROOF SETS (L115119 «Identiﬁ cation») — inert. Опечатки источника сохранены фатально: «charcater» (Rev KM# 90/91 «Crown above denomination in charcater»); «Ruler: Abdullah» без «II» у KM# 86/92/94/85 (Ruler не извлекается — на данные не влияет).

**Верификация (все asserts зелёные):** build _r128b_build.py — bounds-guards (3 assert'а), noise=6 с точными позициями, marks=19 REF_ORDER, artifact-census (U+00C0=3/U+00BF=1/U+FB01=1), token-census (Subject ×14, Note ×5), date-census (38/AH-dash 27/AH-double-slash 1/plain 10/em 31/collapsed 5/numeric 7), denoms 11/11 + metals 10/10 converter-verified (ru_metal/en_metal), precious=10/themed=14/comm=14/circ=5, YEARS pins 19/19, notes=7, SPOT 7 refs (KM# 78.1/75/79/83/84/94/96 — полные поля включая dls), parse-back round-trip. Полный field-dump всех 19 записей визуально сверен с источником. Dry-run GREEN; apply GREEN.

**Сериализация/применение:** NEW-country формула: indent=2, ensure_ascii=False, CRLF, БЕЗ trailing newline (assert в build). Итоговый файл **17387 bytes, sha256 b422d60ccbbd985103966e01b08df21a90e2620526092e45a3c8eb80566f9b98**, применён во все 3 директории (src Resources\references — единственный git-tracked; bin-директории untracked), readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует (case-insensitive assert).

**Recount GREEN (аддитивность доказана):** live countries=148 entries=25822 filled=19459 (75.36%) errors=0; en nominal=19773 (+19), series=11772 (+14 = 14 тем), metal=18919 (+19). Census БЕЗ jordan.json точно воспроизводит post-r128a baseline **147/25803/19440** → чисто аддитивный сдвиг +1/+19/+19, прочие файлы не тронуты; jersey.json regression sha unchanged (r128a состояние нетронуто). Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r128a+r128b НЕ коммитятся, накапливаются. jordan.json — новый untracked файл; jersey.json — modified (uncommitted). Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующие секции SCOWC:** Round 129 KAZAKHSTAN (интро «The Republic of Kazakhstan (formerly Kazakhstan S.S.R.)» L115122; MONETARY SYSTEM «100 Tyin = 1 Tenge» L115133–L115134; первый mark **KM# 23 TENGE на L115138** — Nickel-Brass, 1.60 g, 15 mm; в источнике уже виден артефакт «Value À anked by designs» (L115140) → repair() нужен), затем KENYA (~L117082, не верифицировано).

## Completed This Round (round 127)

### ✅ Round 127: JERSEY — NEW country file jersey.json из SCOWC 2001-Date (секция L113850–L114738): 137 записей (circulating=12 + commemorative=125)

**Тип раунда — NEW-COUNTRY BUILD** (jersey.json отсутствовал во всех трёх директориях → build-протокол с pre-check «файл не существует», не merge; источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt).

**Границы секции (locked):** интро «The Bailiwick of Jersey» L113850 + 137 монетные записи KM# L113873–L114736. Срез lines[113849:114738] = 889 строк; NOISE удалил 14 строк (5 indd-маркеров, 5 «===== PAGE =====», 4 колонтитулов JERSEY) → kept=875. END = заголовок JORDAN L114739. Marks=137 уникальных KM# в порядке источника (неллинейный: KM# 103–108, 123/123a, 148–150a, 101, 160, 173, 102, 111–141a, 124–141a, 127–129a, 164, 142–145a, 163–191, 193.x, 194, 146, 147, 195–207). Пропуск KM# 109–122 в источнике — задокументировано фатально.

**Покрытие/классификация:** 137/137 marks → 137 записей. Locked-правило r80/r84/r109/r122 (precious|themed → comm): circulating=12 — KM# 103/104 (Copper Plated Steel), 105–108 (Copper-Nickel), 101 (Nickel-Brass), 102 (Bi-Metallic), 121 (Copper-Nickel), 124 (Copper-Nickel), 132/134 (Copper-Nickel) — базметаллы без Subject; commemorative=125 = 81 драгметаллов + 44 тематических базметаллов. Themed=117 (Subject-токены). Precious=81 ✓.

**Поле series (механизм r122/r124):** в Jersey нет токенов Series: — только Subject: (117 записей). Темы: Coronation 50th Anniversary, Princess Diana, Queen Mother, Golden Jubilee, Duke of Wellington, Trafalgar 200th, Sir Francis Drake, Sovereign of the Seas, HMS Victory, WWII Liberation, Crimean War, Steam Locomotive, RAF/Battle of Britain, End of WWI, Henry VIII, British Battles series, Wedding Anniversary, Queen's 80th Birthday, Charles Robert Darwin, Bobby Moore, Florence Nightingale, Victoria Cross и другие.

**Номиналы (9 различимых, прецеденты guernsey/alderney):** PENNY→«1 пенни»/«1 penny», 2 PENCE→«2 пенса»/«2 pence», 5/10/20/50 PENCE→«N пенсов»/«N pence», POUND→«1 фунт»/«1 pound», 2 POUNDS→«2 фунта»/«2 pounds», 5 POUNDS→«5 фунтов»/«5 pounds». Дистрибуция: PENNY ×1, 2 PENCE ×1, 5 PENCE ×1, 10 PENCE ×1, 20 PENCE ×1, 50 PENCE ×9, POUND ×3, 2 POUNDS ×1, 5 POUNDS ×117.

**Металлы (11 различимых, проба сохранена в metal_en — прецедент alderney/guernsey):** «0.925 Silver»→«серебро» ×66; Copper-Nickel→«медно-никелевый сплав (мельхиор)» ×51; «0.9166 Gold»→«золото» ×6; «0.9167 Gold»→«золото» ×4; «0.916 Gold»→«золото» ×2; «0.999 Gold»→«золото» ×2; Copper Plated Steel→«сталь, плакированная медью» ×2; Bi-Metallic Copper-Nickel center in Nickel-Brass ring→биметалл по шаблону r77 ×1; Brass→«латунь» ×1 (KM# 182a); Nickel-Brass→«никелевая латунь» ×1; Silver→«серебро» ×1 (KM# 194 — bare, без веса/диаметра). Precious=81 ✓. Частичная позолота (KM# 142a/147 «partially gilt») отсечена oz-сплитом → metal_en='0.925 Silver' (прецедент Alderney).

**Артефакты текстового слоя (фиксы раунда):** À+пробел→«fl» ×6 («A agship»→«flagship», «A ight»→«flight»); ¿+пробел→«fi» ×7 («? ve»→«five», «Paci? c»→«Pacific», «Spit? re»→«Spitfire»). U+01C0 отсутствует. Hygiene-guard: ноль артефактов во всех полях.

**Lookahead'и и исключения:** NEXT_AFTER_OBV += «Obv. Legend:» ×3 (KM# 113/142/142a) и «Rev. Legend:» ×3 (KM# 113a/113b); NEXT_AFTER_REV += «Rev. Legend:». «Edge Lettering: CAESAREA INSULA» ×2 (KM# 101/102) — в поля не попадает. «Note: D-Day» (L114239, KM# 124) — встроен в Edge-текст, исключён по конвенции Jamaica r125.

**Dates/тиражи/notes:** bare-year строки (без ND/restrike); 170 date-строк; годы 2002–2013; est-токены ×19 (подавлены по домашнему правилу — прецеденты Alderney r29/Guernsey r30/east_caribbean r103/Jamaica r125); свёрнутые em-dash строки ×88 (mintage=EM → notes пустые). Notes=31: single year + single dl + not est + numeric > 0 → «Тираж N шт.».

**Верификация:** probe _r127_probe_scan3.py — bounds/marks/token-census/date-census/artifact-census/preview-extraction (137 chunks, 0 leaks); anomaly-верификация (_r127_anomaly_check.py) — KM# 107/127/130/147/160/164/182a/194 сверены с источником, все пустые поля фатальны. Build _r127_build.py — DENOM 9/9, METAL 11/11 + precious 81, SPOT 9 refs, circ=12/comm=125/themed=117/notes=31, parse-back round-trip. Dry-run GREEN; apply GREEN.

**Сериализация/применение:** NEW-country формула: indent=2, ensure_ascii=False, CRLF, БЕЗ trailing newline. Итоговый файл **73743 bytes, sha256 1f1ed67fb432c0fa3282c916def8ad27a08b25ae76adec9914ee85318d62423c**, применён во все 3 директории, readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует.

**Recount GREEN:** live countries=147 entries=25768 filled=19405 (75.31%) errors=0; census БЕЗ jersey.json точно воспроизводит baseline 146/25631/19268 → чисто аддитивный сдвиг +1/+137/+137. Smoke-gate НЕ запускался по директиве (2026-12-10).

**Batch-commit директива:** r127 НЕ коммитится, накапливается. jersey.json — новый untracked файл. Внешняя France-работа сохранена нетронутой.

**Следующие секции SCOWC:** Round 128 JORDAN (заголовок L114739), далее KAZAKHSTAN (L115097) и KENYA (L117082).

## Completed This Round (round 126)

### ✅ Round 126: JAPAN — NEW country file japan.json из SCOWC 2001-Date (секция L110941–L112564): 139 записей (circulating=6 + commemorative=133)

**Тип раунда — NEW-COUNTRY BUILD** (japan.json отсутствовал во всех трёх директориях → build-протокол с pre-check «файл не существует», не merge; источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt).

**Границы секции (locked):** интро «Japan, a constitutional monarchy...» L110941 + MONETARY SYSTEM/металлические системы L110942–L110965 + 139 монетных записей Y# L110966–L112557. Chunk-срез lines[110940:112564] = 1624 строки; END = заголовок таблицы MINT SETS на L112565. Таблицы MINT SETS (L112565) / PIEFORT PROOF SETS (PPS) (L113479) / PROOF SETS (L113490) инертны для извлечения — 0 Y#-маркеров при/после L112565 (ground-truth скан _r126_status_scan.py), записи не создают; задокументированы в unstructured_notes. Marks=139 уникальных Y# в порядке источника (≠ numeric — источник хранит немонотонный порядок): первый Y# 95.2 (L110966), последний Y# 249 (L112557); hand-typed REF_ORDER literal сверен с извлечением assert'ом (0 расхождений). Mark-regex собственный — STRICT_KM_RE не матчит Y# (прецедент r125 «нужен свой regex»): `^\s*Y#\s+([0-9]+(?:\.[0-9]+)?[a-z]?)\s+(\S.*)$`.

**Покрытие/классификация:** 139/139 marks → 139 записей. Locked-правило r80/r84/r109/r122 (precious|themed → comm): circulating=6 — Y# 95.2/96.2/97.2/101.2/98.2/125 (базметаллы; в источнике без Subject/Series → поле series отсутствует фатально); commemorative=133 = 70 драгметаллов (включая Y# 140 — precious без темы, домашнее правило, прецедент r125 KM# 199) + 63 тематических базметаллов. Themed=132 (139 − 7 записей без Subject: 6 circulating + Y# 140). Precious total 70 ✓ (assert в build).

**Поле series (механизм r122/r124 — subject приоритетнее series):** в чанках ZERO токенов «Series:» — все 3 «Series:» (L112869 Kii, L112934 Kabuki, L113060 Iwami «Heritage Series») находятся внутри таблицы MINT SETS → Japan-записи получают series только из Subject; series=series_en=английский текст источника (конвенция r122/r124). Темы (выборка): Tokyo Olympics, World Cup Soccer, Great East Japan Earthquake, Asian Winter Games, Expo 2005 - Aichi, Japan, Local Autonomy Law.

**Номиналы (собственная таблица, прецедент Jamaica):** 8 различимых: YEN→«иена»/«yen» (unit-1 = bare noun), 5/10/50/100/500/1000/10000 YEN→«N иен»/«N yen» (ru — число + родительный множественное; en инвариантен). Дистрибуция: YEN ×1, 5 YEN ×1, 10 YEN ×1, 50 YEN ×1, 100 YEN ×10, 500 YEN ×56, 1000 YEN ×62, 10000 YEN ×7.

**Металлы (домашние конвертеры, проба сохранена в metal_en — прецедент azerbaijan/bahrain/ivory_coast):** 13 различимых металлов / 139 записей: «0.999 Gold»→«золото» ×7; «0.999 Silver»→«серебро» ×61; «1.000 Silver»→«серебро» ×1 (Y# 138 — проба сохранена в metal_en, домашняя конвенция); «Silver»→«серебро» ×1 (только Y# 210); Aluminum→«алюминий» ×1; Brass→«латунь» ×1; Bronze→«бронза» ×1 (Y# 97.2); Copper-Nickel→«медно-никелевый сплав (мельхиор)» ×2; Copper-Nickel Clad Copper→«мельхиор» ×9 (ru опускает clad-деталь, en сохраняет полную строку источника); Copper-Nickel-Zinc→«медно-никель-цинковый сплав» ×6; Nickel-Brass→«никелевая латунь» ×2; биметалл ×47 по шаблону r122 bm2: «Bi-Metallic Copper-Nickel center in Nickel-Brass ring» ×45 + «Bi-Metallic Nickel-brass ring with Copper-nickel center» ×2 → ru единый «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце», en — исходный текст источника. Precious=70 ✓.

**Порядок полей записи (r123 enriched order):** nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, weight, diameter, obverse, reverse, catalog_numbers ('Y# '+ref), notes. Edge/Shape/Legend/Note исключены из полей. Точность источника сохранена фатально: Y# 260 genuinely без Obv:/Rev: токенов → obverse=""/reverse="" (прецедент Jamaica KM# 189/197). Опечатки текстового слоя сохранены фатально + задокументированы в unstructured_notes (прецедент Jamaica «wIth»): Y# 158 «christaniumn»/«enthronment», «chrysthantem blosums», «map an globe», «-Aichi», «Antartic», «Monatary…Toyko» и «od Shinkansen» (Y# 210), «coinreading» (Y# 254/255).

**Артефакты текстового слоя (фиксы раунда, probe-verified):** À+пробел→«fl» ×76; ¿+пробел→«fi» ×17 (конвенция r123/r124); ǀ→«o» ×7; «Môtsû-ji»→«Motsu-ji» (L111556 Y# 179 — единственные латинские диакритики в срезе). Hygiene-guard: ноль артефактов / Legend / Inscription / space-comma утечек во всех полях (assert в build).

**Lookahead'и и исключения (probe-verified):** NEXT_AFTER_OBV += «Obv. Inscription:» ×1 (L111935 Y# 140 «SKILLS / 2007» — перенос на bare-year строку) и «Rev.?:»; NEXT_AFTER_REV += «Rev. Legend:» ×44 (legends исключены из полей). «Note:» ×2 (L111341 «Prev. #Y143.», L111937 «Prev. #Y142.») исключены по конвенции Jamaica, задокументированы в unstructured_notes.

**Dates/тиражи/notes (правило r122):** regex `^\s*Yr\.?\s*(\d+)\s*\((\d{4})\)` → Gregorian year (group 2); все 397 date-строк распарсены; годы 2001–2018; ноль est-токенов; years дедуплицируются через sorted set. Anomalies RESOLVED: (a) Y# 160/162/164 — перенесённые date-строки («Yr.22(2010)» / «Proof; colorized» / тираж на следующей строке «100,000 PF65 120 PF67 130») → lookahead-парсинг; после фикса dls=[(2010,'100,000',False)] → notes «Тираж 100 000 шт.» (notes count вырос 82→85). (b) Y# 95.2 — четыре дублирующихся строки Yr.29(2017) L111003–L111006 (все тиражи «—», дублирование источника → сохранено фатально, годы дедуплицированы). (c) Y# 125 — 36 date-строк, два тиража на год; для года 2010 порядок в источнике обратный прочим годам (сначала 130,000, затем 406,775,000) → захвачено фатально в исходном порядке. Notes=85: ровно один год + одна date-строка с конкретным numeric тиражом → fmt_mintage «Тираж N шт.»; «—»→skip.

**Верификация (все asserts зелёные):** probe _r126_probe.py — bounds/marks/extraction/lookahead-fixes/census; полный field-dump всех 139 чанков (_r126_probe_out.txt) вручную сверен с источником L110941–L112564, ноль расхождений. Build _r126_build.py — EXPECT+YEARS+DL pins 20/20 (аномальные/одиночные-DL записи 133/138/140/158/160/162/164/185/210/223/249/254/255/260 — DL pinned fully; circulating 6 — DL count-only, Y# 125 dls=36), hygiene-guards, denom pairs 8/8, metal pairs 13/13 + precious 70, circ=6/comm=133/themed=132/notes=85 + 8 spot-checks, parse-back round-trip. Dry-run GREEN с первой попытки; 3 prose-фиксы в unstructured_notes (номера строк Heritage Series → L112934, формулировка тиражей Y# 125, полные строки биметалла с «Bi-Metallic» префиксом) применены детерминированным fixer'ом (_r126_fix_prose.py, count==1 guards, 7 замен) перед финальным sha.

**Сериализация/применение:** NEW-country формула: indent=2, ensure_ascii=False, CRLF, БЕЗ trailing newline (assert в build). Итоговый файл **104735 bytes, sha256 8ea9b72be3aef41e2bc896839eaac5a6b5f7f5aae0555c095e424a021305a6f7**, применён во все 3 директории (src Resources\references — единственный git-tracked; bin-директории untracked), readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует (case-insensitive assert).

**Recount GREEN (аддитивность доказана):** live countries=146 entries=25631 filled=19268 (75.17%) errors=0; en nominal=19582 (+139), series=11611 (+132), metal=18728 (+139). Census БЕЗ japan.json точно воспроизводит baseline 145/25492/19129 → чисто аддитивный сдвиг +1/+139/+139, прочие файлы не тронуты. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r126 НЕ коммитится, накапливается. japan.json — новый untracked файл. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующие секции SCOWC:** Round 128 JORDAN (заголовок L114739), далее KAZAKHSTAN (L115097) и KENYA (L117082).

## Completed This Round (round 125)

### ✅ Round 125: JAMAICA — NEW country file jamaica.json из SCOWC 2001-Date (секция L110730–L110940): 23 записи (circulating=2 + commemorative=21)

**Тип раунда — NEW-COUNTRY BUILD** (jamaica.json отсутствовал во всех трёх директориях → build-протокол с pre-check «файл не существует», не merge; источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt).

**Границы секции (locked):** интро-абзац «Jamaica is situated in the Caribbean Sea...» L110730–L110736 + MONETARY SYSTEM/COMMONWEALTH/DECIMAL COINAGE L110737–L110740 + примечание о монетных дворах Franklin Mint/Royal Mint L110741–L110746 + 23 монетные записи KM# L110748–L110935 + таблица PROOF SETS L110936–L110940. Срез lines[110729:110940] = 211 строк; NOISE удалил ровно 3 строки (indd-маркер L110848, «===== PAGE 758 =====» L110849, колонтитул следующей страны «JAPAN 757» L110850 — протёк внутрь продолжения Ямайки между KM# 186 и KM# 185) → kept=208. END = интро Японии L110941 («Japan, a constitutional monarchy...»). Marks=23 в порядке каталога: KM# 64, 146.2, 167, 164, 189, 163, 181, 197, 190, 182, 186, 185, 198, 199, 184, 205, 205a, 200, 201, 204, 204a, 202, 203 (порядок источника сохранён; ≠ numeric order).

**Покрытие/классификация:** 23/23 marks → 23 записи. Locked-правило r80/r84/r109/r122 (precious|themed → comm): circulating=2 — KM# 189/190 (никелированная сталь; в источнике без Subject/Series → поле series отсутствует фатально); commemorative=21 = 14 драгметаллов (0.925 Silver ×10: KM# 197/186/185/198/199/184/205/200/201/204; 0.9167 Gold ×4: KM# 205a/204a/202/203) + 7 тематических базметаллов (KM# 64 — алюминий, Series F.A.O.; National Heroes KM# 146.2/167/164/163/181/182 — стали). Прецедент размещения базметалльного themed в commemorative: australia.json.

**Поле series (механизм r122/r124 — subject приоритетнее series):** имена героев и темы уходят в series/series_en: Paul Bogle (KM# 146.2), Marcus Garvey (KM# 167/182), Sir Alexander Bustamante (KM# 164), Norman Manley (KM# 163), George William Gordon (KM# 181); UNICEF и UNICEF, 55th Anniversary (KM# 197/186), IAAF World Junior Championships (KM# 185), Diamond Jubilee of Queen Elizabeth II (KM# 198), Millennium (KM# 184), 50th Anniversary - Independence (KM# 205/205a), XXIX Summer Olympics - Peking 2008 (KM# 200/201/202/203), XXX Summer Olympics - London 2012 (KM# 204/204a); KM# 64 — Series F.A.O. без Subject → series=«F.A.O.». Название серии «National Heroes» в поле не дублируется и задокументировано в unstructured_notes. themed=20; KM# 199 — precious без Subject/Series в источнике (reverse «Crown and trumpets» явно относится к юбилейной теме, но поле отсутствует фатально) → comm без series.

**Номиналы (собственная таблица, прецеденты barbados/belize/bermuda/australia):** 11 различимых: CENT→«цент»/«cent», 10/25 CENTS→«N центов»/«N cents», DOLLAR→«доллар»/«dollar», 5/10/20/25/50/100/250 DOLLARS→«N долларов»/«N dollars».

**Металлы (домашние конвертеры, проба сохранена в metal_en — прецедент azerbaijan/bahrain/ivory_coast):** «0.925 Silver»→«серебро», «0.9167 Gold»→«золото»; биметалл KM# 182 по шаблону r77 ru_metal: «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце», en — исходный текст источника; плакированные стали по прецеденту r75/r77: «никелированная сталь», «сталь, плакированная медью»; Aluminum→«алюминий». 6 различимых металлов.

**Порядок полей записи (r123 enriched order):** nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, weight, diameter, obverse, reverse, catalog_numbers, notes. Точность источника сохранена фатально: KM# 189 без строки Obv → obverse=""; KM# 197 proof-only без Obv и Rev → obverse=""/reverse=""; KM# 181 Note «Diameter varies: 24-24.6» — единого диаметра в спецификационной позиции нет → diameter="" (задокументировано); KM# 198 «wIth Integrated Diamond» (L110859) — опечатка текстового слоя источника, metal-поле захватывает только «0.925 Silver»; KM# 146.2 Note «Reduced size.» стоит после Edge — в поля не попадает; отсутствие пустых разделителей L110816→L110817 и L110821→L110822 (чанкирование по строке-заголовку, не влияет); интро-опечатки «chiefl y»/«bey ond» в поля не попадают.

**Встроенные proof-строки (новый finding раунда — снимает прежнюю неопределённость):** KM# 64/146.2/167/164/163/181/182 несут вторую строку даты «2002  500    PF65 …» (proof-тираж 500) внутри собственной записи каталога — это НЕ утечка из таблицы PROOF SETS. KM# 64 dls=2 → без notes.

**Тиражи/notes (правило r122):** est→без notes; numeric→fmt_mintage («Тираж N шт.»); «—»→skip. Notes=2: KM# 185 «Тираж 5 500 шт.» и KM# 184 «Тираж 5 000 шт.» (строка источника «ND-2002  5,000 ...»: ND-префикс отброшен, years=«2002» — прецедент croatia.json KM# 83; нюанс ND задокументирован в unstructured_notes). Без notes: тираж «—» (proof-only строки KM# 197/186/199 и proof-строки «PM —» KM# 205a/201/204/204a), est по домашнему правилу r122 (KM# 198 Est. 10000; KM# 205 и KM# 200 PM Est. 5000; KM# 202/203 PM Est. 2000 — токен «PM» пропущен LETTER_START), либо несколько строк тиражей (KM# 64/146.2/167/164/163/181/182; KM# 189/190 — два года).

**Фиксы раунда 125 (оба probe-verified с negative control):** (1) токен «Obv. Legend:» добавлен в lookahead NEXT_AFTER_OBV — у Ямайки строки «Obv. Legend: JAMAICA...» (KM# 64/146.2/167/164/181/190/182); без фикса legend-токен попал бы в obverse (negative control в probe: KM# 64 obverse без фикса = «...supporters Obv. Legend: JAMAICA»); в корпусе ноль записей с «Legend» в obverse/reverse. (2) нормализация « ,»→«»,» — артефакт пробела перед запятой в источнике L110900/L110908/L110916/L110931 (KM# 201/204/204a/203 «Arms , denomination below») → поля получают «Arms, denomination below». Corpus-grep: ноль существующих « ,» в obverse/reverse.

**Таблица PROOF SETS (L110936–L110940):** PS33, 2002, 8 монет (KM#64, 146.2, 163, 164, 167, 181, 182, 185), тираж 500, Issue Price 99.00 / Mkt Val 85.00 — инертна для извлечения (STRICT_KM_RE не матчит строки таблицы: «KM# Date» без цифры и «KM#64» без пробела — прецедент r84 Czech); лигатура U+FB01 в «Identiﬁ cation» (L110937) остаётся вне полей; таблица задокументирована в unstructured_notes, записи не создаёт. Census: не-ASCII в kept-строках = U+2014 ×72, U+201C/U+201D («Pals»), U+2019 (Edward’s), U+FB01 (только инертный заголовок PROOF SETS); поля содержат только U+201C/201D/2019.

**Верификация (все asserts зелёные):** probe _r125_probe.py — bounds/noise/marks/extraction/legend-fix/space-comma/census; полный field-dump всех 23 чанков (_r125_probe_out.txt) вручную сверен с источником L110748–L110940, ноль расхождений. Build _r125_build.py — EXPECT+YEARS+DL pins 23/23, hygiene-guards (нет Legend / space-comma утечек), denom pairs 11/11, metal pairs 6/6 + is_precious 14/14, circ=2/comm=21/themed=20/notes=2, parse-back round-trip. Опечатка в третьем пути DIRS исправлена до apply (replace-hack дал бы «net8.0-windows-windows»).

**Сериализация/применение:** NEW-country формула: indent=2, ensure_ascii=False, CRLF, БЕЗ trailing newline (assert в build). Итоговый файл **19632 bytes, sha256 606e0aa555b22251c3bb9062d2d7275e00a5f8faf528bd745f879db44c72fa0b**, применён во все 3 директории (src Resources\references — единственный git-tracked; bin-директории untracked), readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует (case-insensitive assert).

**Recount GREEN (аддитивность доказана):** live countries=145 entries=25492 filled=19129 (75.04%) errors=0; en nominal=19443 (+23), series=11479 (+20), metal=18589 (+23). Census БЕЗ jamaica.json точно воспроизводит baseline 144/25469/19106 → чистый аддитивный сдвиг +1/+23/+23, прочие файлы не тронуты. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r125 НЕ коммитится, накапливается. jamaica.json — новый untracked файл. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующие секции SCOWC:** Round 126 JAPAN (интро L110941–L110965; первый mark **Y# 95.2 на L110966** — STRICT_KM_RE не матчит, нужен собственный Y# mark-regex; секция ~L110941→~L113692, p772 — крупная секция, отдельный раунд; japan.json нет).

## Completed This Round (round 124)

### ✅ Round 124: IVORY COAST — NEW country file ivory_coast.json из SCOWC 2001-Date (секция L110664–L110729): 9 памятных записей, все драгметаллы; circulating=[]

**Тип раунда — NEW-COUNTRY BUILD** (ivory_coast.json отсутствовал во всех трёх директориях → build-протокол с pre-check «файл не существуе», не merge; источник: Standard Catalog of World Coins 2001-Date, 13th ed. (Krause Publications, 2019), локальный дамп scowc_2001_p.txt).

**Границы секции (locked):** интро-абзац «The Republic of the Ivory Coast...» L110664–L110670 + «REPUBLIC»/«DECIMAL COINAGE» L110671–L110672 + 9 монетных записей KM# L110673–L110729. Срез lines[110663:110729] = 66 строк; NOISE удалил ровно 3 строка (indd-маркер L110720, «===== PAGE 757 =====» L110721, колонтитул «756 IVORY COAST» L110722 — page-break внутри секции между KM# 13 и KM# 7) → kept=63. END = интро Ямайки L110730 («Jamaica is situated in the Caribbean Sea...»). Таблиц MINT SETS/PROOF SETS для секции нет. Marks=9 в порядке каталога: KM# 14, 10, 11, 6, 8, 9, 12, 13, 7 (порядок источника сохранён; ≠ numeric order).

**Покрытие/классификация:** 9/9 marks → 9 entries, все памятные (is_precious: серебро ×8 + золото ×1) → circulating=[] (прецедент: benin/alderney/belarus/cape_verde/cambodia). Themed=4 с series/series_en = английский Subject-текст источника: KM# 10/11 «The Big Five», KM# 13 «Eurosoccer 2008», KM# 7 «Qibia Compass»; unthemed-precious=5 без пары series (конвенция r122/r123).

**Номиналы (решение по прецедентам):** CFA-разделы в стиле chad/central_african_republic — ru «N франков CFA» + en с сохранением порядка слов источника: KM# 14 «1000 CFA FRANCS» → «1000 франков CFA» / «1000 CFA francs»; KM# 12 «1001 FRANCS CFA» → «1001 франков CFA» / «1001 francs CFA». Обычные «N FRANCS» через ru_denom/en_denom: «N франков» / «N francs» (конвенция benin; единственное число только для 1 — здесь все ≥100). Расхождение задокументировано, НЕ унифицировано: benin рендерил свой источник «100 CFA FRANCS» как lowercase «100 cfa francs» — ivory_coast сохраняет порядок слов источника.

**Металлы:** проба сохранена в metal_en (прецедент chad/aruba): «0.999 Silver», «0.925 Silver», «0.917 Gold»; ru без пробы («серебро»/«золото»). «Silver Plated Copper-Nickel» захвачен ПОЛНОСТЬЮ через расширенный METAL_ALT_IC (домашний METAL_ALT обрезает на «Copper»: усечённые формы «Silver Plated Copper» остаются в cameroon.json/CAR как есть — grep-verified; benin имеет «Silver Plated Base Metal»). Ru по прецеденту benin KM# 53: «медно-никелевый сплав, плакированный серебром» — локальный wrapper (домашний ru_metal для silver-plated+copper даёт «медь, плакированная серебром», теряе -nickel).

**Поля записей (r123 enriched order):** nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, weight, diameter, obverse, reverse, catalog_numbers, notes. Точность источника в weight/diameter сохранена как есть («38.6 mm» у KM# 6 vs «38.61 mm» у KM# 8/9/12 — не унифицировано).

**Особенности источника (зонд + direct read):** (a) KM# 14 и KM# 9 без Obv в источнике → obverse="" (faithful); KM# 14 без диаметра → diameter="". (b) KM# 8 «blue ¿ eld» → «blue field» (конвенция repair r123: U+00BF+пробел→«fi»; probe: единственный артефакт в секции). (c) KM# 9 — дефис-перенос строки после «Sabre-» соединён в «Sabre-Tooth Tiger» (новая логика clean() r124; probe подтвердил). (d) KM# 6 reverse «Mamouth and embedded tooth fragment» — опечатка текстового слоя источника (вероятно «Mammoth»), сохранена фатально + задокументирована в unstructured_notes: веб-tiebreaker недоступен (HTTP 403 ×3), локальный tiebreaker отсутствует (дамп 1901–2000 не покрывает 2010) → правило «no alteration without rock-solid verification» → НЕ исправлено.

**Тиражи/notes (правило r122):** est→без notes; numeric→fmt_mintage («Тираж N шт.»); «—»→skip. KM# 14 строка «2013 Antique patina 750 — — — — 40.00»: «Antique patina» = finish-примечание, 750 = тираж (колоночное соответствие: после 750 ровно 5 ценовых значений; прецедент «2012 Antique patina Est. 500 PF65 150» L150600). Notes=6: KM# 14 «Тираж 750 шт.», KM# 10 «Тираж 2 500 шт.», KM# 11 «Тираж 1 000 шт.», KM# 6 и KM# 8 «Тираж 2 500 шт.», KM# 12 «Тираж 1 001 шт.»; KM# 9 «Est. 1000» → est → notes="" (оценочный тираж задокументирован в unstructured_notes); KM# 7/KM# 13 тираж «—» → notes="".

**Верификация (все asserts зелёные):** probe _r124_probe.py — bounds/noise/marks/DL-pins/repair; build _r124_build.py — EXPECT+DL pins 9/9, denom pairs 5/5, metal pairs 4/4 + is_precious 9/9, comm=9/circ=0/themed=4/notes=6, parse-back round-trip. Баг #1 (probe): METAL_ALT уже обёрнут в (?:...) — альтернатива «Silver Plated Copper-Nickel» должна идти ВНУТРИ группы, иначе top-level | рвёт binding пробы → исправлено вставкой внутри группы. Баг #2 (verify-скрипт): пропущенный «|» перед альтернативой «digits+IVORY COAST» в NOISE_RE — обнаружен сверкой позиций шума (1 вместо 3), исправлено (build имел правильный regex). Опечатка латинской «a» (U+0061) в слове «проба» unstructured_notes → детерминированный chr()-фикс на кириллическую U+0430.

**Сериализация/применение:** NEW-country формула: indent=2, ensure_ascii=False, CRLF, БЕЗ trailing newline (assert в build). Итоговый файл **8002 bytes, sha256 d89ee409899fda84c66f2e7f66f8aef7473ac41cb1477e597f51bf70ecf7ed29**, применён во все 3 директории (src Resources\references — единственный git-tracked; bin-директории untracked), readback sha+parse verified. Guard: запрещённый внешний-каталожный токен отсутствует (case-insensitive assert).

**Recount GREEN (аддитивность доказана):** live countries=144 entries=25469 filled=19106 (75.02%) errors=0; en nominal=19420 (+9), series=11459 (+4), metal=18566 (+9). Census БЕЗ ivory_coast.json точно воспроизводит pre-write baseline 143/25460/19097 → чисто аддитивный сдвиг +1/+9/+9, прочие файлы не тронуты. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Batch-commit директива (2026-12-10):** commit/push не более чем 1 раз в 10 стран (или по запросу / при завершении сессии) → r124 НЕ коммитится, накапливается. ivory_coast.json — новый untracked файл. Внешняя France-работа (france.json modified + french_colonies.json untracked) сохранена нетронутой; будущий batch-commit — только явные пути, никогда git add -A.

**Следующие секции SCOWC:** Round 125 JAMAICA (интро от L110730; по заметке r122 — prose misplaced L110730–L110746, marks от L110748; jamaica.json нет → new-country build), затем JAPAN («JAPAN 757» L110850 → L113692, p772 — крупная секция, отдельный раунд; japan.json нет).

## Completed This Round (round 123)

### ✅ Round 123: ITALY — добавление weight/diameter + obverse/reverse в 182 NEW записи italy.json (аддитивное обогащение полей; legacy-фrozen 54 не тронуты)

**Дирекция пользователя (2026-12-10):** (1) «вес и диаметр отсутствуют в справочниках — базовые параметры монеты; обязательно добавь в шаблон и всегда (если есть) добавляй эту информацию»; (2) «так же надо добавлять описание сторон монеты, если оно есть — Obv: … Rev: …». Реализация: 4 новых поля `weight`, `diameter`, `obverse`, `reverse` в записи справочника.

**Тип раунда — ADDITIVE FIELD-ENRICHMENT** (не new-country, не merge записей). Обогащены **только 182 NEW записи** r122; legacy-фrozen 54 записей НЕ тронуты (сохранён инвариант deep-equal из r122 — добавление полей в legacy нарушило бы frozen-протокол). Существовавший файл → аддитивное добавление ключей, существующие значения полей не изменены.

**Источник/границы:** та же секция SCOWC ITALY L109039–L110617 (coin region), chunking идентичен r122/probe: noise=30, kept=1549, marks=211, distinct_refs=211 (без дублей). Metal-строка несут вес и часто диаметр; Obv:/Rev: — описания сторон. MINT/PROOF SETS исключены (как в r122).

**Извлечение (верифицировано зондами до записи):** weight present **211/211**, diameter **210/211** — KM# 284 «Andre Martenga - 500th Anniversary» (L110133 «22.00 g., 0.925 Silver 0.6543 oz. ASW» без «, N mm.») = **реальный пропуск источника**, не ошибка извлечения. Obverse **154/211**, reverse **142/211** — пропуски = памячные монеты только с Subject/Series без описания дизайна (KM# 252–257, 266, 282, 294, 302–304, 325, 341, 343–345, 367 и т.д.) + записи с Obv но без Rev (KM# 301/310/311/312/328/338/350/355/357/358/377). Редкий случай KM# 371 «Presidency of the EU»: Rev есть («Female on bull»), Obv нет → obverse="", reverse="Female on bull". Лёгкие веса (KM# 91=0.62 g, KM# 94=0.80 g) — подлинные алюминиевые монеты, сверены с источником (L109051 «0.62 g., Aluminum, 17 mm.»).

**Покрытие среди 182 NEW:** weight=**182**, diameter=**181** (пусто у KM# 284), obverse=**126**, reverse=**125**. Пустые значения = "" (ключ присутствует) — конвенция существующих записей (notes:"", mints:[]).

**Фиксы лигатур в текстах сторон (применены, детерминированные, ОБА правила нижним регистром):** «À »→«fl» — À anked→flanked (KM# 219/159/159a/111/111a, все «circle À anked by sprigs»), ButterÀ y→Butterfly (KM# 239 obv — заглавная B от источника, À внутри слова), national À ag→flag (KM# 401 rev), architechtural À oorplan→floorplan (KM# 334 obv), façade and À oorplans→floorplans (KM# 307 rev), string of À owers→flowers (KM# 400 rev). «¿ »→«fi» — plowing ¿ eld→field (KM# 88a obv), Pro¿ le→Profile (KM# 323 obv — заглавная P от источника), ¿ gure/¿ gures→figure/figures (KM# 250/394/405/318/363/390/401 obv/rev), manipulating ¿ lm→film (KM# 402 rev). **НЕ захвачено r123 (намеренно):** legacy-frozen записи с артефактами KM# 216/301/312/382 (тронуты — frozen-протокол); «Of¿ cial Restrike» в Note-тексте (≈20 рефов, notes=fmt_mintage формат из r122, артефакты уже очищены там); Subject-артефакты Uni¿ cation/Con¿ ndustria/uni¿ cation (KM# 338/330/341/353 — series-поля исправлены в r122). Пост-репайн census артефактов (U+00C0/U+00BF/U+FB01) во всех полях итогового файла = 0 (asserted + whole-file guard).

**Расположение/формат полей:** weight/diameter/obverse/reverse вставлены **после `metal_en`, перед `catalog_numbers`** (группировка физических + дизайнерских спецификаций). Порядок ключей NEW-записи теперь: nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, **weight, diameter, obverse, reverse**, catalog_numbers, notes. Формат значений: weight="22.00 g" / diameter="34 mm" — канонические measurement-строки (source-форма, dot-decimal, единицы g/mm), **языконезависимые** (как Years/CatalogNumbers); obverse/reverse = английский текст источника после репайра лигатур.

**Ru-перевод сторон отложен (решение):** описания сторон — дословный английский текст источника (пример пользователя тоже английский: «Obv: Harp Rev: Relief map of Western Europe…»). Перевод ~250 описаний на ru = отдельная задача (нумизматическая терминология, риск ошибок); зафиксировано как future enhancement. Weight/diameter — числа с единицами, перевода не требуют.

**Верификация (все asserts зелёные):** round-trip byte-exact (неизменённый файл воспроизводится exactly); enriched=182, missing_spec=[]; каждая NEW-запись получила **ровно 4 ключа** после metal_en (sorted(added)==NEW_KEYS asserted); существующие поля не изменены (strip_new(me)==base, mismatch=0); legacy/un-enriched deep-equal=True; guards artifacts=0/CJK=0/numista=0.

**Сериализация/применение:** формула italy.json MERGE (indent=2 / ensure_ascii=False / CRLF / NO trailing newline). **Исправление бага регистра (provenance):** первая версия применения использовала «À »→«Fl», что дало неверный регистр во всех 10 сохранённых случаях («circle Flanked by sprigs», «Madam ButterFly», «national Flag» и т.п.) — все À в источнике находятся в середине предложения или внутри слова. Обнаружено post-apply через grep; pre-state восстановлен из git HEAD (`git checkout` + restore-скрипт, все 3 директории → r122 sha 6dc30814…); enrich пересобран с исправленным правилом «À »→«fl» (case-pin asserts на KM# 219/239/334/307/400/401 + census полей с «Fl» = только подлинные Florence/Flying/Floral); применено заново. Итоговый файл **119108 bytes, sha256 6195eb164c09674132c67e080584a0e067e3202b7cd9dea6778f294609cb6c63**, hash-verified + re-parse во всех трёх директориях (src Resources\references, src bin\Release\...\win-x64, tools\xaml-smoke\bin\...). Pre-state сверен: все 3 директории == committed r122 (94108 bytes, sha 6dc30814…).

**Recount GREEN (нейтральность r123 доказана):** recon-скрипт реконструирует r122-эквивалентное состояние (исключая внешний french_colonies.json; france.json := committed HEAD-контент) и точно воспроизводит baseline — countries=142 entries=25430 filled=19097 (75.10%) errors=0; en nominal=19411 series=11455 metal=18557 → r123 глобально нейтрален (добавляет только weight/diameter/obverse/reverse, не catalog_numbers/en_*). **Параллельная внешняя France-работа** появилась на диске в ходе сессии (НЕ наша — сохранена нетронутой): france.json = смена окончаний LF→CRLF (parsed-контент deep-equal HEAD, counts идентичны 27/1003/1018) + french_colonies.json = новый untracked skeleton (+30 entries, все поля пусты). Live-дерево сейчас countries=143 entries=25460 filled=19097 errors=0; delta (+1 страна/+30 entries/+0 filled) целиком от внешнего skeleton. Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Ограничения/следующие шаги:** (a) **wiring в приложении не выполнен** — поля captured в JSON, но не отображаются: требуется ReferenceEntry.Weight/Diameter/Obverse/Reverse props + ReferenceCatalogService.Parse Str() + ReferenceWindow AddRow + string resources (отдельная задача с build/test); (b) **универсальный JSON-шаблон ДОЛЖЕН включать эти 4 поля** (queued task); (c) **систематический backfill других стран** — где источники несут weight/diameter/sides (SCOWC-секции IVORY COAST/JAMAICA/JAPAN и др. первыми); (d) legacy-записи Italy (54) можно обогастить отдельно при явном одобрении (нарушит frozen-инвариант — требует отдельной верификации). Очередь после Италии: рефакторинг последних 3 стран (вынести country-specific хаки в модули/конфиги, базовые парсеры абстрактны); правило ≤2 раундов прецедентного поиска + CHANGELOG [ASSUMPTION]; строгий шаблон+валидатор из последних 10 стран.

## Completed This Round (round 122)

### ✅ Round 122: ITALY — additive-merge из SCOWC 2001-Date (italy.json, секция L109039–L110663, стр. 745+): +182 НОВЫХ записей поверх legacy-фrozen 54; фиксы опечатки ×7 + артефакты лигатур ×4 + restrikes ×20

**Тип раунда — ADDITIVE-MERGE** (italy.json присутствовал во всех трёх директориях и tracked → протокол verify/merge, не build; прецеденты r100 GERMANY / r107 GUERNSEY / r115 INDIA / r119 IRELAND). Legacy-записи заморожены deep-equal (только аддитивная вставка + sources/notes append); существующий файл → additive merge, никогда не overwrite.

**Границы секции (locked):** coin region L109039..L110617 (интро L109039 «The Italian Republic…»; первый mark KM# 91 @ L109050; последний mark KM# 401 @ L110612; tail date line L110617). MINT SETS (MS39..MS52, L110618) + PROOF SETS (PS25..PS34, L110639) через L110663 ИСКЛЮЧЕНЫ из записей — sets НЕ coin entries. Stray-заголовок «IVORY COAST 755» L110585 удалён через IVORY_RE. Sources-string range (по прецеденту r119) = **L109039–L110663** (полная секция incl. sets; интро следующей страны L110664). Финальный census: noise=30, kept=1549, marks=211 — все asserted в build.

**Покрытие/сплит:** legacy italy.json = 54 записей (circ=8, comm=46), old schema; catalog_numbers заполнены 43/54, уникальных refs=29, пустых=11 — все сохранены+задокументированы. Legacy-дубли RESOLVED точно: мультипликативность {1:15, 2:14} → **14 refs ×2**: KM# 310, 312, 350, 355, 357, 358, 367, 377, 380, 381, 382, 392, 393, 411. Dump-only NEW = **182** (211−29); post-merge total = **236** (circ=22, comm=214). Mark order ≠ numeric order (refs до KM# 411 перемешаны/interleaved); chunk building следует line order.

**Классификация:** `is_precious(metal) or subject or series` → COMM, иначе CIRC. All-211: CIRC=24/COMM=187/themed=156 (asserted). NEW: **CIRC=14** (KM# 91/94/92/93/97.2/183/159/105/111 + KM# 247–251), **COMM=168**; themed NEW=137 → unthemed-precious COMM=31 (asserted). Keyset: CIRC=8 ключей, unthemed-precious COMM=8, themed COMM=10; NO `subject` key — SCOWC темы идут в `series` (ru/en получают source English text).

**Restrikes ×20:** формат «design (issue)», все issue-year 2006, тираж 1,999; каждый restrike-chunk dls==1 asserted. Review сверил все 20 design-years с locked-map: 87a=1946, 91a=1951, 88a=1946, 94a=1953, 89a=1946, 92a=1951, 90a=1946, 93a=1951, 97.1a=1957, 95.1a=1954, 183a=1996, 96.1a=1955, 159a=1993, 105a=1977, 98a=1958, 99a=1961, 100a=1965, 111a=1982, 101a=1970, 190a=1997.

**Фиксы ПРИМЕНЕНЫ (опечатки ×7):** KM# 293 «Aitero Spinelini»→«Altiero Spinelli»; KM# 294 «Arturo Toscani - 50th Aniversary Death»→«Arturo Toscanini - 50th Anniversary Death»; KM# 317 «Guglielmo Maroni's»→Marconi (U+2019 сохранён); KM# 333 «Anniverdary»→Anniversary; KM# 345 «Anagini»→«Anagni»; KM# 385/396 «Histirc»→Historic.

**Артефакты лигатур ПРИМЕНЕНЫ (×4):** KM# 239 «Madam Butter+U+00C0+ y»→«Madam Butterfly» (сохранено «Madam», исправлена только лигатура); KM# 330 «Con+U+00BF+ ndustria»→Confindustria; KM# 341 «uni+U+00BF+ cation»→unification; KM# 353 «Uni+U+00BF+ cation»→Unification. KM# 338 артефакт покрыт legacy → заморожен, в новые данные не попадает. Пост-репайн census артефактов во всех хранимых полях новых записей нулевой (asserted + whole-file guard passed).

**Сохранено дословно (наблюдения, не дефекты):** KM# 385 «Giardino do Boboli» (вместо «di Boboli») — как в источнике. KM# 323 «Arturo Toscanini. 50th Death Anniversary» — собственная формулировка источника, не цель фикса. KM# 282 «FIFA World Cup 12» — Subject источника буквально обрывается на «12». KM# 284 «Andre Martenga - 500th Anniversary» (2006, proof) — персона не идентифицируется; веб-tiebreaker недоступен (HTTP 403 ×2; правило ≤2 раундов прецедентного поиска → решение принято независимо: текст источника без изменений, флаг для будущей проверки).

**Bimetal capture расширен (generic):** extended rm2 regex захватывает «ring with … center»; verified KM# 402 (Totò 2017, official dt.mef.gov.it) и KM# 411 (legacy-covered). `re.sub(r'-\s+', '-')` склеивает mid-word breaks; review подтвердил отсутствие stray space в KM# 402 metal_en. Ru-часть кольца KM# 402 «Aluminum-nickel-bronze»→«бронза» — детерминированный fallback part_ru r77 (явного ключа для составного металла нет; en сохраняет полную дословность) — конвенция ru-simplifies/en-faithful.

**Notes-конвенция:** per-entry notes только `fmt_mintage(n)` или ""; fires когда len(years)==1 и len(dls)==1 и leading numeric token >0 non-Est; '—'→"". Notes NEW=122 (asserted). Descriptive source Notes (KM# 219/220 Lira-Series текст, KM# 87a «Of¿ cial Restrike» артефакт) в запись НЕ входят — только merge-doc.

**mints=[] для Italy:** легенда «R - Rome» существует но не capture-ится (конвенция r120/r121); legacy entries сохраняют собственные `mints` как есть.

**Формат/сериализация:** TWO формулы — NEW-country файлы = indent=2 CRLF + trailing newline; italy.json MERGE = `json.dumps(doc, indent=2, ensure_ascii=False).replace('\n','\r\n')` БЕЗ trailing newline (byte-exact legacy round-trip asserted в build). Итоговый файл **94108 bytes, sha256 6dc30814a291bef5c6da04e3b9be9cc120b3e05d516bf4352fb711d1994cfcee**, hash-verified во всех трёх директориях (src Resources\references, src bin\Release\...\win-x64, tools\xaml-smoke\bin\...).

**Recount GREEN (аддитивный сдвиг точный):** countries=142 entries=25430 (+182) filled=19097 (75.10%, +182) errors=0; en nominal=19411 (+182), series=11455 (+137), metal=18557 (+182). Smoke-gate НЕ запускался по директиве (2026-12-10) — recount единственный integrity-гейт.

**Следующие секции SCOWC:** IVORY COAST (интро L110664, marks от L110673), JAMAICA (prose misplaced L110730–L110746; marks от L110748), JAPAN («JAPAN 757» L110850 → L113692 p772). json-файлов ivory_coast/jamaica нет → будущие new-country builds.

**Очередь задач после Италии:** (1) рефакторинг/унификация изменений последних 3 стран (r119 ireland, r120 isle_of_man, r121 israel) — вынести country-specific хаки в отдельные модули/конфиги, базовые парсеры (`_r84_extract` и т.п.) оставить максимально абстрактными; (2) жёсткое правило: прецедентный поиск максимум 2 раунда (read+grep), иначе решение принимается независимо и фиксируется в CHANGELOG.md с тегом [ASSUMPTION] + краткое обоснование; (3) строгий JSON-шаблон (circulating/commemorative/proof/sets/prices и т.д.) из последних 10 стран включая разные типы выпусков + генерированный валидатор — каждая новая страна проходит валидацию до сохранения.

## Completed This Round (round 121)

### ✅ Round 121: ISRAEL — verification-only pivot из SCOWC 2001-Date (israel.json, секция L106650–L109038, стр. 732–745): покрытие **212/212 COMPLETE**; применены фиксы **years×5 + артефакты U+00BF ×10 полей + notes×125** (value-only; стран/числитель не изменились)

**Тип раунда — VERIFICATION-ONLY PIVOT** (israel.json присутствовал во всех трёх директориях и tracked в git → протокол verify/merge, не build; прецеденты r100 GERMANY-verification / r107 GUERNSEY / r115 INDIA-REPUBLIC). Первичная тревога probe2 «166 dump-only» — ложная: contamination Ivory Coast/Italy из неверного END boundary; исправлена, границы залочены.

**Границы секции (locked):** coin slice L106650 («The state of Israel…») .. L108799; **`MINT SETS` header at L108800 cuts the coin region** (last coin mark KM# 542 at L108794); MINT SETS table MS85..MS109 spans L108801..L109038, crosses page break under running header «   ITALY 745 » (L108864); Italy intro «The Italian Republic…» at L109039. Sets reference existing coins («KM#163b, 172-174» — no space → not a mark) and are NOT coin entries; cross-check: all 8 set-table refs exist as legacy entries. Israel headers nowhere else in dump (grep=0). Subheaders documented: HEBREW COIN DATING L106657, AD DATE JEWISH ERA L106699, MINT MARKS L106738, REPUBLIC L106743, REFORM COINAGE L106744, BULLION COINAGE L108753.

**Покрытие — COMPLETE:** 212 dump marks == 212 legacy refs exactly (dups=0, dump-only=0, legacy-only=0); classification CIRC=8/COMM=204 matches file exactly; catalog_numbers filled 212/212; ru/en fields all present (nominal 212, metal 212, series 204, series_en 204); metal_en 212/212 ok, nominal_en 212/212 ok, bucket 212/212 ok; key-order standard.

**Формат файла:** serialization formula byte-verified: `json.dumps(doc, indent=2, ensure_ascii=False).replace('\n','\r\n') + '\r\n'`, no BOM (MATCH against committed file; size 79423, CRLF=2542, trailing CRLF).

**Конвенции секции:** series mapping rule verified — legacy==source Series (8 entries) or Subject when Series absent (196), zero deviations across 204 comm; circ entries have no series key. MINT MARKS: «The Star of David is not a mintmark» → mints=[] all 212, consistent with source legend. JE date format: «JE5761 (2001)» / «JE5772-2011» (Gregorian year = second component). Sources line already cites «стр. 732–745» matching the section's book pages — no source change needed.

**Дефекты years ×5 (все с source-evidence; фиксы ПРИМЕНЕНЫ):**
- **KM# 542**: legacy '2001, …, 2011, 2015' — contamination by MINT SETS paren-years (MS85..MS109 = 2001–2011 + coin's own 2015); source has exactly one date line 'JE5775-2015  (ig) 589 — — — 4,000 —' (L108799, immediately before MINT SETS L108800) → **fix '2015'**.
- **KM# 158**: legacy missing 2014/2016/2017 — bare Hebrew-year date lines after repeated table header (page-break continuation): '5774 (2014)', '5776 (2016)', '5777 (2017)' (JE prefix dropped by extraction; JE↔Gregorian mapping consistent within chunk: JE5775→2015) → **fix '2001—2017'** (consecutive, format_years em-dash).
- **KM# 159**: legacy missing 2012 — bare line '5772 (2012)  (dj) — — — — 0.50 0.75' → **fix '2002, 2003, …, 2012, 2014, 2015, 2016'** (2013 absent in source).
- **KM# 160a**: legacy missing 2012+2014 — bare lines '5772 (2012)', '5774 (2014)' → **fix '2001, 2002, 2003, 2005, 2006, 2007, 2009, 2011, 2012, 2013, 2014, 2015, 2016'**.
- **KM# 349**: legacy years='' — date line 'JE5761-2000  (u) 2,000    PF65 65.00'; year 2000 excluded by parser range 2001–2018; convention census: 176 entries corpus-wide have 2000 in years → **fix '2000'**. Out-of-range year scan (all chunks, date region, no range filter): exactly 1 chunk outside 2001–2018 = KM# 349.

**Years OK — no change:** KM# 551 legacy '2017' correct — multi-line date line 'JE57777-2017' / '(u)' / 'Est. 5000 PF65 130' (source typo «57777» = 5 digits; parser JE_RE requires exactly 4 → missed; manual inspection confirms Gregorian=2017); KM# 406/407 legacy '2004' correct — «Note: Issued in 2006» is a Note line, not Date-column (convention: years only from date lines).

**Артефакты ×10 полей (all U+00BF, exact positions; repair rule r120 precedent):**
- KM# 383/385 series+series_en = '2004 Summer Olympics, Windsur¿ ng' (U+00BF @ pos 29 + space) → «Windsurfing» — unambiguous: source Obv/Rev «Four windsurfers… Eight windsurfers», 2004 Summer Olympics.
- KM# 550/553/555 series+series_en = '50th Anniversary or Reuni¿ cation of Jerusalem and 69th Anniversary of Israel' (U+00BF @ pos 25 + space) → «Reunification» — unambiguous: source Rev legend «REUNIFICATION OF JERUSALEM 50».
- Repair = mechanical U+00BF+space→«fi» (r120 KM# 1128 precedent), construct via chr(), no literal glyph in build source; post-repair artifact census across all fields = 0. Source typo «or» («50th Anniversary or Reuni…») preserved verbatim — source content, not extraction artifact (r120 «Corcorde» precedent). Same corrupted text exists in dump Subject lines (legacy builder copied verbatim) — fix repairs the extraction artifact only.

**Notes-пробел + решение ЗАПОЛНИТЬ → ИТОГ 125:** legacy notes=0/212 при наличии тиражных данных; конвенция: «Тираж N шт.» (75 файлов корпуса, IoM r120: 267/693; формат-прецедент alderney.json). Первичный single-line парсер (range 2001–2018) = **80** кандидатов + KM# 349 (расширение range → тираж 2,000) = 81; **multi-line-tolerant парсер (_r121_notes_probe.py) нашёл 125 реальных тиражей**: +34 multi-line «Proof like» строки (тираж на 3-й строке региона, напр. KM# 406 «JE5764-2004»/«(u) ProoÀ ike»/«1,200----40.00» → 1,200; KM# 344 → 1,653) + 10 «Sets only» строк (KM# 354/355/389/390/391/415/422/434/436/466 — sets-only НЕ исключаются на принципе: прецедент KM# 163a уже был в плане) + KM# 349. Верификация парсера: known-80 воспроизведены точно (0 missing, 0 token-mismatch); EST/DASH-исключения подтверждены (KM# 551 «Est. 5000», KM# 543 «Est.180» no-space → без notes); multi-number строки (KM# 467/491/507/511/525 «3,600 — — — 1,700 —», KM# 542 «589 — — — 4,000 —») → первый числовой токен после mint-кода = тираж (сверено с known-80). Все 125 = commemorative (circ=8 не тронуты); полный 125-row table с source-строками — r121_notes_out.txt (ground truth).

**Применение фиксов (_r121_fix.py — все assert GREEN):**
1. **Years×5**: before-mismatch assert против legacy (точные совпадения), целевые сеты через format_years. KM# 158 → '2001—2017' (контигный ряд, em-dash); KM# 159 → +2012; KM# 160a → +2012/2014; KM# 349 → '2000'; KM# 542 → '2015'.
2. **Артефакты×10**: U+00BF+пробел→«fi» через chr() (KM# 383/385 «Windsurfing», KM# 550/553/555 «Reunification»; source-typo «or» сохранён verbatim). Первый прогон упал на before-mismatch KM# 550.series (ожидаемая строка без пробела после ¿ — файл НЕ записан, запись в самом конце скрипта), исправлено и перезапущено.
3. **Notes×125**: hardcoded expectation-table (транскрибация из r121_notes_out.txt) + cross-check против свежего multi-line parse — парсер воспроизвёл все 125 значений точно; precondition legacy notes=="" для всех 125; fmt_mintage «Тираж N шт.» (напр. KM# 383 → «Тираж 2 800 шт.», KM# 542 → «Тираж 589 шт.»).
4. **Preservation**: 131 изменено / 81 deep-equal сохранено (уникальные ref = 5 years + 5 artifacts + 125 notes − пересечения 4 {KM# 349, 383, 385, 542}); changed-keys ⊆ {years, series, series_en, notes}; residual U+00BF=0 (ligscan до фикса: ровно 10 hits, U+00C0/U+FB01 отсутствуют).
5. **Сериализация**: byte-verified формула (indent=2, ensure_ascii=False, CRLF, trailing CRLF, no BOM); файл **81946 bytes** (было 79423), CRLF=2542 не изменился (контент внутри существующих строк), round-trip OK.
6. **Apply (_r121_apply.py)**: pre-state — обе bin-копии stale (pre-fix); hash-verified запись; все 3 директории идентичны sha256=**2efea1f5…**, по 142 json-файла в каждой.
7. **Verify rerun (_r121_verify.py с corrected-парсером: JE \d{4,5}, bare-JE ####(YYYY), (YYYY), range 2000–2018)**: **years ok=212 bad=0**, metal_en/nominal_en/bucket 212/212, artifact hits=0, key-order standard, notes=125; MINTAGE CENSUS 81 = known-80 + KM# 349 (новый парсер видит JE5761-2000); spot-check 383/385/550/553/555 — «Windsurfing»/«Reunification» на месте.
8. **Recount gate (_r121_recount.py)**: countries=142, entries=25248, filled=18915 (74.92%), errors=0; en nominal=19229, series=11318, metal=18375 — **точно базовая линия r120** (value-only фиксы, catalog_numbers не тронуты). **Smoke-gate НЕ запускался** (директива 2026-12-10).

**Probe-файлы:** _r121_probe1/2/3.py, _r121_fmt_probe.py, _r121_tail_probe.py, _r121_verify.py (parser обновлён на corrected-логику), _r121_defect_probe.py, _r121_series_probe.py, _r121_bareje_probe.py, _r121_convention_probe.py, _r121_artifact_probe.py, _r121_notes_probe.py (125-кандидатный парсер), _r121_fixprobe.py (re-derive years + evidence dump), _r121_ligscan.py (U+00BF/U+00C0/U+FB01 census); применение: _r121_fix.py, _r121_apply.py, _r121_recount.py. Outputs C:\Users\admin\AppData\Local\Temp\opencode\r121_{verify,defect,series,bareje,conv,artifact}_out.txt + r121_notes_out.txt (ground truth 125-row table), r121_fixprobe_out.txt, r121_ligscan_out.txt, r121_fix_out.txt, r121_verify_out2.txt, r121_apply_out.txt, r121_recount_out.txt. Ground truth anomalies: r121_verify_out.txt (до фикса), r121_verify_out2.txt (после — GREEN).

## Completed This Round (round 120)

### ✅ Round 120: ISLE OF MAN (new-country build из SCOWC 2001-Date → isle_of_man.json +693 записи: circ=87, comm=606) → стран **142** (+1), числитель **18915** (+693), покрытие working-tree **18915/25248 (74.9%)**, integrity 0

**Тип раунда — NEW-COUNTRY BUILD** (isle_of_man.json отсутствовал во всех трёх директориях → полный файл; прецеденты r110–r118). Секция IoM: START = «BRITISH DEPENDENCY» (L101820) + «DECIMAL COINAGE» (L101821) + «100 Pence = 1 Pound» (L101822); END-1 = «—3,375» (L106649), END = интро Израиля (L106650). Срез `lines[101819:106649]` = **raw 4830 строк**; NOISE удалил ровно **93** строки (indd-маркеры ×31 + PAGE-маркеры ×31 + колонтитулы «ISLE OF MAN NNN»/«NNN ISLE OF MAN» ×31) → **kept=4737**, marks=**695** KM#-чанков. Предшествующий хвост L101765–L101819 — Irish MINT/PROOF SETS (MS19–PS19), инертный, вне среза. Первый чанк — KM# 1036 PENNY (L101824); последний — KM# 1486.

**Пиннинг страниц:** sources — формат guernsey/cayman «стр. NNN–MMM» → **«стр. 701–732»**. Заголовок книги p.701 «ISLE OF MAN 701» L101764 (после PAGE 702-маркера L101763); последний заголовок «732 ISLE OF MAN» L106596 (после PAGE 733 L106595). PDF-страница = книжная + 1.

**Извлечение:** extract_fields probe3 (НЕ get_chunks): parse_date_line обрабатывает PM/var-токены между годом и тиражом; date-line кортеж = (year, mintage_token, is_est). Ветка paren-year `^\s*\((\d{4})\)\s+(.*)` — сработала ровно 1 раз (KM# 1554). Themed-чанков до drop: 458 (421 Subject + 37 Series-only), после drop KM# 1494a ×2 → **457**.

**ДУБЛИКАТ KM# 1494a ×2 — DROP BOTH (политика r23):** L105975 «KM# 1494a CROWN / 28.28 g., Silver / Subject: St. Patrick» + L105980 «KM# 1494a CROWN / 28.28 g., 0.925 Silver 0.841 oz. ASW / Rev: St. Patrick» — обе 2013, precious; KM# 1494b в секции НЕТ → неоднозначный дубль = ошибка источника (STATUS r23, строка 3772) → удалены ОБЕ записи: 695−2=**693**. Единственный дубль ref во всём срезе (ценз probe4 подтверждён byte-level).

**Аномалии (все верифицированы против сырых строк, все reparированы):**
- **KM# 1554** (палладий, L106227–L106232): единственная date-line-строка среза в скобочном году « (2014) 2,014 PF65 1,375 PF67 1,600» → ветка paren-year → years=2014, тираж 2,014 → notes «Тираж 2 014 шт.» (rock-solid основа: закоммиченные Falkland KM# 177/177a — идентичные строки).
- **KM# 1044 / KM# 1261** (5 POUNDS, L102514/L102523): металл «20.10 g., Virenium» — термина в METAL_ALT нет → пустой metal; пост-фикс metal='Virenium', ru «вирениум» (прецедент gibraltar.json). Классификация фиксом не меняется: KM# 1044 Subject «St. Patrick's Hymn» → COMM, KM# 1261 без темы → CIRC.
- **Артефакты лигатур** (U+00C0 ↔ «fl», U+00BF ↔ «fi»; конструкции через chr(), литеральных глифов в build-источнике нет): ценз артефактов в полях = ровно 5 полей. KM# 1390.1/1390.1a/1390.2 — механический U+00C0+пробел→«fl» РАБОТАЕТ (flight): «Concorde test flight, 40th Anniversary» / «Corcorde test flight, 40th Anniversary» (**опечатка источника «Corcorde» сохранена verbatim** — контент источника, не артефакт экстракции) / «40th Anniversary of test flight». KM# 1428 «Tra+U+00C0+ agar» — механическая замена даёт порядок f-l-a ≠ истинное Trafalgar (f-a-l) → **verified-parallel ремонт** по идентичному Subject KM# 1429 «Trafalgar, 200th Anniversary» (прецедент r113 CORRUPT/FIXED). KM# 1128 metal — U+00BF+пробел→«fi» ×2 → «Bi-Metallic Bronze finished base metal with a silver finished rotator on reverse», ru «биметалл: бронза и серебро». Пост-репайн ценз артефактов во всех хранимых полях = **0**.
- Мелочь индексов: 1-based строки дампа в ассертах build (KM# 1494a L105975/L105980; Virenium L102515/L102524; paren-year L106232) correspond to 0-based slice indices [105974, 105979] / [102514, 102523] / 106231 — расхождение поймано ассертом при первом прогоне и исправлено.

**Конвенции:**
- **PM-токен — НЕ mint mark** (прецеденты ascension + falkland_islands.json; легенда MINT MARKS в секции отсутствует — grep=0) → mints=[] у всех 693 записей, PM потребляется парсером без захвата. Коды (M)/(U)/(P) легенды CROWN SERIES L102537–L102542 — коды отделки (MATTE/SPECIAL UNCIRCULATED/PROOF), не дворы.
- **DENOM_TABLE (31 различных денoмов, все замаплены):** bare PENNY→«пенни»/"penny", POUND→«фунт»/"pound", CROWN→«крона»/"crown" (falkland); ANGEL→«ангел»/"angel", NOBLE→«нобл»/"noble" (**НОВЫЕ, без корпусного прецедента** — задокументированы здесь); 2 PENCE→«2 пенса», 5/10/20/50/60 PENCE→«N пенсов» с инвариантным en «N pence» (guernsey); 2 POUNDS→«2 фунта», 5 POUNDS→«5 фунтов» (falkland); 2 CROWNS→«2 кроны»/"2 crowns" (gibraltar), 13/32/64/100/130 CROWNS→«N крон» (генитив множественного после числительных ≥5); **«5 CROWN» ×5** (KM# 1064/1104/1173/1244/1541, genuine bullion 0.9999 Gold / 0.999 Silver) — источник печатает единственное число → ru «5 крон» (грамматическое множественное), en "5 crown" дословно fuente-faithful; дробные кроны «1/N кроны»/"1/N crown" (1/4, 1/2, 1/5, 1/10, 1/25, 1/32, 1/64 — falkland/gibraltar); дробные ангелы «1/N ангела»/"1/N angel" (**НОВЫЕ**: 1/4, 1/10, 1/20, 1/64 — генитив единственного числа после дроби, консистентно с кронами).
- **Металлы (27 различных после фиксов):** r77 generic — чистота пробы отбрасывается в ru и сохраняется в en (0.925 Silver → «серебро»/"0.925 Silver", 0.9999 Gold → «золото»/"0.9999 Gold"); Copper-Nickel → «медно-никелевый сплав (мельхиор)»; Copper Plated Steel → «сталь, плакированная медью»; Nickel-Brass → «никелевая латунь»; Titanium → «титан»; биметаллические шаблоны r77 корректны («биметалл: золото в центре, серебро в кольце» KM# 1486 NOBLE; «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце» ×3); «Copper-Nickel dark patina» → ru теряет дескриптор, metal_en хранит дословно (прецедент r113).
- **Subject → series/series_en** по r113 (`themed_source = subject if subject else series_raw`; comm-записи получают series=series_en=English verbatim по gibraltar; circ-записи без поля series). Полей `subject` в схеме нет.
- **Правило notes (r113):** notes='Тираж N шт.' iff `len(years)==1 and len(date_lines)==1` + числовой не-Est mintage-токен; очистка ведущего `^[\d,]+` run (KM# 1320.1 «30,000————16.00» → 30,000). Est.-токены (KM# 1490.1/1492/1532a/1533a и др.) → notes=''. Итого **notes=267** (266 probe3-кандидатов + KM# 1554).
- **Порядок каталога = порядок появления в дампе** (KM# 1941a L102405 — немонотонный, сохранён as-is; не сортировка).
- ISSUER: slug `isle_of_man` / «Остров Мэн» / «Isle of Man».

**Классификация:** precious metal | Subject | Series → commemorative; базовые металлы без темы → circulating. Итог: **circ=87, comm=606** (themed=457 + precious-plain=149). Ценз probe3 до drop: CIRC=87/COMM=608 — drop не менял классификацию (обе 1494a precious/COMM).

**Файл и запись:** serialize indent=2, ensure_ascii=False, CRLF, завершающий CRLF; формула byte-verify против закоммиченного iran.json GREEN до записи. **isle_of_man.json: 240131 bytes, sha256 9891a1bb…** — hash-verified одинаков во всех трёх директориях (src references + xaml-smoke bin + App bin Release). Guard whole-file: артефакты=0, CJK/Bengali=0, запрещённый токен=0. Round-trip parse GREEN.

**Верификация:** независимый `_r120_verify.py` — deep-equal spot-checks против raw-строк дампа для всех аномальных refs (KM# 1554/1044/1261/1128/1428+1429 parallel/1390.1/.1a/.2/1320.1/1531/1941a) GREEN; denom-пары ⊆ ALLOWED (31 пар); metal_en ⊆ EN_FORMS (27 форм); years-format regex GREEN; notes-format regex GREEN; uniqueness 693 GREEN.

**Smoke-gate НЕ запускался** по директиве 2026-12-10 (интерфейс/бэкенд-тесты при добавлении каталога не запускаются). Recount — единственный integrity-гейт: **GREEN**: countries=142 entries=25248 filled=18915 (74.9%) errors=0; en nominal=19229 (+693), series=11318 (+457), metal=18375 (+693) — дельты против r119 baseline точные.

**Commit:** явные пути (docs/STATUS.md + isle_of_man.json в src references; tools/catpdfs gitignored, bin-директории gitignored per r114/r116/r117). Push в origin/main.

**Следующая секция SCOWC — ISRAEL** (интро L106650 «The state of Israel…», книжная p.732+); проверить наличие israel.json по протоколу new-country → build либо merge.


## Overnight changes (Commons crawler, committed `0d30d57`)

За ночь фоновый конвейер Commons-краулера добавил/обновил файлы справочников (метки 10.12 01:16–06:21); верифицированы и закоммичены отдельным коммитом `0d30d57`:
- **+5 файлов схемы Commons** (прецедент armenia.json): ancient_rome.json (5233+5 записей, 1.5 МБ), austria_hungary.json (76), bosnia_and_herzegovina.json (7), british_malaya.json (5), ceylon.json (1). Записи: nominal/years/obverse_url/reverse_url — автоматически из категорий Wikimedia Commons; без catalog_numbers и металлов.
- **4 изменённых файла**: bulgaria/canada — injection obverse_url/reverse_url в 4 circulating-записи каждый (счётчики не изменились); algeria/belgium — только переформатирование (семантических diff нет).
- **Покрытие**: знаменатель +5327 image-only записей → **15122/21135 = 71%** (числитель не изменился — данные справочника не потеряны). Метрика теперь смешивает KM#-записи и авто-генерированные image-записи; при отчётах указывать оба числа.
- **Smoke**: countries=110 entries=21135 errors=0, exit=0 (после перезапуска локального бэкенда run.py 127.0.0.1:8300 — за ночь он не работал; первый прогон упал на DELETE /coins/{id} connection-refused, к данным отношения не имеет). Бэкенд перезапущен в фоне (PID 24220).
- **Флаги**: у Боснии теперь ДВА файла (bosnia_herzegovina.json reference-схема + bosnia_and_herzegovina.json Commons-схема, пересечения catalog_numbers нет) — решение о слиянии/переименовании за пользователем. URL-спотчек: 3/4 = 200, один 429 (временный rate-limit commons).
- Ещё 5 файлов с обновлёнными метками (austria/argentina/abkhazia/albania/andorra) байтово идентичны HEAD под нормализацией git — действий не требуют.



## Completed This Round (round 119)

### ✅ Round 119: IRELAND (additive merge из SCOWC 2001-Date → ireland.json +44 записи: circ=8→9, comm=6→49) → стран **141** (+0), числитель **18222** (+44), покрытие working-tree **18222/24555 (74.2%)**, integrity 0

**Тип раунда — ADDITIVE MERGE** (прецедент r93 ESTONIA `4ad6d35`): ireland.json присутствовал во всех трёх директориях и tracked в git → merge, не build. Legacy-файл: 5046 bytes, sha256 7b134d46… (идентичен во всех трёх директориях), построен из ru.wikipedia «Монеты евро Ирландии» + OpenNumismat ×2; circulating=8 (KM#32–39/47–51, деномы «€0,NN», годы 2002—2017, объединённые refs вида «KM# 35; KM# 47»), commemorative=6 (KM#53/62/71/84/88 + M05 2019 «Дойл Эрен» с пустым catalog_numbers). Формат: **indent=1, ensure_ascii=False, CRLF, без завершающего переноса** — round-trip byte-identical репродукция проверена до записи. Файл после merge: **24235 bytes, sha256 7ca2402e…** (одинаков во всех трёх директориях, hash-verified).

**Секция IRELAND:** START = интро «Ireland, which occupies fi ve-sixths of the island of Ireland...» (L101152; заголовок страны в дампе отсутствует — секция начинается сразу интро-абзацем после KM#177 Иордании); END = «BRITISH DEPENDENCY» + «DECIMAL COINAGE» (L101820–L101821, header-only start Isle of Man — KM#1036 PENNY Elizabeth II triskeles). Срез lines[101151:101819] = **raw 668 строк**; NOISE удалил ровно **8** строк (4 indd-маркера + 4 PAGE-маркера) → **filtered=660**. Структура дампа: интро (L101152–L101157: площадь 27 136 sq. mi / 70 280 sq. km, население 4.3 млн, столица Дублин; principale — сельское хозяйство и молочное скотоводство; экспорт мяса/животных/молочных продуктов/текстиля) + REPUBLIC (L101158) / EURO COINAGE (L101159) / European Union Issues (L101160) + circulating KM#32–51 + памятные KM#53–92 + MINT SETS (L101736) + PROOF SETS (L101798). Секции MINT MARKS в срезе НЕТ. Таблицы инертны: 0 матчей YEAR_RE/DATE_LINE_RE в табличных регионах.

**Извлечение:** **61 чанков / 61 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. DENOM-ценз: 10 EURO ×17, 20 EURO ×11, 15 EURO ×10, 2 EURO ×7, 10/20 EURO CENT ×2, 50 EURO CENT ×2, 100 EURO ×2, bare EURO ×2 (KM#38/50), 2/5 EURO CENT ×1 каждый, bare EURO CENT ×1 (KM#32) — все редкие денoмы принадлежат SKIP-чанкам, на новые записи не влияют. METAL-ценз: 0.925 Silver ×28, 0.999 Gold ×14, Bi-Metallic Nickel-Brass center in Copper-Nickel ring ×7, Brass ×6, Copper Plated Steel ×3, Bi-Metallic Copper-Nickel center in Brass ring ×2, Copper-Nickel ×1. Классификация: circ=13 (KM#32–39/47–51 + KM#48), comm=48 (precious 42 + CuNi KM#40 «Special Olympics» + биметаллические памятные KM#53/62/71/84/88).

**SKIP-набор (17 refs — уже присутствуют в legacy, дублей catalog_numbers нет):** circulating KM#32–39/47–51 (12 refs в 8 записях) + commemorative KM#53/62/71/84/88. **NEW-набор (44):** circ KM#48 (Brass, «€0,20»/"20 euro cents", 2007—2017, dl=18 → notes пустой) + comm 43: серебро ×28 (KM#41/42/44/45/52/54/56/58/60/63/64/65/67/68/70/72/75/77/78/80.1/80.2/81/83/85/86/87/89/90), золото ×14 (KM#46/55/57/59/61/66/69/73/74/76/79/82/91/92), мельхиор ×1 (KM#40 «Special Olympics» 2003). Все 61 чанков SCOWC представлены в файле: 17 skip + 44 новых; каталожных номеров в файле 13→57.

**Merge-паттерн (прецедент r93):** существующие записи сохранены byte-identically — deep-equal assert при re-parse (circulating[:8], commemorative[:6]); удаления git-diff — только метаданные-строки (границы массивов circ/comm/sources + unstructured_notes), ни одна legacy-запись не изменена. Новые записи — по текущему стандарту дома: CIRC_K = nominal/nominal_en/years/mints/metal/metal_en/catalog_numbers/notes; COMM_K = nominal/nominal_en/[series/series_en]/years/mints/metal/metal_en/catalog_numbers/notes (смешанный порядок ключей в одном файле допустим — прецедент r93). Sources: legacy 3 строки сохранены verbatim в начале, SCOWC-строка добавлена четвёртой («Standard Catalog of World Coins 2001-Date, 13th edition (Krause Publications, 2019) — локальный текстовый дамп scowc_2001_p.txt, секция IRELAND (L101152–L101819)»).

**Конвенции деномов (новые, этот раунд):** N EURO → «N EUR»/«N euro» (прецедент r93 estonia/austria.json; en — faithful lowercase, написание источника SCOWC); KM#48 «20 EURO CENT» → «€0,20»/"20 euro cents" (корпусная cent-конвенция andorra/austria/belgium/croatia/cyprus + legacy KM#36 «€0,20» того же файла). Металлы r77: 0.925 Silver → «серебро», 0.999 Gold → «золото» (пробирный префикс срезан, metal_en дословно), Copper-Nickel → «медно-никелевый сплав (мельхиор)», Brass → «латунь».

**Тираж-notes — 39:** правило r93 — note только при единственной date-line с не-«—» токеном. KM#40 (dl=2: оборот «2003 35,000» + proof «2003 25,000 PF63»), KM#79/KM#80.1/KM#83 (токен «—») → notes пустые; KM#48 (dl=18 — многолетний оборотный выпуск) → notes пустой. Итог 39+5=44 ✓. **KM#80.1/KM#80.2** — две отдельные записи «James Joyce» 2013 10€ серебро (Notes источника различаются: incorrect/corrected quote на реверсе; у KM#80.1 тираж «—», у KM#80.2 10 000).

**Пустые Subject ×7** (KM#52/64/68/72 — 15 EUR серебро; KM#69/73/74 — 20 EUR золото): в чанках нет строки Subject → series отсутствует (CIRC_K-порядок, прецедент r93 themeless-comm KM#50/55/56); темы из Obv/Rev в series НЕ промоутятся (интерпретация сверх экстракции) — задокументированы в unstructured_notes: KM#52 «Ivan Mestroviae's Seated Woman» (совместный выпуск Ирландия/Хорватия, Note источника), KM#64 «Foal and mare», KM#68 «Salmon», KM#72 «Wolfhounds», KM#69 «Celtic Cross», KM#73 «Irish Monastic Art»/«Book of Kells», KM#74 «Michael Collins».

**Source-faithful написания (verbatim, не редактируются):** KM#75 Subject «Micahel Collins» — опечатка источника (та же тема, что золотой KM#74); KM#70 Subject «Jack B. Yates» — написание источника (известный художник — Jack B. Yeats; перенос строки «Subject: Jack / B. Yates» склеен экстрактором); U+2019 в series/series_en KM#65/KM#66 «The President's Award - Gaisce» — легитимный апостроф (прецедент r93 egypt.json).

**АРТЕФАКТЫ:** ценз секции U+2014 ×321 / U+2019 ×6 / U+FB01 ×2 / U+00BF ×1 / U+00C0 ×1. Локализация: U+00BF L101431 (Rev-текст KM#52 — слово modified с артефактом вместо лигатуры fi), U+00C0 L101454 (Rev-текст — артефакт внутри слова), U+FB01 L101737/L101799 (заголовки таблиц MINT SETS/PROOF SETS — слово Identification с лигатурой fi) — все ВНЕ извлекаемых полей; artifact-scan новых записей = 0. **Инертные running headers:** «698 IRELAND REPUBLIC» (L101314), «IRELAND REPUBLIC 699» (L101489), «700 IRELAND REPUBLIC» (L101590) — не матчат NOISE-regex (суффикс/префикс REPUBLIC), в поля не попадают, задокументированы. **Невидимые строки:** 2 year-start строки не видны DATE_LINE_RE («2006 Proof 5,000» L101331 → чанк KM#37 SKIP; «2007 Special Unc. 35,000» L101435 → чанк KM#53 SKIP) — обе в skip-чанках; независимая проверка _r119_invis: vis==dl во всех NEW-чанках, unmatched year-lines в NEW = 0.

**Legacy M05:** запись «100 лет со дня первого заседания Дойл Эрен» (2019, пустой catalog_numbers) — сохранена без изменений и заморожена; SCOWC-секция заканчивается 2017 (KM#92 последний), записи 2019 в ней нет; задокументировано в unstructured_notes.

**Гейты:** coverage recount: стран **141** (+0), entries **24555** (+44), числитель **18222** (+44), покрытие **18222/24555 = 74.21% ≈ 74.2%**; errors=0. Smoke-gate НЕ запускался по директиве пользователя (2026-12-10: интерфейс/бэкенд-тесты при добавлении/исправлении каталога не запускаются); recount сохранён как гейт целостности данных. en nominal=**18536** (+44), series=**10861** (+36 — из 44 новых series_en имеют 36; KM#48 и 7 пустых Subject без него), metal=**17682** (+44). Apply: hash-verified запись во все три директории (REFS + xaml-smoke bin + win-x64 bin), sha256 7ca2402e… одинаков; re-parse по каждой директории: circ=9/comm=49/sources=4, legacy deep-equal preserved.

**Верификация:** merge part-1 — захардкоженные EXPECT-таблицы из вывода пробы (bounds start_i==101151/end_i==101819, raw==668/filtered==660, 61 чанков + точный порядок refs, DENOM/METAL-счётчики, классификация 13/48, partition SKIP/NEW, 39 тираж-notes ref→token) + spot-checks против сырого источника (KM#48/KM#40/KM#65/KM#66 U+2019/KM#75 опечатка/KM#70 Yates — подтверждены повторным чтением L101536–L101557); apply — pre-state hash всех трёх директорий, format round-trip byte-identical, baseline-ассерты, collision-check (string+token), guards (артефакты/CJK-Bengali/запрещённый токен/пустые поля/глобальные дубль-refs), re-parse preservation. Независимая проверка _r119_invis GREEN.

**Следующая секция SCOWC:** ISLE OF MAN («BRITISH DEPENDENCY»/«DECIMAL COINAGE» L101820, header-only start — интро нет; KM#1036 PENNY Elizabeth II triskeles). Проверить наличие isle_of_man.json → new-country build либо merge. Интерфейс/бэкенд-тесты не запускать (директива).


## Completed This Round (round 118)

### ✅ Round 118: IRAQ (new-country build из SCOWC 2001-Date → iraq.json создан, +3 записи: circ=3, comm=0) → стран **141** (+1), числитель **18178** (+3), покрытие working-tree **18178/24511 (74.2%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r111 HONDURAS / r112 HONG KONG / r113 HUNGARY / r114 ICELAND / r116 INDONESIA / r117 IRAN): iraq.json отсутствовал во всех трёх директориях (glob = 0 файлов, git ls-files = 0) → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (byte-verified репродукция формулы против iran.json до записи; round-trip parse == объект). Top-level key-порядок как у iran/indonesia/hungary: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes. Файл: 8529 bytes, sha256 7ebbe326… (одинаков во всех трёх директориях, hash-verified). ISSUER: конвенция r89/r91 (официальное полное ru + общепринятая короткая en; прецеденты egypt/timor_leste/ethiopia/iran r117): интро «The Republic of Iraq» → issuer_ru = «Республика Ирак», issuer_en = «Iraq»; issuer = slug «iraq».

**Секция IRAQ:** START = интро «The Republic of Iraq, historically known as Mesopotamia...» (L101098); END = интро Ирландии «Ireland, which occupies fi ve-sixths of the island of Ireland...» (L101152). Срез lines[101097:101151] = **raw 54 строк**; NOISE_IQ удалил ровно **3** строки (двойной indd-маркер L101122 + PAGE-маркер «===== PAGE 698 =====» L101123 + блуждающий заголовок следующей страны «IRELAND REPUBLIC 697» L101124, аналог r116/r117) → **filtered=51**. Структура дампа: интро (L101098–L101121: площадь 167 925 sq. mi / 434 920 sq. km, население 19 млн, столица Багдад; экономика — сельское хозяйство и нефть, до войны с Ираном 1980 года нефть = 94% экспорта; Месопотамия — колыбель Шумера/Ассии/Вавилонии/Парфии/Персии и библейских городов Ур/Ниневия/Вавилон; завоевания Кира Великого/Александра Македонского/арабов, Багдад — столица халифата; Сулейман Великолепный 1534, Османская империя до 1623, затем 1638–1917; мандат Лиги Наций 1920, королевство 1922 (династия Хашимитов), независимость 1932; революция 14 июля 1958 → республика) + MONETARY SYSTEM (L101125–L101131: Falus/Fulus, Fals/Fils, Falsa; «50 Fils = 1 Dirham», «200 Fils = 1 Riyal», «1000 Fils = 1 Dinar (Pound)» — информационный текст, не извлекается) + REPUBLIC / DECIMAL COINAGE (L101132–L101133) + 3 KM#-чанка оборота. Секции MINT MARKS и хвостовых таблиц в срезе НЕТ — секция Ирака завершается сразу перед интро Ирландии.

**Извлечение — кастомный IRAQ_DL_RE (5 групп):** формат date-lines «AH1425-2004» — AH-год + дефис + AD-год (новый формат относительно Ирана r117 со скобочным AD). Regex: `(?<![0-9A-Za-z])(SH|AH)\s*(\d{4})(?:\s*[-–—]\s*((?:19|20)\d{2}))?(?:\s+\(([a-z]{1,2})\))?\s+(—|[\d,]+)` — группы: префикс SH/AH / год AH / AD после дефиса (опц.) / маркер двора (опц.) / токен. Итог: **3 чанка, 3 уникальных refs (0 дублей)** (KM#175/176/177), каждый ref — ровно 1 raw KM# header line; **3 date-lines** = 3 raw SH/AH-вхождения в filtered-тексте (полнота захвата). Baseline DENMARK_DL_RE согласован: матчит «2004» после дефиса (lookbehind блокирует «1425» после буквы H) → тот же результат, год 2004 у всех трёх refs — согласование задокументировано; авторитетен IRAQ_DL_RE (явно фиксирует AH-префикс).

**ДАТИРОВКА:** каталог печатает обе нотации явно («AH1425-2004») → AD-значение авторитетно из источника, вывод SH+621 не требуется (AH1425 ≈ 2004 CE — согласуется с печатным AD). Первичная экстракция YEAR_RE пуста для всех 3 чанков (date-lines начинаются с AH) → годы из date-line кортежей: [2004] у каждой записи; format_years([2004]) = «2004».

**Классификация:** circulating=3 — базаметалльные выпуски без Subject/Series. commemorative=[] пустой список (хорошо аттестован в корпусе: haiti/iceland/libya/saudiarabia/timor_leste и др.). Все записи — plain 8-ключевая схема (nominal/nominal_en/years/mints/metal/metal_en/catalog_numbers/notes). Порядок каталога сохранён verbatim (175, 176, 177 — монотонен здесь).

**ДЕНОМЫ — конвенция «динар»** (прецедент serbia.json: «5/10/20/1000/5000/10000 динаров» — генитив множественного числа после числительных; libya.json аттестует дробную форму «1/4 динара»/"1/4 dinar"): мужской род ru; 25/50/100 DINARS → «25 динаров»/«50 динаров»/«100 динаров»; en — источник печатает множественное число «DINARS» → "25 dinars"/"50 dinars"/"100 dinars" (сербская en-форма «N dinara» — частный случай транслитерации сербского родительного падежа, для Ирака не переносится).

**Металлы:** r77 generic без METAL_FIX — Copper Plated Steel ×1 (KM#175) → «сталь, плакированная медью» (прецеденты andorra/barbados/austria/azerbaijan); Brass Plated Steel ×1 (KM#176) → «латунированная сталь» (прецеденты barbados/azerbaijan); Stainless Steel ×1 (KM#177) → «нержавеющая сталь» (прецеденты bangladesh/bolivia). metal_en дословно с нормализацией пробелов. KM#177: описание Edge перенесено на следующую строку («Edge:» / «Reeded») — экстрактор корректно обрывает металл на «Edge:».

**notes=0:** все 3 date-lines имеют токен «—» → notes пустые у всех записей (locked-логика). **mints=[]** у всех 3 записей: легенды MINT MARKS в секции НЕТ; в date-lines нет ни знаков монетного двора, ни инициалов.

**Source-faithful написания (verbatim, не редактируются):** опечатки интро «fl ourishing» (L101105, разрыв лигатуры fi), «Magnifi cent» (L101113), «in1534» (L101114, слитно), «Ninevehand» (L101107, опечатка вместо Nineveh and) — все в интро, не извлекаются в хранимые поля → инертны, задокументированы.

**АРТЕФАКТЫ:** не-ASCII кодпоинты в сыром срезе — только легитимная пунктуация: U+2014 ×6 (em-dash в date-lines и интро), U+2018 ×1 + U+2019 ×1 (кавычки-ёлочки вокруг фразы «land between the rivers» L101110). Кодпоинты U+00C0/U+00BF/U+FB01 в срезе ОТСУТСТВЮТ → census собранного файла нулевой. Guard prose-only (issuer_ru/issuer_en/sources/unstructured_notes): 0 артефактов/CJK/Bengali/запрещённых токенов.

**Гейты:** coverage recount: стран **141** (+1), entries **24511** (+3), числитель **18178** (+3), покрытие **18178/24511 = 74.16% ≈ 74.2%**; errors=0. Smoke-gate НЕ запускался по директиве пользователя (2026-12-10: интерфейс/бэкенд-тесты при добавлении/исправлении каталога не запускаются); recount сохранён как гейт целостности данных. Apply: hash-verified запись во все три директории (REFS + xaml-smoke bin + win-x64 bin), счётчики файлов 140→141 в каждой, sha256 7ebbe326… одинаков.

**Верификация:** независимый verify (_r118_verify.py, без импорта build-логики) — захардкоженная ground-truth таблица всех 3 записей (nominal/years/metal из вывода пробы, НЕ из conventions-библиотек) + независимая re-экстракция секции → deep-compare идентичен; schema plain(8)=3, commemorative=[], 3 уникальных refs, пустых nominal/years/metal нет; формат canonical indent=2/CRLF/trailing-CRLF byte-verified. Verify поймал собственную багу (repro.decode на str — исправлено, повторный прогон GREEN).

**Следующая секция SCOWC:** IRELAND (интро L101152 «Ireland, which occupies fi ve-sixths of the island of Ireland...») → EURO COINAGE / European Union Issues (KM#32 EURO CENT...). Проверить наличие ireland.json → new-country либо merge. Интерфейс/бэкенд-тесты не запускать (директива).


## Completed This Round (round 117)

### ✅ Round 117: IRAN (new-country build из SCOWC 2001-Date → iran.json создан, +28 записей: circ=16, comm=12) → стран **140** (+1), числитель **18175** (+28), покрытие working-tree **18175/24508 (74.2%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r111 HONDURAS / r112 HONG KONG / r113 HUNGARY / r114 ICELAND / r116 INDONESIA): iran.json И persia.json отсутствовали во всех трёх директориях (glob = 0 файлов, git ls-files = 0) → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (byte-verified репродукция формулы до записи; round-trip parse == объект). Top-level key-порядок как у indonesia/hungary: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes. Файл: 19284 bytes, sha256 e66c426d… (одинаков во всех трёх директориях, hash-verified). ISSUER: конвенция r89/r91 (официальное полное ru + краткая en; прецеденты egypt/timor_leste/ethiopia): issuer_ru = «Исламская Республика Иран», issuer_en = «Iran»; issuer = slug «iran».

**Секция IRAN:** START = интро «The Islamic Republic of Iran, located between the Caspian Sea...» (L100886); END = интро Ирака «The Republic of Iraq, historically known as Mesopotamia» (L101098). Срез lines[100885:101097] = **raw 212 строк**; NOISE_ID удалил **3** строки (двойной indd-маркер L100975 + PAGE-маркер «===== PAGE 697 =====» L100976 + блуждающий колонтитул «696 IRAN» L100977, аналог r109/r112/r113/r116) → **filtered=209**. Структура дампа: интро (L100886–L100894: площадь 636 296 sq. mi / 1 648 000 sq. km, население 59.7 млн, столица Тегеран; экспорт нефти/ковров/сельхозпродуктов; 22 марта 1935 Persia→Iran; 1979 — свержение монархии, исламская республика) + COIN DATING (L100895–L100901: мусульманский лунный календарь до 21 марта 1925 AD → солнечная нотация SH; монархический календарь MS2535 принят 1976, оставлен 1978 = MS2537) + MONETARY SYSTEM «20 Shahis = 1 Rial (100 Dinars)» (L100902–L100903) + ISLAMIC REPUBLIC / MILLED COINAGE (L100904–L100905) + 9 KM#-чанков оборота + REFORM COINAGE (L100984, между KM#1283 и KM#1270) + 18 KM#-чанков реформы + BULLION COINAGE «Issued by the National Bank of Iran» (L101090–L101091) + KM#1250.2. Секции MINT MARKS и хвостовых таблиц в срезе НЕТ — секция Ирана завершается сразу перед интро Ирака.

**Извлечение — кастомный IRAN_DL_RE (5 групп):** DENMARK_DL_RE-базлайн НЕ работает для Ирана: его date-lines начинаются с префиксов SH/AH (год по хиджре), а не с AD-года; baseline-прогон даёт пустые date_lines у 4 refs (1260/1261.2/1262/1250.2 — bare-SH строки). Кастомный regex: `(?<![0-9A-Za-z])(SH|AH)\s*(\d{4})(?:\s*\(((?:19|20)\d{2})\))?(?:\s+\(([a-z]{1,2})\))?\s+(—|[\d,]+)` — группы: префикс SH/AH / год SH-AH / AD в скобках (опц.) / маркер двора (опц.) / токен (em-dash или число). КРИТИЧНО: AD-группа = `(?:19|20)\d{2}` (4-значный AD), не `\d{4}` (6 знач. — баг пробы, исправлен до build; при баге матчились только 8/53 bare-SH строк). Итог: **28 чанков, 28 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line; **53 date-lines** = 53 raw SH/AH-вхождений в filtered-тексте (полнота захвата).

**ДАТИРОВКА SH/AH:** все date-lines начинаются с SH или AH. Форматы: bare «SH1380 — — — …» (без AD), скобочный без пробела «SH1382(2003)», скобочный с пробелом «SH1386 (2007)». Вывод AD = SH + 621 верифицирован самим каталогом: все скобочные пары SH удовлетворяют ему, КРОМЕ одной — KM#1271 «SH1387 (2009)» (ожидаемо SH1388; опечатка источника: дубль SH1387 с AD 2008/2009 в одной монете) → использован скобочный AD как авторитет. Единственная AH-строка: KM#1270 «AH1387 (2008)» — AH1387 соответствовал бы 1967, но скобочный AD = 2008 (= SH1387+621); источник напечатал AH вместо SH → захвачено префикс-группой, использован скобочный AD 2008. Bare-SH строк ровно 8 (KM#1260 ×2, KM#1261.2 ×2, KM#1262 ×2, KM#1250.2 ×2) → AD выводится как SH+621. Первичная экстракция YEAR_RE пуста для всех 28 чанков (YEAR_RE матчит только AD-годы в начале строки; date-lines Ирана начинаются с SH/AH) → годы построены из date-line кортежей (assert: c['years']==[] для всех).

**Классификация:** circulating=16 — базаметалльные выпуски без Subject/Series. Commemorative=12 = **themed 11** (Subject-чанки) + **precious-but-untouched 1** (KM#1250.2 «1/2 AZADI», 0.900 Gold, БЕЗ Subject/Series → 8-ключевая схема в comm по прецеденту ghana.json KM#43–46 / r102 build). Порядок каталога немонотонен по номерам KM (1260, 1266, 1261.2, 1267, 1262, 1268, 1282, 1269, 1283 | реформа: 1270, 1271, 1281, 1285, 1272, 1274, 1275, 1284, 1286, 1287, 1276, 1278, 1288, 1277, 1279, 1280, 1289, 1290 | BULLION: 1250.2) — сохранён verbatim (прецедент ecuador/hungary/indonesia). Схемы: plain 8-ключевая ×17 (circ 16 + KM#1250.2), themed 10-ключевая ×11 (+series/series_en после nominal_en; series==series_en English verbatim — строк Series: в секции НЕТ, locked-конвенция r112/r113).

**ДЕНОМЫ — конвенция «риал»** (tiebreaker ru.wikipedia/visitiran.ir): мужской род ru; после числительных ≥5 → генитив множественного числа «N риалов» (аттестация «250, 500, 1 000, 2 000 и 5 000 риалов»); en «N rials». Номиналы: 50/100/250/500/1000/2000/5000/10000 RIALS. Дробный номинал KM#1250.2 «1/2 AZADI» → «1/2 азади»/"1/2 azadi" (дробные цифры и слэш дословно, имя существительное переведено; прецеденты israel/brunei/egypt). Тысячный разделитель в номиналах отсутствует (источник печатает целые).

**Металлы:** Copper-Nickel ×12 → «медно-никелевый сплав (мельхиор)» (r77 generic); Aluminum-Bronze ×11 → «алюминиевая бронза» (r77; прецедент r116 indonesia); Brass ×1 (KM#1275) → «латунь»; Bi-Metallic Copper-Nickel center in Brass ring ×1 (KM#1262) → «биметалл: медно-никелевый сплав (мельхиор) в центре, латунь в кольце» (generic полон; прецеденты bahrain/bulgaria/botswana); Bi-Metallic Aluminum-Bronze center in Copper-Nickel ring ×1 (KM#1269) → «биметалл: алюминиевая бронза в центре, медно-никелевый сплав (мельхиор) в кольце» (generic полон; прецеденты finland/georgia); 0.900 Gold ×1 (KM#1250.2) → «золото» (пробирный префикс срезан core-regex; metal_en дословно «0.900 Gold» — прецедент aruba.json). **METAL_FIX:** Aluminum-Brass ×1 (KM#1272) → «алюминиевая латунь»/"Aluminum-Brass" — generic-путь неточен (translate_metal_ru матчит подстроку brass раньше составных альтернатив и теряет aluminum); прецедент niue.json L2033–2034. metal_en = whitespace-normalized verbatim для всех 7 металлов.

**notes=2 (тиражи):** KM#1285 (500 RIALS, 2011) → «Тираж 50 000 000 шт.»; KM#1286 (1000 RIALS, 2011, themed «15 Shaaban») → «Тираж 60 000 000 шт.» — единственная date-line + единственный год + числовой токен колонки Mintage (locked-логика). У остальных date-lines токен «—» → notes=''. **mints=[]** у всех 28 записей: легенды MINT MARKS в секции НЕТ; в date-lines нет ни знаков монетного двора, ни инициалов. Описания содержат «Mint: Tehran» (KM#1266/1267/1268/1269/1282/1283/1284/1285/1286/1290) — текст описания, не легенда маркеров; в mints не захватывается.

**Source-faithful написания (verbatim, не редактируются):** KM#1260 Subject «Shrine of Hazrat Masumah» (написание Masumah источника); KM#1285 Obv «Vlaue» (опечатка Value — в описании, не хранится); KM#1275 Rev «Kaaba Cubus» и KM#1286 Rev «Dafoldills» (описания). Note-строка KM#1261.2 «Note: Thick denomination and numerals» экстрактором не захватывается (notes хранит только тираж) — задокументировано, на years не влияет (date-lines чанка bare-SH 1380/1382 → 2001/2003).

**АРТЕФАКТЫ:** в срезе кодпоинт U+00C0 ×6 — все в Rev-описаниях (KM#1262/1268/1282 и KM#1281 — слово Flower; KM#1269/1283 — Flowers); описания Obv/Rev НЕ извлекаются в хранимые поля → инертны, задокументированы. Кодпоинт U+00BF ×1 — в Subject KM#1284 «National Statistical Of[U+00BF] ce, 75th Anniversary» (слово Office с артефактом вместо лигатуры fi) → хранится verbatim в series/series_en (прецедент sierraleone.json — поля данных сохраняют артефакты дословно). В собранном файле: U+00BF ровно ×2 (series + series_en KM#1284), U+00C0 ×0, U+FB01 ×0 — точный census assert.

**Guard:** prose-only скан (issuer_ru/issuer_en/sources/unstructured_notes) — 0 артефактов/CJK/Bengali/запрещённых токенов; data-fields exempted по прецеденту sierraleone/eqg (U+00BF в KM#1284 series — легитимный verbatim). Whole-file census подтверждён независимым verify.

**Гейты:** coverage recount: стран **140** (+1), entries **24508** (+28), числитель **18175** (+28), покрытие **18175/24508 = 74.16% ≈ 74.2%**; errors=0. Smoke-gate запущен ДО директивы пользователя (интерфейсные тесты) и GREEN, exit=0: `ReferenceWindow OK countries=140 entries=24508 errors=0` — en nominal=**18489** (+28), series=**10825** (+11), metal=**17635** (+28) от базовой линии r116 (18461/10814/17607); дельты совпали точно (все 28 записей имеют nominal_en/metal_en; 11 themed — series_en). Apply: hash-verified запись во все три директории (REFS + xaml-smoke bin + win-x64 bin), счётчики файлов 139→140 в каждой, sha256 e66c426d… одинаков. **ДИРЕКТИВА 2026-12-10: при добавлении/исправлении каталога интерфейс/бэкенд-тесты НЕ запускаются** — smoke-gate исключён из пайплайна начиная с round 118 (IRAQ); recount остаётся.

**Верификация:** независимый verify (_r117_verify.py) — захардкоженная ground-truth таблица всех 28 записей (nominal/years/metal/series/notes из вывода пробы, НЕ из conventions-библиотек) + независимая re-экстракция секции → deep-compare идентичен; schema plain(8)=17/themed(10)=11, 28 уникальных refs, пустых nominal/years/metal нет; формат canonical indent=2/CRLF/trailing-CRLF byte-verified. Verify поймал собственную ошибку таблицы (KM#1262 years: непрерывные [2002,2003] → «2002—2003» em-dash, а не запятая) — build был прав, таблица исправлена; повторный прогон GREEN.

**Следующая секция SCOWC:** IRAQ (интро L101098 «The Republic of Iraq, historically known as Mesopotamia») → IRELAND (L101152) → ISLE OF MAN (L101764+). Проверить наличие iraq.json/ireland.json → new-country либо merge. Интерфейс/бэкенд-тесты не запускать (директива).


## Completed This Round (round 116)

### ✅ Round 116: INDONESIA (new-country build из SCOWC 2001-Date → indonesia.json создан, +14 записей: circ=10, comm=4) → стран **139** (+1), числитель **18147** (+14), покрытие working-tree **18147/24480 (74.1%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r111 HONDURAS / r112 HONG KONG / r113 HUNGARY / r114 ICELAND): indonesia.json отсутствовал во всех трёх директориях (glob = 0 файлов) → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (byte-verified репродукция формулы до записи; round-trip parse == объект). Top-level key-порядок как у iceland/hungary: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes. Файл: 10033 bytes, sha256 5bbe5af1… (одинаков во всех трёх директориях, hash-verified).

**Секция INDONESIA:** START = интро «The Republic of Indonesia, the world's largest archipelago...» (L100761); END = интро Ирана «The Islamic Republic of Iran, located between the Caspian Sea...» (L100886). Срез lines[100760:100885] = **raw 125 строк**; NOISE_ID удалил **3** строки (indd-маркер L100826 + PAGE-маркер «===== PAGE 696 =====» L100827 + блуждающий колонтитул следующей страны «IRAN 695» L100828, аналог r109/r112/r113) → **filtered=122**. Страницы дампа: **695–696**. Структура дампа: интро (L100761–L100774, архипелаг 17508 островов, площадь/население, столица Джакарта, экспорт нефти/лесины/резины/кофе; упоминание отдельных серий West Irian и Riau Archipelago) + MONETARY SYSTEM «100 Sen = 1 Rupiah» (L100775–76) + заголовки «REPUBLIC»/«STANDARD COINAGE» (L100777–78) + 14 KM#-чанков. Секции MINT MARKS и хвостовых таблиц (MINT/PROOF SETS) в срезе НЕТ — секция Индонезии завершается сразу перед интро Ирана. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **14 чанков, 14 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line.

**Классификация:** circulating=10 — базовые металлы без Subject/Series: Aluminum ×7 (KM#60/61/66/67/71/72/73), Aluminum-Bronze ×1 (KM#59), Nickel Plated Steel ×2 (KM#70/74). Commemorative=4 — все precious И themed через Subject: 0.925 Silver ×2 (KM#64/68) + 0.999 Gold ×2 (KM#65/69). Themed=4, plain-comm=0. Порядок каталога немонотонен по номерам KM (…61, 71, 66, 72, 59, 67, 73, 70, 74…) — сохранён verbatim (прецедент ecuador/hungary). Схемы: plain 8-ключевая ×10 (порядок nominal/nominal_en/years/mints/metal/metal_en/catalog_numbers/notes), themed 10-ключевая ×4 (+series/series_en после nominal_en; series==series_en English verbatim — аттестация india.json KM#69/KM#313, hungary.json KM#780/789).

**КРИТИЧНО — коррекция years KM#66/67:** первичная экстракция даёт years=[2003, 2008] — ложный «2008» захвачен YEAR_RE из Note-строки «Note: The typeface of the date often makes 2003 look like / 2008» (голый «2008» в начало строки). Истина: единственная date-line «2003» (DENMARK_DL_RE не контаминирован — у «2008» нет хвостового токена); Note явно указывает, что 2008 = типографский двойник шрифта даты, НЕ год выпуска. → Целевая коррекция **years=[2003]** в build с явным assert (date_lines==1, токен «2003», pre-fix years=[2003,2008]) и документацией в unstructured_notes (формат точечных фиксов r80 letter-before-decimal / r85 Denmark initials). Итог: KM#66/KM#67 years='2003' — верифицировано независимым verify.

**ДЕНОМЫ — НОВАЯ конвенция «рупия»** (tiebreaker ru.wikipedia, websearch 2026-12-10): женский род ru («Индонезийская ру́пия — денежная единица»; аттестация генитива множественного числа в статье «Западноирианская рупия»: «1 западноирианская рупия = 66,25 индонезийских рупий»). Все номиналы ≥50 → генитив plural: «50 рупий», «100 рупий», «200 рупий», «500 рупий», «1000 рупий», «25000 рупий», «500000 рупий»; en: "N rupiah" (rupiah инвариантен после числительных; source печатает RUPIAH дословно). Голых номиналов в секции НЕТ. **Тысячный разделитель удалён в оба языка**: «500,000 RUPIAH» → «500000 рупий»/"500000 rupiah" (корпусная конвенция целых: hungary r113 «500000 форинтов»/"500000 forints", czech «10000 крон», denmark «1000 крон», ecuador «25000 сукре»).

**Металлы (r77 generic, аттестованы):** Aluminum → «алюминий» ×7; Aluminum-Bronze → «алюминиевая бронза» ×1; Nickel Plated Steel → «никелированная сталь» ×2 (r77 строка 63, прецедент r114 iceland); 0.925 Silver → «серебро» ×2; 0.999 Gold → «золото» ×2 (пробирный префикс срезан core-regex). metal_en дословно из источника. METAL_FIX не потребовался.

**notes=4 (тиражи proof-чанков):** KM#64/KM#65 (2001, тираж 500) → «Тираж 500 шт.»; KM#68/KM#69 (2002, тираж 2 000) → «Тираж 2 000 шт.» — единственная date-line + числовой токен колонки Mintage (locked-логика len(years)==1 И len(date_lines)==1 И числовой токен). У circulating-чанков токены «—» → notes=''. **mints=[]** у всех 14 записей (в date-lines Индонезии нет ни маркеров монетных дворов, ни инициалов).

**Source-faithful написания:** KM#68 Subject «Mohammas Hatta, vice-president (1945-1956)» — опечатка источника «Mohammas» сохранена verbatim; KM#69 «Mohammad Hatta, vice-president (1945-1956)» — правильное написание (source-faithful пара, не редактируется). KM#64/KM#65 «Centennial of Sukarno's Birth» с U+2019 — легитимная типографская апостроф-кавычка.

**АРТЕФАКТЫ (инертны, задокументированы):** в срезе кодпоинты U+00C0 ×1 (L100832, Obv/Rev-описание реверса KM#67 — слово «Flower» с заменой начальной буквы артефактом) и U+00BF ×1 (L100849, Obv-описание KM#70 — «Office» с артефактом вместо лигатуры); оба описания НЕ извлекаются в хранимые поля → артефакты инертны (прецедент r114 U+00BF в KM#35). Guard-скан всего файла: литеральных артефактов НЕТ.

**Guard-скан whole-file indonesia.json:** артефакты U+00C0/U+00BF/U+FB01 = **NONE**, CJK/Bengali=0, запрещённый токен=NONE. Файл чист (10033 bytes).

**Гейты (SEQUENTIAL):** coverage recount: стран **139** (+1), entries **24480** (+14), числитель **18147** (+14), покрытие **18147/24480 = 74.13% ≈ 74.1%**; three-way check всех 139 файлов: **0 расхождений**. Smoke-gate (exit=0): `ReferenceWindow OK countries=139 entries=24480 errors=0` — en nominal=**18461** (+14), series=**10814** (+4), metal=**17607** (+14) от базовой линии r115 (18447/10810/17593); дельты совпадают с ожиданием точно (все 14 записей имеют nominal_en/metal_en; 4 themed — series_en). Apply: hash-verified запись во все три директории (REFS + xaml-smoke bin + win-x64 bin), счётчики файлов 138→139 в каждой.

**Верификация:** независимый verify (_r116_verify.py, без импорта build-логики): re-derivation всех 14 записей из источника → deep-compare идентичен (порядок + значения), schema plain(8)=10/themed(10)=4, 14 уникальных refs, пустых nominal/years/metal/series нет, years-fix подтверждён (KM#66/KM#67 = '2003'), формат canonical indent=2/CRLF/trailing-CRLF byte-verified, Mohammas/Mohammad verbatim, U+2019 сохранён.

**Следующая секция SCOWC:** IRAN (интро L100886 «The Islamic Republic of Iran...») → IRAQ (L101098) → IRELAND (L101152) → ISLE OF MAN (L101764+). Проверить наличие iran.json/iraq.json/ireland.json → new-country либо merge.


## Completed This Round (round 115)

### ✅ Round 115: INDIA-REPUBLIC — verification-only (india.json уже ПОЛОН для SCOWC-секции; +0 записей), стран **138**, числитель **18133**, покрытие working-tree **18133/24466 (74.1%)**, integrity 0

**Тип раунда — verification-only** (прецеденты r100 GABON/GAMBIA/GEORGIA / r107 GUERNSEY): india.json существует во всех трёх директориях и уже полностью покрыт SCOWC-секцией INDIA-REPUBLIC → additive-merge не требует вставок (0 новых refs). Изменений в reference-файлах НЕТ; раунд документирует верификацию полноты.

**Секция INDIA-REPUBLIC:** START = интро «The Republic of India, a subcontinent jutting southward...» (L98973); END = интро Индонезии «The Republic of Indonesia...» (L100761). Срез lines[98972:100760] = 1788 строк; NOISE_IN удалил 30 строк (indd-маркеры ×10 + PAGE-маркеры ×10 + бегущие колонтитулы «INDIA-REPUBLIC 685»…«694 INDIA-REPUBLIC» ×10) → filtered=1758. Страницы дампа: **684–694** (sources существующего файла «стр. 684–694» — совпадает). Хвост секции: MINT SETS (~L100392, инертный фрагмент «O.N.G.C.» L100460) + PROOF SETS (L100568–L100760, PS105..PS122) — строки начинаются с MS/PS-токенов → STRICT_KM_RE по ним не срабатывает. ВАЖНО: следующая страна после Индии — **ИНДОНЕЗИЯ** (не Иран); колонтитул «IRAN 695» L100828 — блуждающий внутри секции Индонезии (аналог r109/r112/r113).

**Дифф (ключевой результат):** извлечение STRICT_KM_RE + DENMARK_DL_RE → **152 чанков, 152 уникальных refs (0 дублей)**, включая A-префиксы A308/A324/A330/A365/A391. Существующий india.json: **152 refs** (circ=20, comm=132). **OVERLAP=152, NEW=0, ONLY-EXISTING=0** — множества refs тождественны, точное 1:1 соответствие. Вставок не требуется.

**Верификация достоверности (re-derivation по locked-конвенциям):** nominal ru/en, metal ru/en, series/series_en, notes — совпадают для всех 152 записей (**0 diff**), кроме years у KM#429/KM#430 (exp='' vs act='2012'). Причина: date-lines этих чанков — скобочные «(2012)» строки, которые YEAR_RE/DENMARK_DL_RE не захватывают; существующее значение '2012' корректно (legacy-сборка faithful к дампу). Структурная целостность: circ=20, comm=132, total=152, **filled=152/152**, dups=[], пустых refs=0.

**Классификация (legacy, frozen):** circulating=20 — оборотные базаметалльные монеты без Subject. comm=132: 122 с series из Subject (themed) + **10 manual-thematization** из реверс-легенд/персон без явного поля «Subject:» (KM#316/317.1/317.2/329/329a/A324/324/377/319/332: Veer Durgadas, K. Kamaraj, Lal Bahadur Shastri Birth Centenary, Mahatma Basaveshwara, C. Subramaniam, Maharana Pratap). Автоматическое правило (precious|Subject|Series) даёт comm_auto=122/circ_auto=30; эти 10 чанков несут тему в Obv/Rev-описании («Rev: ... bust», «Rev. Legend: ... BIRTH CENTENARY») но не «Subject:» → legacy-сборка интуитивно отнесла их к comm и заполнила series из реверса. Legacy-решение заморожено (deep-equal preservation); расхождение конвенций задокументировано, данные не изменены.

**Empty-years (documented, frozen):** KM#406/409/410 имеют years='' — range-даты «1907-2007»/«1857-2007» не захватываются YEAR_RE (формат range); preservation по директиве («pre-existing empties preserved+documented»). KM#429/430 имеют years='2012' (legacy captured «(2012)»).

**Source-faithful spelling:** KM#429 series='Shri Mata Vaishmo Devi Shrine Board' (опечатка источника «Vaishmo») vs KM#430 'Shri Mata Vaishno Devi Shrine Board' — сохранено verbatim из дампа, не редактируется.

**Номиналы (конвенции совпадают с locked, 0 diff):** рупия — женский род ru («2 рупии», «N рупий» genitive plural, голая «рупия»/"rupee" bare-denom); пайса — «N пайса»/"N paise". Legacy-файл уже использует эти конвенции.

**Металлы (r77 generic, 0 diff):** Stainless Steel→«нержавеющая сталь» ×37, Copper-Nickel→«медно-никелевый сплав (мельхиор)» ×29, Nickel-Brass→«никелевая латунь» ×29, 0.500/0.562/0.5626 Silver→«серебро» ×41; биметалл: Copper-Nickel center in Aluminum-Bronze ring→«биметалл: медно-никелевый сплав (мельхиор) в центре, алюминиевая бронза в кольце» ×12, Brass ring→«...латунь в кольце» ×4. METAL_FIX не потребовался.

**notes=0:** все 152 записей с пустыми notes; census триггеров mintage-note = **0** (date_lines histogram {0:108, 1:19, 2:24, 4:1} — UPPER-paren маркеры ×390 не захватываются DENMARK_DL_RE, поэтому dl-окно уже фактического; ни один чанк не удовлетворяет len(years)==1 И len(date_lines)==1 с числовым токеном). Согласовано с locked-логикой.

**Guard-скан всего india.json (whole-file):** артефакты U+00C0/U+00BF/U+FB01 = **NONE**, CJK/Bengali=0, запрещённый токен=NONE. Файл чист (59373 bytes, sha256 243775bd…).

**Гейты:** изменений reference-файлов нет → coverage recount без изменений: числитель **18133**, знаменатель **24466**, покрытие **74.1%**, стран **138**; three-way check всех 138 файлов: **0 расхождений** (recount и smoke-gate запущены ПОСЛЕДОВАТЕЛЬНО). Smoke-gate (exit=0): countries=138 entries=24466 errors=0 — идентично r114 (регрессий нет; india.json грузится корректно); en nominal=**18447**, series=**10810**, metal=**17593**. Three-way копии india.json не тронуты (sha256 243775bd… во всех трёх директориях, hash-verified).

**Следующая секция SCOWC:** INDONESIA (интро L100761 «The Republic of Indonesia...»; рупах KM#59/60/61/66/67/70–74; блуждающий колонтитул «IRAN 695» L100828 — NOISE). Проверить наличие indonesia.json → new-country либо merge.


## Completed This Round (round 114)

### ✅ Round 114: ICELAND (new-country build из SCOWC 2001-Date → iceland.json, +5 записей: circ=5, comm=0) → стран **138** (+1), числитель **18133** (+5), покрытие working-tree **18133/24466 (74.1%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r111 HONDURAS / r112 HONG KONG / r113 HUNGARY): iceland.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (byte-verified репродукция формулы до записи). Top-level key-порядок как у hong_kong/hungary: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция ICELAND:** START = интро «Iceland, an island of recent volcanic origin...» (L98914); END = интро Индии «The Republic of India, a subcontinent jutting southward...» (L98973). ВАЖНО: интро Индии начинается с «The Republic of India», а не с заглавного «INDIA» — поиск заглавных INDIA-колонтитулов его не видит; колонтитулы «INDIA-REPUBLIC 685..694» (L99109+) идут ПОСЛЕ интро Индии. Срез lines[98913:98972] = 59 строк; NOISE_IS удалил **3** строки (indd-маркер L98943 + PAGE-маркер «===== PAGE 685 =====» L98944 + колонтитул «684 ICELAND» L98945) → filtered=56. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **5 чанков, 5 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. Дот-реф «29.1a» (KM#29.1a 10 KRÓNUR) обработан STRICT_KM_RE (r80 letter-before-decimal fix). Структура дампа: интро (L98914–L98919, площадь 39 768 sq. mi./103 000 sq. km, население чуть более 300 000, столица Рейкявик, рыболовство — чуть менее 60% экспорта) + заголовки секций «REPUBLIC»/«REFORM COINAGE» (L98920–21) + монетная строка «100 Old Kronur = 1 New Krona» (L98922) + 5 KM#-чанков. Секции MINT MARKS и хвостовых таблиц (MINT/PROOF SETS) в срезе НЕТ — секция завершается сразу перед интро Индии.

**Классификация:** все 5 чанков — базовые металлы (Nickel Plated Steel ×3: KM#27a/28a/29.1a; Nickel-Brass ×2: KM#31/35), Subject/Series отсутствуют → circ=5, comm=0, themed=0. Все записи — plain 8-полевая схема (прецедент haiti r110 с пустым commemorative).

**Конвенция номиналов:** крона — женский род ru; склонение аттестовано в denmark.json r85 inventory («крона»/«2 кроны»/«5 крон»/«10 крон»..., генитив множественного числа с нулевым окончанием): голый «KRÓNA» → «крона»/"króna" (прецедент голых номиналов denmark «крона»/"krone", barbados «доллар»/"dollar"); N≥5 KRÓNUR → «N крон»/"N krónur" (5/10/50/100). Английская форма сохраняет исландскую орфографию источника с диакритикой (Ó=U+00D3 в заголовках, ó=U+00F3 в хранимых nominal_en): «krónur» — исландское множественное число дословно. Прецедент сохранения акцентов в корпусе: denmark «25 øre»/"25 øre", albania «5 lekë», austria_hungary «1 dukát»/«1 fillér»; 226 хитов акцентированной латиницы по всем reference-файлам. Legacy poland.json («1 Złoty»/"zloty") — старый конвеншн, не следует ему; новые раунды (denmark r85, hungary r113) сохраняют написание источника.

**Металлы:** r77 generic аттестован без METAL_FIX: «Nickel Plated Steel» → «никелированная сталь» (r77 строка 63; прецеденты r75/r77 bosnia/barbados/seychelles + массовая аттестация в корпусе: canada ×236, cuba ×18, fiji ×11 и др.), «Nickel-Brass» → «никелевая латунь» (прецедент hungary r113); metal_en дословно ('Nickel Plated Steel'/'Nickel-Brass').

**Артефакты:** census среза: U+00BF×1 — L98966, Obv/Rev-описание реверса KM#35 (слово Lumpfish с заменой лигатуры «fi» артефактом U+00BF); описание не извлекается в хранимые поля → инертен, задокументирован. U+00D3×5 — легальная исландская диакритика в заголовках номиналов (НЕ артефакт). U+2014×40 — em-dash в date-lines (норма). Артефакты в хранимых полях: 0; guard-скан файла чист.

**Тиражи:** notes=0/5 — все чанки многолетние (dl=5/4/4/2/5), логика r112 (notes только при len(years)==1 И len(date_lines)==1) не срабатывает ни разу; все мintage-токены числовые, но не используются. Годы: format_years r77 — KM#28a «2005—2008» (диапазон), остальные списки через запятую.

**MINT MARKS:** в date-lines Исландии нет ни знак монетного двора, ни инициалов → mints=[].

**Гейты:** iceland.json: 5695 bytes, sha256 be5fa754…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 138 во всех директориях. ПРИМЕЧАНИЕ: первая pass этого раунда содержала ошибку документального текста в unstructured_notes («33 файлов» вместо фактических 34 аттестаций «никелированная сталь» + неточная формулировка про рыболовство) — обнаружено ДО коммита, пересобрано и заменено (pre-state check: замена только собственного незакоммиченного артефакта раунда, sha 548e039b → be5fa754). Coverage recount: числитель 18128→18133 (+5), знаменатель 24461→24466 (+5), покрытие 74.1%; three-way check всех 138 файлов: 0 расхождений (recount и smoke-gate запущены ПОСЛЕДОВАТЕЛЬНО). Smoke-gate: countries=138 (+1 ICELAND) entries=24466 errors=0, exit=0; en nominal +5 (18447), series +0 (10810 — themed нет), metal +5 (17593).

**Следующая секция SCOWC:** INDIA-REPUBLIC (интро L98973 «The Republic of India, a subcontinent jutting southward...» + второй абзац L98980–98982 о Содружестве/государстве; MINT MARKS секция L98983: B — Mumbai (Bombay) proof only, (B) — Mumbai diamond, (C) — Calcutta без знака, (H) — Hyderabad star, M — Mumbai proof после 1996, (N) — Noida dot, (T) — Taegu (Korea); date-lines несут ЗАГЛАВНЫЕ скобочные маркеры «(B)/(C)/(H)/(N)» и босые инициалы H/C — группа маркеров DENMARK_DL_RE регистрозависима ([a-z]{1,2}), поэтому такие строки dl-регуляркой НЕ захватываются (строчное «(Hy)» захватилось бы); в r115 исследовать захват dl/марокеров для таких строк; MINT SETS таблица ~L100392 с фрагментом «O.N.G.C.» L100460 (инертное содержимое таблицы), PROOF SETS L100568). Проверить наличие india.json → new-country либо merge.


## Completed This Round (round 113)

### ✅ Round 113: HUNGARY (new-country build из SCOWC 2001-Date → hungary.json, +201 записей: circ=21, comm=180) → стран **137** (+1), числитель **18128** (+201), покрытие working-tree **18128/24461 (74.1%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r111 HONDURAS / r112 HONG KONG): hungary.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (byte-verified репродукция формулы до записи). Top-level key-порядок как у hong_kong: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция HUNGARY:** START = интро «Hungary, located in central Europe...» (L97144); END = интро Исландии «Iceland, an island of recent volcanic origin...» (L98914). Срез lines[97143:98913] = 1770 строк; NOISE_HU удалил **33** строки (indd-маркеры ×11 + PAGE-маркеры ×11 + колонтитулы «HUNGARY NNN»/«NNN HUNGARY» ×10 + блуждающий колонтитул следующей страны «ICELAND 683» L98751 — misplaced-заголовок Исландии внутри венгерской секции: после него венгерские золотые монеты KM#836–959a продолжаются, аналог r109 «HONG KONG 671»/r112) → filtered=1737. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **201 чанков, 201 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. Структура дампа: интро + MINT MARKS («BP - Budapest») + MONETARY SYSTEM («Commencing 1946», «100 Filler = 1 Forint») + SECOND REPUBLIC (1989-present) + DECIMAL COINAGE + хвостовые таблицы PIEDFORT (P27/P28), MINT SETS (MS32–MS41), PROOF SETS (PS28–PS40) L98839–L98913 — инертные для STRICT_KM_RE/YEAR_RE/DENMARK_DL_RE (строки таблиц начинаются с P/MS/PS-токенов; «2011BP» в PIEDFORT-строках блокируется lookbehind, «(7)» в MINT/PROOF SETS блокирует токен).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. Итог circ=21 / comm=180: themed=170 (через Subject/Series), plain=10 (precious-металлы без темы — 8-полевая схема). Themed-записи — 10-полевая схема с series/series_en.

**Тематизация:** Subject приоритетен при наличии обоих; series=series_en = английское значение дословно (прецедент barbados «UNICEF» / australia «Womens Suffrage»). Четыре чанка с SCOWC Series-полем: KM#790 «Masterpieces of Ecclesiastical Architecture»; KM#792 «Heritage Sites»; KM#793 Subject=Series=«Hungarian Castles» (идентичны — конфликта нет); KM#798 «Hungarian Castles». Остальные 166 themed-записей тематизированы через Subject.

**Конвенция номиналов:** форинт — мужской род, склонение по ru.wikipedia («2 форинта», «5 форинтов»): голый «FORINT» → «форинт»/"forint" — аномалия KM#692: SCOWC печатает номинал без числа (никелевая латунь 2.05 g, 16.5 mm, реверс «Denomination»; меньше 2 форинтов 19.2 mm); сохранено как в источнике по прецеденту голых номиналов denmark «крона»/"krone", barbados «доллар»/"dollar"; вне текстового слоя не проверяется (OCR запрещён до отдельного задания). N≥5 → «N форинтов»/"N forints" (прецедент dollar/gourde/lempira r109; английское множественное число forints по той же конвенции). «10000 FORINT (Tizezer)» → скобочная часть дословно в оба языка («10000 форинтов (Tizezer)»/"10000 forints (Tizezer)", прецедент ecuador/guatemala r106 «центаво (Un)»). «500,000 FORINT» → «500000 форинтов»/"500000 forints" (тысячный разделитель удалён по корпусной конвенции целых: czech «10000 крон», denmark «1000 крон»).

**Металлы (17 видов):** r77 generic — 0.925 Silver → «серебро»/"0.925 Silver" (87 чанков), Copper-Nickel (+ дескрипторы Milled/Plain/oval сохранены в metal_en) → «медно-никелевый сплав (мельхиор)», 0.986/0.999 Gold → «золото», Nickel-Brass → «никелевая латунь», Brass → «латунь», Copper → «медь», Copper-Nickel-Zinc (+Plain) → «медно-никель-цинковый сплав» (прецедент bulgaria), Silver → «серебро». **METAL_FIX** (прецедент azerbaijan KM#44): «Bi-Metallic Brass Plated Steel center in Stainless Steel ring» → «биметалл: латунированная сталь в центре, нержавеющая сталь в кольце»/"Bi-Metallic Brass Plated Steel center in Stainless Steel ring" — шаблон биметалла r77 даёт «латунь в центре», теряя стальную основу; azerbaijan.json KM#44 аттестует верный термин для этой точной строки источника (3 чанка: KM#721/851/760). «Bi-Metallic Copper-Nickel center in Nickel-Brass ring» → r77 generic корректен («биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце»; KM#826/852). «Copper and Zinc Milled» → ru «медь» (translate_metal_ru матчит первый компонент; цинк потерян в ru, полный источник сохранён в metal_en; 2 чанка KM#906/926 — документировано, прецедента нового термина нет). «Bronze Hollow coin unscrews to open» (KM#766, полостная монета-забава 1000 форинтов 2002, откручивается) → ru «бронза», metal_en дословно.

**РЕПАЙ KM#841:** subject содержит кодпоинт U+00C0 вместо лигатуры «fl» («Charles I» + U+00C0 + « orin») → «Charles I Florin». Надёжно подтверждено ТРИ parallel-конструкции L97925/L98806/L98814 («gold [U+00C0] orin» = «gold Florin») + контекст серии Medieval Gold Coins («Gold Florin of Sigismund», «Golden Florin of Queen Mary», «Gold Florin of Albert Habsburg»). Артефакт U+00C0 системно заменяет лигатуру «fl» по всей секции (census: U+00C0×22, U+00BF×23, U+FB01×3 на 47 строках; примеры Obv/Rev: Flower, Flying, Flame, Floor, Flag, Crossflow, Butterfly, Flight), все прочие вхождения — только в необязательных полях описания и date-lines (финиш-дескрипторы «Prooflike»/«Antique finish») и заголовках таблиц; artifact scan хранимых полей: 1 issue (subject KM#841), исправлен.

**Тиражи:** notes=84/201 (логика r112: len(years)==1 И len(date_lines)==1 И числовой токен). Многолетние circulating → notes=''; dl=2 (пары circulation+proof) → notes=''; em-dash-токены → notes=''. **8 чанков с dl=0** (KM#835/843/857/882/906/907/926/927): в date-lines между знак монетного двора и тире-токеном стоят финиш-дескрипторы («Prooflike» с артефактом U+00C0 — золотые монеты; «Antique finish» с артефактом U+00BF — медные/медно-цинковые), DENMARK_DL_RE такие строки не парсит → notes='' (консервативно); годы извлекаются через YEAR_RE корректно.

**MINT MARKS «BP - Budapest»:** mints=[] по корпусному прецеденту (ни одного non-empty mints в корпусе; DENMARK_DL_RE потребляет инициалы BP без захвата — r85). Note-строки источника (5 шт.: L97552 квадратный размер 28.43 x 28.43mm, L97874 радужный эффект, L98539/L98759 примечание о piefort с надписью на гурте, L98836 «18 Ducats») экстрактором НЕ захватываются (uniform поведение всех SCOWC-раундов; Subject-регулярка останавливается на Note:) → в схему не попадают.

**Артефакты:** кодпоинты U+00BF/U+00C0/U+FB01 в извлекаемых полях ОТСУТСТВуют после репара KM#841; guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** hungary.json: 86968 bytes, sha256 5dddc8eb…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 136→137 во всех директориях (+1 новый файл). Coverage recount: числитель 17927→18128 (+201), знаменатель 24260→24461 (+201), покрытие 74.1%; three-way check всех 137 файлов: 0 расхождений (recount и smoke-gate запущены ПОСЛЕДОВАТЕЛЬНО — урок r111 про parallel PermissionError). Smoke-gate: countries=137 (+1 HUNGARY) entries=24461 errors=0, exit=0; en nominal +201 (18442), series +170 (10810 — ровно themed-count), metal +201 (17588).

**Следующая секция SCOWC:** ICELAND (интро L98914 «Iceland, an island of recent volcanic origin...»; блуждающий колонтитул «ICELAND 683» уже потреблён как NOISE в венгерской секции). Проверить наличие iceland.json → new-country либо merge.


## Completed This Round (round 112)

### ✅ Round 112: HONG KONG (new-country build из SCOWC 2001-Date → hong_kong.json, +5 записей: circ=0, comm=5) → стран **136** (+1), числитель **17927** (+5), покрытие working-tree **17927/24260 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r111 HONDURAS / r110 HAITI): hong_kong.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент guinea/guyana/haiti/honduras — byte-verified репродукция формулы до записи). Top-level key-порядок как у honduras/haiti: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция HONG KONG:** START = интро «Hong Kong, a former British colony...» (L97089); END = интро Венгрии «Hungary, located in central Europe...» (L97144). Срез lines[97088:97143] = 55 строк; NOISE_HK удалил **3** строки (indd-маркер L97108 + PAGE-маркер «===== PAGE 673 =====» L97109 + колонтитул «672 HONG KONG» L97110) → filtered=52. Колонтитул «672 HONG KONG» разрешён внутри секции (shelf-колонтитул самой Гонконг-секции на printed pages 672/673, не чужой — в отличие от блуждающего «HONG KONG 671» в r109 GUYANA) → отфильтрован как NOISE, монеты KM#81–84 сохранены. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **5 чанков, 5 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. Структура дампа: интро + SPECIAL ADMINISTRATION REGION (S.A.R.) + DECIMAL COINAGE + таблица PROOF SETS (PS8 — инертная, STRICT_KM_RE не матчит).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. Итог circ=0 / comm=5. Все 5 монет KM#80–KM#84 «50 DOLLARS» — 0.925 Silver (precious) + Series «Five Blessings» → все commemorative. Пустой circulating хорошо аттестован в корпусе (17 прецедентов: alderney/burkina_faso/gabon/chad и др.).

**Тематизация через Series (ключевая конвенция раунда):** Subject-полей в секции НОЛЬ — тематизация только из Series-поля → **series=series_en="Five Blessings"** (серия «Пять благословлений», 10-полевая themed-схема). Прецедент: australia.json — SCOWC Series → series/series_en, оба языка = английское значение («Colored Oceans», «Australian Peacekeepers», «Masterpieces in Silver - Port Phillip Patterns»). Reverse-тем per KM (Obv/Rev описания в схему НЕ попадают): KM#80 Jade Ju-I; KM#81 Fish; KM#82 Horses; KM#83 Peony Flower; KM#84 Windmills (Obv у всех: Bauhinia flower). Themed=5.

**Артефакт лигатуры (documented, вне хранимых полей):** в Obv/Rev-текстах «Bauhinia [артефакт] ower» — разрушенная лигатура «fl» (кодпоинт U+00C0 + пробел вместо лигатуры; L97105/L97114/L97120/L97126-97127/L97133). Артефакт присутствует только в Obv/Rev-описаниях и в хранимые поля НЕ попадает (artifact scan чист, issue count=0); репары не требуются — данные в схему не попадают.

**Конвенция номиналов:** «50 DOLLARS» → «50 долларов»/"50 dollars" (N≥5 → «долларов», прецедент barbados/belize/guyana r109; гонконгский доллар HKD — обычный «доллар»).

**Металл (r77 generic, METAL_FIX НЕ требуется):** 0.925 Silver → «серебро»/"0.925 Silver" (is_precious=True). ТОНКОСТЬ ИЗВЛЕЧЕНИЯ (documented): в дампе металл-строка «0.925 Silver 1.0537 oz. ASW Gold plated center» (серебро с позолоченным центром), но METAL_ALT в get_chunks матчит голый «Silver» и отсекает хвостовой дескриптор «Gold plated center» → metal_en="0.925 Silver" (uniform поведение экстрактора, аналогично потере «Gilt» у KM#59/61 в r109 GUYANA). Биметалл-правило r77 НЕ применяется — формат дампа не биметаллический шаблон.

**Тиражи:** все 5 date-lines «2002 60,000 PF63 75.00 PF65 95.00» → токен [2]=«60,000» числовой → notes «Тираж 60 000 шт.» через fmt_mintage (r103 inline-эвристика; proof-стиль ценовых колонок PF63/PF65 не мешает парсингу date-line). Год 2002 у всех 5. notes=5/5.

**Артефакты:** кодпоинты U+00BF/U+00C0/U+FB01 в извлекаемых полях ОТСУТСТВуют; guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** hong_kong.json: 6148 bytes, sha256 d8fc7138…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 135→136 во всех директориях (+1 новый файл). Coverage recount: числитель 17922→17927 (+5), знаменатель 24255→24260 (+5), покрытие 73.9%; three-way check всех 136 файлов: 0 расхождений (recount и smoke-gate запущены ПОСЛЕДОВАТЕЛЬНО — урок r111 про parallel PermissionError). Smoke-gate: countries=136 (+1 HONG KONG) entries=24260 errors=0, exit=0; en nominal +5 (18241), series +5 (10640 — ровно themed-count), metal +5 (17387).

**Следующая секция SCOWC:** HUNGARY (интро L97144 «Hungary, located in central Europe...»; MINT MARKS BP - Budapest; MONETARY SYSTEM «100 Filler = 1 Forint» от 1946; SECOND REPUBLIC 1989-present / DECIMAL COINAGE; KM#692 FORINT и далее). Проверить наличие hungary.json → new-country либо merge.


## Completed This Round (round 111)

### ✅ Round 111: HONDURAS (new-country build из SCOWC 2001-Date → honduras.json, +6 записей: circ=5, comm=1) → стран **135** (+1), числитель **17922** (+6), покрытие working-tree **17922/24255 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r110 HAITI / r109 GUYANA): honduras.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент guinea/guyana/haiti — byte-verified репродукция формулы до записи). Top-level key-порядок как у haiti/guyana: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция HONDURAS:** START = интро «The Republic of Honduras, situated in Central America...» (L97023); END = интро Гонконга «Hong Kong, a former British colony...» (L97089). Срез lines[97022:97088] = 66 строк; NOISE_HN удалил **0** строк (в срезе нет indd/PAGE/колонтитулов) → filtered=66. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **6 чанков, 6 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. Структура дампа: интро + MONETARY SYSTEM «100 Centavos = 1 Lempira» + REPUBLIC + REFORM COINAGE.

**Классификация (locked-правило r80/r84):** precious|Subject → comm. Итог circ=5 / comm=1. Circulating — 5 базаметалльных монет без Subject: KM#72.4 (5 CENTAVOS, Brass), KM#76.3/KM#76.4 (10 CENTAVOS, Brass — две разные монеты одного денома, разные refs), KM#83a.2 (20 CENTAVOS) и KM#84a.2 (50 CENTAVOS, Nickel Plated Steel). Commemorative — KM#91 «10 LEMPIRAS» 0.925 Silver (0.803 oz. ASW), 2005, Obv: State arms, Rev: Bust of Jose Trinidad Cabanas Fiallos, president 1852-1855 — precious → comm; Subject-поле в дампе ОТСУТСТВУЕТ → не-themed comm (8-полевая схема, ключ series отсутствует). Themed=0. Персоналия KM#91 подтверждена: Хосе Тринидад Кобаньяс изображён на банкноте 10 лемпир (ru.wikipedia «Гондурасская лемпира» — не-каталожный источник). Полей Series в секции НОЛЬ.

**Конвенция номиналов:** «N CENTAVOS» → «N центаво»/"N centavos" — центаво НЕсклоняемо (корпус attested: brazil/bolivia/cuba/ecuador/guatemala/timor_leste; guatemala-прецедент r106 явно фиксирует конвенцию). «10 LEMPIRAS» → **«10 лемпир»/"10 lempiras"** — лемпира женского рода, склоняемое; после числительных род.п. мн.ч. = «лемпир» с нулевым окончанием (верифицировано через ru.wikipedia: «1, 2, 5, 10 и 20 лемпир», «50 и 100 лемпир», «200 лемпир», «500 лемпир»; кейс 2–4 «лемпиры» — «две лемпиры за доллар США»). В корпусе прецедента «лемпир» не было (Гондурас — единственная страна-лемпира), конвенция выведена из грамматики + внешнего подтверждения.

**Металлы (r77 generic, METAL_FIX НЕ требуется):** Brass → «латунь»/"Brass" (corpus-attested: egypt.json); Nickel Plated Steel → «никелированная сталь»; 0.925 Silver → «серебро»/"0.925 Silver".

**Тиражи:** ВСЕ date-lines с токеном «—» → notes пустые у всех 6 записей (r103 inline-эвристика: нечисловой токен → пусто). Годы 2002–2010: KM#72.4/KM#76.3 — по 5 date-lines (2002/2003/2005/2006/2007), KM#76.4 — 3 (2006/2007/2010), KM#83a.2 — 2 (2007/2010), KM#84a.2 — 2 (2005/2007), KM#91 — 1 (2005, proof-стиль date-line «PF63 100 PF65 120»).

**Артефакты:** кодпоинты U+00BF/U+00C0/U+FB01 в извлекаемых полях ОТСУТСТВуют (artifact scan чист, issue count=0); Subjects нет. Guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** honduras.json: 5212 bytes, sha256 9214e067…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 134→135 во всех директориях (+1 новый файл). Coverage recount: числитель 17916→17922 (+6), знаменатель 24249→24255 (+6), покрытие 73.9%; three-way check всех 135 файлов: 0 расхождений (первый прогон three-way поймал transient PermissionError на greatbritain.json из-за параллельного запуска smoke-gate — повторный последовательный прогон чист). Smoke-gate: countries=135 (+1 HONDURAS) entries=24255 errors=0, exit=0; en nominal +6 (18236), series +0 (10635 — все не-themed), metal +6 (17382).

**Следующая секция SCOWC:** HONG KONG (интро L97089 «Hong Kong, a former British colony...»; SPECIAL ADMINISTRATION REGION (S.A.R.) / DECIMAL COINAGE; KM#80–84 «50 DOLLARS» 0.925 Silver Series: Five Blessings + PROOF SETS PS8). Проверить наличие hong_kong.json → new-country либо merge.


## Completed This Round (round 110)

### ✅ Round 110: HAITI (new-country build из SCOWC 2001-Date → haiti.json, +2 записи: circ=2, comm=0) → стран **134** (+1), числитель **17916** (+2), покрытие working-tree **17916/24249 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r109 GUYANA / r108 GUINEA): haiti.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент guinea/guyana — byte-verified репродукция формулы до записи). Top-level key-порядок как у guinea/guyana: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция HAITI:** START = интро «The Republic of Haiti, which occupies the western one-...» (L96993); END = интро Гондураса «The Republic of Honduras...» (L97023). Срез lines[96992:97022] = 30 строк; NOISE_HT удалил **0** строк (в срезе нет indd/PAGE/колонтитулов) → filtered=30. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **2 чанка, 2 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line. Структура дампа: интро + MONETARY SYSTEM «100 Centimes = 1 Gourde» + REPUBLIC + «1863 -» + DECIMAL COINAGE.

**Классификация (locked-правило r80/r84):** precious|Subject → comm. Итог circ=2 / comm=0. Обе монеты — Brass Plated Steel (precious=False) без Subject → обе circulating. Пустой commemorative хорошо аттестован в корпусе (17 прецедентов: alderney/burkina_faso/gabon/chad/congo_republic и др.). Themed=0 → ни у одной записи нет ключей series (8-полевая схема); Subject/Series полей в секции НОЛЬ.

**Монеты (обе семисторонние, Shape: 7-sided):** KM#155 GOURDE — 6.30 g., 23 mm., Obv: Citadelle de Roi Christophe, годы 2003/2009 (две date-line с тиражом «—»); KM#156 5 GOURDES — 9.20 g., 28 mm., Obv: Four portraits in circle of Haitian statesmen (Toussaint Louverture, Henri Christophe, Jean Jacques Dessalines, Alexandre Petion), Rev: National arms, год 2007 (одна date-line с тиражом «—»).

**Конвенция номиналов (верифицировано через ru.wikipedia — не-каталожный источник):** гаитянский гурд (HTG) — мужской род; bare «GOURDE» → «гурд»/"gourde"; «5 GOURDES» → «5 гурдов»/"5 gourdes" (им.п. мн.ч. после числительных = «гурдов»; подтверждено ru.wikipedia: «80 гурдов», «38 гурдов»). Кейс 2–4 «гурда» (gen. sing.) в секции отсутствует. В корпусе прецедента «гурд» не было (Гаити — единственная страна-гурд), конвенция выведена из грамматики + внешнего подтверждения.

**Металл (r77 generic, METAL_FIX НЕ требуется):** Brass Plated Steel → «латунированная сталь»/"Brass Plated Steel" (corpus-attested: azerbaijan/barbados/botswana/brazil; r77-строка 65–66 корректно матчит 'brass plated steel').

**Тиражи:** обе date-line с токеном «—» → notes пустые у обеих записей (r103 inline-эвристика: токен не числовой → пусто). Годы 2003–2009.

**Артефакты:** кодпоинты U+00BF/U+00C0/U+FB01 в извлекаемых полях ОТСУТСТВуют (artifact scan чист, issue count=0); Subjects нет. Guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** haiti.json: 3361 bytes, sha256 d984b89f…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 133→134 во всех директориях (+1 новый файл). Coverage recount: числитель 17914→17916 (+2), знаменатель 24247→24249 (+2), покрытие 73.9%; three-way check всех 134 файлов: 0 расхождений. Smoke-gate: countries=134 (+1 HAITI) entries=24249 errors=0, exit=0; en nominal +2 (18230), series +0 (10635 — обе не-themed), metal +2 (17376).

**Следующая секция SCOWC:** HONDURAS (интро L97023 «The Republic of Honduras...»). Проверить наличие honduras.json → new-country либо merge.


## Completed This Round (round 109)

### ✅ Round 109: GUYANA (new-country build из SCOWC 2001-Date → guiana.json, +12 записей: circ=4, comm=8) → стран **133** (+1), числитель **17914** (+12), покрытие working-tree **17914/24247 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r108 GUINEA / r106 GUATEMALA): guiana.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент burundi/ecuador/guinea — byte-verified репродукция формулы до записи). Top-level key-порядок как у burundi/ecuador: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция GUYANA:** START = интро «The Cooperative Republic of Guyana, is situated on the...» (L96896); END = интро Гаити «The Republic of Haiti...» (L96993). Срез lines[96895:96992] = 97 строк; NOISE_GY удалил 3 строки (indd-маркер L96978 + PAGE-маркер «===== PAGE 672 =====» L96979 + **блуждающий колонтитул «HONG KONG 671»** L96980) → filtered=94. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **12 чанков, 12 уникальных refs (0 дублей)**, каждый ref — ровно 1 raw KM# header line.

**Блуждающий running-header (верифицировано):** «HONG KONG 671» (L96980) — ОШИБочно размещённый колонтитул посреди Guyana-секции (реальная секция Hong Kong в дампе идёт позже, после Haiti, L97089+). Монеты KM#59/KM#61 «5000 DOLLARS» (0.999 Silver) ПРИНАДЛЕЖАТ Guyana — подтверждено Subjects «50th Anniversary - Bank of Guyana» / «50th Anniversary of Independence» (независимость Guyana 1966 → юбилей 2016) и непрерывным контекстом между KM#60 и интро Haiti. Колонтитул отфильтрован как NOISE, монеты сохранены.

**Классификация (locked-правило r80/r84):** precious|Subject → comm. Итог circ=4 / comm=8. Circulating — 4 базаметалльных монет без Subject: KM#50/51 (Copper Plated Steel), KM#52 (Nickel Plated Steel), KM#56 (Copper-Nickel). Commemorative — 8: 7 themed с Subject (KM#54 Bank of Guyana 40th; KM#54a Central Bank 40th; KM#57 Berbice Slave Rebellion 250th; KM#58 Arrival of Indentured Servants 175th; KM#60 50th Anniversary of Independence; KM#59 Bank of Guyana 50th; KM#61 50th Anniversary of Independence) + KM#55 (0.925 Silver без Subject → comm по precious-полю, ключ series отсутствует, 8-полевая схема). Themed=7 → все с series/series_en = английский Subject. Полей Series в секции НОЛЬ → тема только из Subject.

**Конвенция номиналов (корпус attested):** bare «DOLLAR» → «доллар»/"dollar"; «N DOLLARS» (N≥5: 5/10/1000/2000/5000) → «N долларов»/"N dollars" — прецедент barbados/belize («5/10/50/250 долларов», "N dollars"). Рус. доллар мужской род, им.п. мн.ч. после числительных = «долларов»; кейс 2–4 «доллара» (gen. sing.) в секции отсутствует. Гайанский доллар (GYD) — обычный «доллар», без спецтермина.

**Металлы (r77 generic + METAL_FIX):** Copper Plated Steel → «сталь, плакированная медью»/"Copper Plated Steel"; Nickel Plated Steel → «никелированная сталь»; Copper-Nickel → «медно-никелевый сплав (мельхиор)»; 0.925/0.999 Silver → «серебро»/<purity> Silver. **METAL_FIX (единственный):** KM#60 «Brass Gilt» — r77-правило «gilt» (строка 76–77: возвращает «медно-никелевый сплав, позолоченный» для ЛЮБОГО gilt-металла независимо от основы) некорректно определяет основу; «Brass Gilt» = позолоченная ЛАТУНЬ → исправлено на **«латунь, позолоченная»/"Brass Gilt"** (прецедент guernsey.json KM «Brass gilt» → «латунь, позолоченная», строка 2209).

**Тонкость извлечения (documented):** KM#59/KM#61 в дампе «0.999 Silver Gilt», но METAL_ALT в get_chunks матчит голый «Silver» и отсекает «Gilt» → metal_en="0.999 Silver" (uniform поведение экстрактора, согласовано с конвенцией guernsey.json, где серебро также «0.999 Silver»). Описатель finish «Gilt» у этих двух записей не сохранён; неเฉพาะный случай, экстрактор не менялся.

**Тиражи (r103 inline-эвристика, [2]=mintage-токен):** notes заполнены у 6/12 через fmt_mintage → «Тираж N шт.» (KM#54 1,000; KM#57 2,000; KM#58 2,000; KM#60 3,000; KM#59 1,000; KM#61 1,000). Пустые notes (6): тираж «—» (KM#50/51/52/54a/56) или пустой date-line (KM#55). Годы 2001–2016; немонотонный порядок KM сохранён verbatim (KM#60 предшествует KM#59/KM#61 из-за разрыва страницы 671/672).

**Артефакты:** кодпоинты U+00BF/U+00C0/U+FB01 в извлекаемых полях ОТСУТСТВуют; Subjects без line-wrap-артефактов (все 7 чисты). Guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** guiana.json: 9025 bytes, sha256 ad8c3c80…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 132→133 во всех директориях (+1 новый файл). Coverage recount: числитель 17902→17914 (+12), знаменатель 24235→24247 (+12), покрытие 73.9%; three-way check всех 133 файлов: 0 расхождений. Smoke-gate: countries=133 (+1 GUYANA) entries=24247 errors=0, exit=0; en nominal +12 (18228), series +7 (10635 — ровно themed-count), metal +12 (17374).

**Следующая секция SCOWC:** HAITI (интро L96993 «The Republic of Haiti...»; MONETARY SYSTEM «100 Centimes = 1 Gourde», DECIMAL COINAGE, KM#155 GOURDE и др.). Проверить наличие haiti.json → new-country либо merge.


## Completed This Round (round 108)

### ✅ Round 108: GUINEA (new-country build из SCOWC 2001-Date → guinea.json, +1 запись: circ=0, comm=1) → стран **132** (+1), числитель **17902** (+1), покрытие working-tree **17902/24235 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r106 GUATEMALA / r103 GIBRALTAR): guinea.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент burundi/ecuador/gibraltar — byte-verified репродукция формулы до записи). Top-level key-порядок как у burundi/ecuador: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция GUINEA (минимальная):** START = интро «The Republic of Guinea, situated on the Atlantic Coast of...» (L96866); END = интро Гайаны «The Cooperative Republic of Guyana...» (L96896). Срез lines[96865:96895] = 30 строк. Структура дампа: интро + MONETARY SYSTEM («100 Centimes = 1 Franc») + REPUBLIC + REFORM COINAGE. Извлечение STRICT_KM_RE + DENMARK_DL_RE → **1 чанк, KM#65** (ровно 1 raw KM# header line).

**Единственная монета — KM#65 «2000 FRANCS»:** 0.900 Silver (0.6424 oz. ASW), 2002, тираж 500. Классификация locked-правилом r80/r84: precious (0.900 Silver) → **commemorative**; Subject отсутствует → **non-themed comm** (8-полевая схема, ключ series отсутствует). **circulating=[]** — оборотных монет в секции нет; пустой circulating хорошо аттестован в корпусе (**17 прецедентов**: alderney/burkina_faso/gabon/chad/congo_republic и др.).

**Конвенция номинала (корпус attested):** «2000 FRANCS» → «2000 франков»/"2000 francs" — точный прецедент **burundi.json** («5000 франков»/"5000 francs", KM#23, non-themed comm 8-полевая). Гвинейский франк (GNF) — не CFA-франк, поэтому **без суффикса КФА/cfa** (в отличие от burkina_faso.json «1000 франков КФА»/"1000 francs cfa"). Франк в ru — мужской род, им.п. мн. ч. после числительных = «франков» (burundi attested).

**Металл (r77 generic):** 0.900 Silver → «серебро»/"0.900 Silver" (is_precious=True). METAL_FIX не потребовался.

**Тираж (r103 inline-эвристика, [2]=mintage-токен):** date-line ('2002','','500') → single-year single-date-line → notes=«Тираж 500 шт.» через fmt_mintage. Годы: 2002.

**Артефакты:** кодпоинт U+00BF присутствует только в Rev-описании KM#65 (L96893, разрыв слова «figure») — ВНЕШНЕ извлекаемых полей (не попадает в схему). Guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Гейты:** guinea.json: 2309 bytes, sha256 fe59bea8…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 131→132 во всех директориях (+1 новый файл). Coverage recount: числитель 17901→17902 (+1), знаменатель 24234→24235 (+1), покрытие 73.9%; three-way check всех 132 файлов: 0 расхождений. Smoke-gate: countries=132 (+1 GUINEA) entries=24235 errors=0, exit=0; en nominal +1 (18216), series +0 (10628 — KM#65 non-themed, без series), metal +1 (17362).

**Следующая секция SCOWC:** GUYANA (интро L96896 «The Cooperative Republic of Guyana...»; MONETARY SYSTEM «$1 = 100 cents», DECIMAL COINAGE, KM#50 DOLLAR и др.). Проверить наличие guyana.json → new-country либо merge.


## Completed This Round (round 107)

### ✅ Round 107: GUERNSEY — verification-only (guernsey.json уже ПОЛОН для SCOWC-секции; +0 записей), стран **131**, числитель **17901**, покрытие working-tree **17901/24234 (73.9%)**, integrity 0

**Тип раунда — verification-only** (прецедент r100): guernsey.json существует и уже полностью покрыт SCOWC-секцией GUERNSEY → additive-merge не требует вставок (0 новых refs). Изменений в reference-файлах НЕТ; раунд документирует верификацию полноты.

**Секция GUERNSEY:** START = интро «The Bailiwick of Guernsey, a British crown dependency...» (L95282); END = интро Гвинеи «The Republic of Guinea, situated on the Atlantic Coast of...» (L96866). Срез lines[95281:96865] = 1584 строк; NOISE_GY удалил 24 строки (бегущие колонтитулы «GUERNSEY 663»…«670 GUERNSEY», PAGE-маркеры, indd) → filtered=1560. Страницы дампа: **662–670** (колонтитулы L95317=663 … L96787=670; интро до первого колонтитула = стр. 662) — совпадает с sources существующего файла «стр. 662–670». Хвост секции: KM#279 (L96842–96847) + инертные таблицы PIEDFORT (L96848, префикс P3) и MINT SETS (L96853, префиксы MS10/MS11) — STRICT_KM_RE по ним не срабатывает.

**Дифф (ключевой результат):** извлечение STRICT_KM_RE + DENMARK_DL_RE → **255 чанков, 255 уникальных refs (0 дублей)**. Существующий guernsey.json: **255 refs**. **OVERLAP=255, NEW=0, ONLY-EXISTING=0** — точное 1:1 соответствие. Секция покрыта полностью, вставок не требуется.

**Верификация достоверности (re-derivation):** год для всех 255 чанков пересчитан через format_years → **match=255, mismatch=0** (legacy-сборка faithful к дампу). Структурная целостность: circ=10, comm=245, total=255, **filled=255/255**, dups=[], записей с нестандартным порядком ключей=0. en-покрытие: nominal_en=255, metal_en=255, themed(series present)=227.

**Классификация (legacy, frozen):** circulating=10 — оборотные монеты penny→pound (KM#89/96/97/97a/149/149a/90/156/110/83). comm=245: 227 с series (themed) + 18 без series-ключа (не-themed precious: silver/gold/Copper-Nickel памятные). **KM#110** (1 фунт, Nickel-Brass) имеет в дампе Subject='Circulation Type', но классифицирован в circulating — это descriptor из каталога («тип оборота»), не тема; legacy-решение корректно и заморожено (228 subject-чанков vs 227 series-ключей объяснено именно этой записью).

**Guard-скан всего guernsey.json (whole-file):** артефакты U+00C0/U+00BF/U+FB01 = **0**, CJK/Bengali=0, запрещённый токен=0. Файл чист. В сыром дампе subject KM#240/240a/242/242a несут разрыв лигатуры (кодпоинт U+00BF в слове «Traffic»), но **предыдущая сборка уже очистила** его → committed series = «…Passager Traffic on Supersonic Aircraft» (arts=[]). Изменений не потребовалось.

**Legacy-опечатки (documented, frozen — НЕ guard-нарушения):** в series присутствуют источник-производные написания «Passager» (KM#240/240a/242/242a), «Annviversary» (KM#243/243a), «Unite of» (KM#252/252a), «Decimialization» (KM#225) — это орфография источника, сохранённая verbatim; запрещённых глифов не несут, legacy-записи заморожены (deep-equal preservation), не редактируются.

**Гейты:** изменений reference-файлов нет → coverage recount без изменений: числитель 17901, знаменатель 24234, покрытие 73.9%, стран 131. Smoke-gate (exit=0): countries=131 entries=24234 errors=0 — идентично r106 (регрессий нет; guernsey.json грузится корректно). Three-way копии guernsey.json не тронуты.

**Следующая секция SCOWC:** GUINEA (интро L96866 «The Republic of Guinea...»; MONETARY SYSTEM «100 Centimes = 1 Franc»). guatemala/guernsey закрыты → следующий раунд = новая страна GUINEA (проверить наличие guinea.json).


## Completed This Round (round 106)

### ✅ Round 106: GUATEMALA (new-country build из SCOWC 2001-Date → guatemala.json, +13 записей: circ=5, comm=8) → стран **131** (+1), числитель **17901** (+13), покрытие working-tree **17901/24234 (73.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r103 GIBRALTAR / r86 ECUADOR): guatemala.json отсутствовал во всех трёх директориях → создан с нуля из SCOWC-секции. Формат: **indent=2, CRLF, завершающий CRLF** (прецедент ecuador/gibraltar/cuba — byte-verified репродукция формулы до записи). Top-level key-порядок как у ecuador/gibraltar: issuer/issuer_ru/issuer_en/sources/catalog_number_structure/circulating/commemorative/unstructured_notes.

**Секция GUATEMALA:** START = интро «The Republic of Guatemala, the northernmost of the...» (L95149); END = интро Гернси «The Bailiwick of Guernsey, a British crown dependency...» (L95282). Срез lines[95148:95281] = 133 строк; NOISE_GT удалил 3 строки (indd/PAGE-маркеры + бегущий колонтитул «662 GUATEMALA») → filtered=130. Извлечение: STRICT_KM_RE + DENMARK_DL_RE → 13 чанков, 13 уникальных refs (0 дублей), каждый ref — ровно 1 raw KM# header line. Структура дампа: интро + MINT MARKS (L — London, Royal Mint) + REPUBLIC + REFORM COINAGE + «100 Centavos = 1 Quetzal».

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. Итог circ=5 / comm=8. Circulating — 5 базаметалльных монет без Subject: KM#276.6/277.6 (Copper-Nickel), KM#277.6a (Nickel Plated Steel), KM#283/284 (Nickel-Brass). Commemorative — 8: 6 с Subject (themed) + KM#289/290 (0.925 Silver без Subject → comm по precious-полю, ключ series отсутствует, 8-полевая схема). Themed=6 → все с series/series_en. Полей Series в секции НОЛЬ → тема только из Subject.

**Конвенции номиналов (корпус attested):**
- «CENTAVO (Un)» → «центаво (Un)»/"centavo (Un)" — пометка «(Un)» сохранена verbatim (прецедент ecuador.json «центаво (Un)»/"centavo (Un)"); интерпретация пометки не вводилась (discard-unverified-data policy, как в ecuador).
- «N CENTAVOS» → «N центаво»/"N centavos" — центаво несклоняемо (прецедент brazil/bolivia/cuba: «5/10/25/50 центаво», "N centavos").
- bare «QUETZAL» → «кетсаль»/"quetzal" — ru.wikipedia «Гватемальский кетсаль» (ISO 4217 GTQ); bare main-unit без «1» (прецедент brazil.json «реал», barbados/belize "dollar").

**Схема записей:** circulating и non-themed commemorative — 8-полевой порядок (nominal, nominal_en, years, mints, metal, metal_en, catalog_numbers, notes); themed commemorative — 10-полевой (… series, series_en после nominal_en). Совпадает с ecuador.json (KM#119 — non-themed comm без series; themed — с series/series_en = английский Subject).

**Металлы (r77 generic):** Aluminum → «алюминий»/"Aluminum"; Copper-Nickel → «медно-никелевый сплав (мельхиор)»/"Copper-Nickel"; Nickel Plated Steel → «никелированная сталь»/"Nickel Plated Steel"; Nickel-Brass → «никелевая латунь»/"Nickel-Brass"; 0.925/0.999/0.9999 Silver → «серебро»/<purity> Silver (словарь france.json). METAL_FIX не потребовался — все металлы стандартные.

**Ремонт данных (единственный):** Subject KM#291/292/293 несут артефакт переноса строки «Ibero- American» (пробел после дефиса из-за line-wrap в PDF) → исправлено на «Ibero-American» (стандартное написание сложного термина; единственное occurrence-семейство, верифицировано по контексту «Ibero-American series»). Артефакты кодпоинта U+00BF присутствуют только в Obv/Rev-описаниях (L95184/L95246/L95258) — ВНЕШНЕ извлекаемых полей (не попадают в схему); guard-скан всех строк файла (включая unstructured_notes/sources) чист: артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Тиражи (r103 inline-эвристика, [2]=mintage-токен):** notes заполнены у 7/13 через fmt_mintage → «Тираж N шт.» (KM#287 4,000; KM#288 11,000; KM#289 6,000; KM#290 3,000; KM#291 2,000; KM#292 10,000; KM#293 12,000). Пустые notes (6): тираж «—» (KM#282/KM#277.6a) или multi-date-line/multi-year чанки (KM#276.6/277.6/283/284). KM#287 «ND(2002)» → год 2002 захвачен YEAR_RE, тираж 4,000 из date-line. Годы 2001–2015; немонотонный порядок KM (…282, 276.6, 277.6, 277.6a, 283, 284, 287–293) сохранён verbatim.

**Гейты:** guatemala.json: 7745 bytes, sha256 cd0cad3a…; round-trip check (parse == file); three-way копии идентичны (references + обе bin-директории, hash-verified); file count 130→131 во всех директориях (+1 новый файл). Coverage recount: числитель 17888→17901 (+13), знаменатель 24221→24234 (+13), покрытие 73.9%; three-way check всех 131 файлов: 0 расхождений. Smoke-gate: countries=131 (+1 GUATEMALA) entries=24234 errors=0, exit=0; en nominal +13 (18215), series +6 (10628 — ровно themed-count), metal +13 (17361).

**Следующая секция SCOWC:** GUERNSEY (интро L95282 «The Bailiwick of Guernsey...»). guernsey.json УЖЕ существует → следующий раунд = additive-merge (как r104/r105), не new-country.


## Completed This Round (round 105)

### ✅ Round 105: GREECE (additive merge из SCOWC 2001-Date → greece.json, +85 записей: circ=5, comm=80) → числитель **17888** (+85), покрытие working-tree **17888/24221 (73.9%)**, integrity 0

**Тип раунда — additive merge** (прецеденты r101 GERMANY / r104 GREAT BRITAIN): greece.json уже существовал (старый euro-пайплайн — 49 записей: circ=8, comm=41; источники ru.wikipedia «Монеты евро Греции» + OpenNumismat DB) → diff-анализ против SCOWC Greece-секции выявил 85 отсутствующих чанков — все добавлены. Формат byte-verified до изменений: **indent=2, CRLF, БЕЗ завершающего переноса** (НЕ как greatbritain.json с trailing-CRLF!) — повторная сериализация воспроизводит файл ТОЧНО (pre 17286 bytes, sha256 6684acbe…). Три-way pre-state идентичен во всех трёх директориях (hash-verified до записи).

**Секция GREECE:** START = интро «The Hellenic (Greek) Republic...» (L94205); END = интро Гватемалы «The Republic of Guatemala...» (L95149). Срез lines[94204:95148] = 944 строк; NOISE_GR удалил 11 строк (running-колонтитулы «GREECE 6xx», indd/PAGE-маркеры) → filtered=933. Извлечение: STRICT_KM_RE + DENMARK_DL_RE → 107 чанков, 107 уникальных refs (0 дублей внутри секции). Overlap с существующим файлом = 22 (все сохранены как есть), only-in-new = 85 (добавлены), only-in-existing = 0.

**Классификация (locked-правило r80/r84):** precious|Subject → comm. Итог circ=5 / comm=80. Circulating — 5 базаметалльных монет без Subject: KM#211/212/213 (латунные центы 10/20/50 EURO CENT, 2007–2014), KM#214 (1 евро, биметалл), KM#215 (2 евро, биметалл). Commemorative — 80: 72 с Subject (themed) + 8 precious без Subject (серебро/золото). Themed=72 → все с series/series_en.

**Конвенции номиналов — CLASSIFICATION-AWARE (устоявшаяся асимметрия существующего файла):** существующий greece.json рендерит один и тот же номинал по-разному в зависимости от класса: circulating 2-евро (KM#188) = «€2,00»/"2 euros" (множественное число), а commemorative 2-евро (×16) = «2 EUR»/"2 euro" (без множественного числа). Новые записи следуют этой асимметрии:
- circulating центы → «€0,N»/"N euro cents" (как KM#184–186);
- circulating 1/2 евро → «€1,00»/"1 euro", «€2,00»/"2 euros" (как KM#187/188; bare-EURO denom KM#214 attested через overlap KM#187 с идентичным bare-EURO denom);
- commemorative целые евро → «N EUR»/"N euro" (как существующие «2 EUR» ×16 + стандарт france/germany).

**Схема (прецедент r101 GERMANY):** themed-записи (72) — 10-полевой ключ-порядок ('nominal', 'nominal_en', 'series', 'series_en', 'years', 'mints', 'metal', 'metal_en', 'catalog_numbers', 'notes'), где **series = series_en = английский Subject** (r101 не переводил SCOWC-темы на русский; 140/141 записей germany имеют series==series_en). Non-themed (13) — 8-полевой порядок без series/series_en. Это согласуется с собственными 2 записями greece.json, уже имеющими series_en (KM#269/281, английский текст в обоих полях).

**Металлы (r77 generic, прецедент r101):** все металлы рендерятся generic-функциями r77. Precious-металлы (серебро/золото) — НОВАЯ лексика для этого файла (legacy был только базаметалл + скандинавское золото): 0.925 Silver → «серебро»/"0.925 Silver", 0.999/0.9999/0.9167/0.9166/0.916 Gold → «золото»/<purity> Gold (совпадает с france.json: серебро, золото + проба). Биметалл-рендеринги ТОЧНО совпадают с france.json: «биметалл: никелевая латунь в центре, медно-никелевый сплав (мельхиор) в кольце»/"Bi-Metallic Nickel-Brass center in Copper-Nickel ring" (france ×3) и обратный порядок (×1). Латунированная сталь/латунь — стандарт. Расхождение с legacy-стилем «внешнее кольцо — мельхиор, внутренний диск — трёхслойный» для новых биметалл-монет принято (прецедент r101 germany: новые записи используют r77-рендеринг, legacy-стиль сохранён только у старых записей).

**Исправления Subject (верифицированы внешними не-каталожными источниками):** 2 чанка несут артефакт кодпоинта U+00BF (слитная лига «fi», повреждённая при экстракции PDF) в поле Subject — оба запрещены guard'ом, поэтому реконструированы по верифицированным внешним источникам (euro-coins.tv, fleur-de-coin.com, coin-database.com):
- KM#261: Subject «Konstantinos Kava<U+00BF> s, 150th Anniversary of Birth» → «Konstantinos Kavafis, 150th Anniversary of Birth» (Konstantinos Kavafis / C.P. Cavafy, 5 евро 2013, медно-никель-цинковый сплав, 150-летие рождения; арифметика юбилея сходится: род. 1863 → 1863+150=2013 ✓).
- KM#237: Subject «So<U+00BF> a Vempo, 100th Anniversary of Birth» → «Sofia Vempo, 100th Anniversary of Birth» (София Вембо, 10 евро серебро 2010, KM#237 подтверждён coin-database.com, 100-летие рождения; род. 1910 → 1910+100=2010 ✓). Написание «Vempo» источника сохранено (аттестованный вариант; не менялось на «Vembo»).
Оба исправления применены к series/series_en; guard-скан подтверждает отсутствие U+00BF во всех 85 новых записях.

**Тиражи (r103 inline-эвристика, [2]=mintage-токен):** notes заполнены у 72/85 через fmt_mintage → «Тираж N шт.» (формат ТОЧНО совпадает с существующим: «Тираж 750 000 шт.»). Пустые notes (13): multi-date-line чанки (5), тираж «—» или zero-date-line (KM#246). Функция r77 `mintage_note` НЕ использовалась (устарела для 3-кортежей — читает [1]=mark и спотыкается о «—»).

**Legacy-аномалии (preserve+document, как r101):** существующий файл содержит 8 дублей catalog_numbers (KM#252/253/259/269/271/272/280/281 — пары пустых и полных записей из разных источников) и 19 записей с пустым catalog_numbers. Все сохранены как есть (deep-equal preservation); дедупликация НЕ выполнялась. Новые 85 refs не коллидируют с существующими и уникальны среди себя; множество дублей в merged = множество дублей в legacy (те же 8, без изменений).

**Провенанс top-level (прецедент r101):** sources/unstructured_notes/issuer-поля сохранены БЕЗ изменений (r101 germany также не обновлял sources при SCOWC-merge). 85 новых записей происходят из SCOWC text-layer, но top-level provenance-поля legacy нетронуты (задокументировано).

**Формат/гейты:** merged greece.json: 47238 bytes, sha256 ea08a7e8…; round-trip check (parse == merged); three-way копии идентичны (references + обе bin-директории, hash-verified, pre 6684acbe → post ea08a7e8); file count unchanged 130/130/130. Preservation: legacy-префиксы deep-equal (circ 8, comm 41 нетронуты), новые 85 добавлены в конец списков (circ 8→13, comm 41→121, total 49→134). Coverage recount: числитель 17803→17888 (+85), знаменатель 24136→24221 (+85), покрытие 73.8%→73.9%; three-way check всех 130 файлов: 0 расхождений. Smoke-gate: countries=130 entries=24221 errors=0, exit=0; en nominal +85 (18202), series +72 (10622 — ровно themed-count), metal +85 (17348).

**Следующая секция SCOWC:** GUATEMALA (интро L95149 «The Republic of Guatemala...»).


## Completed This Round (round 104)

### ✅ Round 104: GREAT BRITAIN (additive merge из SCOWC 2001-Date → greatbritain.json, +16 записей: circ=1, comm=15) → числитель **17803** (+16), покрытие working-tree **17803/24136 (73.8%)**, integrity 0

**Тип раунда — additive merge** (прецеденты r93/r96/r97/r98/r101): greatbritain.json уже существовал (старый пайплайн r16 — 573 записи: circ=20, comm=553; все с catalog_numbers, 0 дублей) → diff-анализ против SCOWC GB-секции выявил 16 отсутствующих чанков (суб-варианты a/b/.1/.2, пропущенные старым пайплайном) — все добавлены. Формат byte-verified до изменений: **indent=1** (НЕ indent=2!), ensure_ascii=False/CRLF/завершающий CRLF/БЕЗ BOM — повторная сериализация воспроизводит файл ТОЧНО (pre 172721 bytes, sha256 a7dfacd1…). Три-way pre-state идентичен во всех трёх директориях (hash-verified до записи).

**Секция GREAT BRITAIN:** START = интро «The United Kingdom of Great Britain and Northern Ireland...» (L89005); END = интро Греции «The Hellenic (Greek) Republic...» (L94205). Срез lines[89004:94204] = 5200 строк; NOISE_GB удалил 90 строк (running-колонтитулы «GREAT BRITAIN 6xx», блуждающий заголовок следующей страны «GREECE 657» на L94049, indd/PAGE-маркеры) → filtered=5110. Извлечение: STRICT_KM_RE + DENMARK_DL_RE → 590 чанков, 589 уникальных refs. Overlap с существующим файлом = 573 (все сохранены как есть), only-in-new = 16 (добавлены), only-in-existing = 0.

**ДУБЛЬ ref «1266» — ДВЕ РАЗНЫЕ монеты** (source-side ref-collision): L89616 «20 PENCE» 0.999 Silver 2013 и L93755 «100 POUNDS» 0.9999 Gold 2013. Существующий committed-файл уже содержит KM#1266 = 20 пенни silver → вторая копия (100 POUNDS gold) НЕ добавляется, чтобы сохранить уникальность catalog_numbers (инвариант файла: 589 distinct / 0 дублей после merge). Задокументировано; дедупликация не выполнялась (существующая запись нетронута).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. Итог circ=1 / comm=15. 15 памятных — серебряные/золотые выпуски (precious); единственный circulating — KM#1122 «20 PENCE» Copper-Nickel mule («Note: Mule», обрат KM#990 + реверс KM#1111, ND-2008) — базаметалл без Subject/Series → circ по locked-правилу (прецедент r101 KM#A261 2-EURO mule → circulating). Все 16 новых записей без Subject/Series → key-порядок 8-полевой (без series/series_en), совпадает с существующим.

**Конвенции номиналов — РЕШЕНИЕ РАУНДА (внутренняя согласованность файла):** новые записи следуют УСТОЯВШИМСЯ конвенциям существующего greatbritain.json, а НЕ стандарту r103 (ру.wikipedia «2 пенса»/«N пенсов»). Обоснование: 16 новых записей — суб-варианты (a/b/.1/.2) существующих монет с ТЕМИ ЖЕ номиналами; рендер идентично родительским записям исключает видимую несогласованность внутри одной семьи номиналов (KM#1108a.1 «2 пенни» рядом с родителем KM#1108 «2 пенни», а не «2 пенса»). Отказ r103 от «N пенни» был scope-решением для НОВОГО файла (Гибралтар, без legacy); для additive-merge в committed-файл приоритет — согласованность artefact'а. Таблица номиналов (9 семейств): PENNY → «1 пенни»/"1 penny"; 2/5/10/20/50 PENCE → «N пенни»/"N pence"; 4 PENCE (Groat) → «4 пенни (Groat)»/"4 pence (Groat)" (исторический термин «Groat» сохранён дословно — нет корпусного прецедента транслитерации, регистр источника сохранён); POUND → «1 фунт»/"1 pound"; 2 POUNDS → «2 фунта»/"2 pounds". Все 16 denom-пар (без скобочного хвоста) верифицированы как attested в конвенциях существующего файла (verify cross-check). Расхождение со стандартом r103 задокументировано; нормализация 573 legacy-записей greatbritain.json — потенциальный отдельный раунд.

**Металлы:** все стандартные, уже в словаре существующего файла — 0.925 Silver → «серебро» (×159 в файле), 0.9166/0.9167 Gold → «золото», Copper-Nickel → «медно-никелевый сплав (мельхиор)» (×80). METAL_FIX НЕ потребовался (generic r77 ru_metal рендерит идентично существующим записям). Квалификаторы позолоты («partially gilt», «with fully gilt reverse») отбрасываются METAL_ALT и не имеют прецедента в composition-only стиле metal_en существующего файла → не сохраняются (задокументировано).

**Исправления данных (верифицированы по исходным строкам):** единственный фикс — **KM#1341b years=[]** → [2015]. Date-line чанка « (2015) — PF65 1,200» — год в скобках, YEAR_RE не захватывает (raw years=[]); родитель KM#1341 (том же 2015 фунт, никелевая латунь) имеет years=2015 (raw L90831 «2015 — PF65 40.00»), соседняя строка L90837 « (2015)» → золотой вариант того же выпуска = [2015]. Прочих фиксов не потребовалось: все 16 denom в таблице, все металлы стандартные, все subject/series пусты.

**Тиражи (r98/r103-эвристика):** notes='' у всех 16 — единственная date-line с числовым токеном ≠ «—»/«0» не встречается (либо несколько date-lines, либо тираж «—», либо Est.-строки). KM#1107a: артефакты колонки мintage «2,013»/«2,014» (похожи на года, а не на тираж) НЕ протекают — 7 date-lines → эвристика инертна; YEAR_RE не матчит числа с запятой. **Конвенция «Est.»** (прецедент east_caribbean/gibraltar): KM#1051a.2/1051b.2/1059a.2/1059b.2 имеют Est.-строки («Est. 20000»/«Est. 1500») — DENMARK_DL_RE не захватывает → notes='', годы через YEAR_RE-fallback ([2005]/[2006]).

**Артефакты дампа:** date-lines KM#902 несут лигатурный артефакт кодпоинта U+00C0 (сломанная лига в слове «Prooflike») — ВНЕШНЕ извлекаемых полей (notes='' для KM#902, date-lines не хранятся в схеме). Guard-скан всех 16 новых записей (все строковые поля): артефакты=0, CJK/Bengali=0, запрещённый токен=0.

**Формат/гейты:** merged greatbritain.json: 176406 bytes, sha256 ffc616bb…; round-trip check (parse == merged); three-way копии идентичны (references + обе bin-директории, hash-verified, pre a7dfacd1 → post ffc616bb); file count unchanged 130/130/130 (merge не добавляет файлов). Preservation: legacy-префиксы deep-equal (circ 20, comm 553 нетронуты), новые 16 добавлены в конец списков (circ 20→21, comm 553→568, total 573→589). Coverage recount: числитель 17787→17803 (+16), знаменатель 24120→24136 (+16), покрытие 73.7%→73.8%; three-way check всех 130 файлов: 0 расхождений. Smoke-gate: countries=130 entries=24136 errors=0, exit=0; en nominal +16 (18117), series +0 (10550 — у новых нет Subject/Series), metal +16 (17263).

**Следующая секция SCOWC:** GREECE (интро L94205 «The Hellenic (Greek) Republic is situated in southeastern...»).


## Completed This Round (round 103)

### ✅ Round 103: GIBRALTAR (new-country build из SCOWC 2001-Date → gibraltar.json, +709 записей: circ=46, comm=663) → числитель **17787** (+709), покрытие working-tree **17787/24120 (73.7%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r94/r95/r99/r102): gibraltar.json отсутствовал во всех трёх директориях и не отслеживался git → создан новый файл по шаблону falkland_islands.json (indent=2/ensure_ascii=False/CRLF/завершающий CRLF/БЕЗ BOM — формат byte-verified до записи, репродукция ТОЧная). Итог: circulating=46 / commemorative=663 (total 709; filled 709 — все catalog_numbers заполнены). Файл: 263775 bytes, sha256 06488aff…; three-way копии идентичны (references + обе bin-директории, hash-verified); dir files 129→130 во всех трёх.

**Секция GIBRALTAR:** START = интро «The British Colony of Gibraltar...» (L84544); END = интро Великобритании «The United Kingdom of Great Britain and Northern Ireland...» (L89005). Срез lines[84543:89004] = 4461 строк; NOISE_RE удалил 72 строки (колонтитулы «GIBRALTAR 6xx», блуждающий заголовок «GREAT BRITAIN 627» на L89003 + маркер PAGE 628 на L89004, indd/PAGE-маркеры) → filtered=4389. Структура: интро + RULERS (British) + MINT MARKS (PM — Pobjoy Mint) + MINT PRIVY MARKS (U — Unc finish) + MONETARY SYSTEM («100 Pence = 1 Pound») + BRITISH COLONY / DECIMAL COINAGE (пенни) + памятные выпуски + ROYAL COINAGE (L88851–L88995 — СОДЕРЖИМОЕ Гибралтара, не отсекать) + PROOF SETS (инертная таблица на filtered idx 4383; STRICT_KM_RE внутри неё: 0 совпадений — probe5). Легенды MINT MARKS в date-lines не извлекаются в поля → mints=[] у всех записей (locked-практика r95/r96/r99; в корпусе НОЛЬ непустых mints).

**Извлечение:** 709 чанков через STRICT_KM_RE + GIBRALTAR_DL_RE. GIBRALTAR_DL_RE = расширение DENMARK_DL_RE (r85) с пробельно-терпимым разделителем меток «[;\s]» вместо «;\s» — восстанавливает date-lines с метками через пробел («2002  PM BB 30,000», «2001  PM AB — — —...»), которые DENMARK_DL_RE (только «;») терял: KM#774 (+1 date-line), KM#1026 (тираж 30,000 восстановлен → notes), KM#1063/1063a. Базовый DATE_LINE_RE (r81) не требовался. **ДУБЛЬ ref «1322» — ДВЕ РАЗНЫЕ монеты** (source-side collision): чанк[202] «5 POUNDS» 0.925 Silver Concorde 2006 и чанк[625] «CROWN» Copper-Nickel RAF 90th Anniversary 2008 — сохранены обе как отдельные записи (решение раунда; verify подтверждает различие контента). Годовой диапазон 2001–2018 (вне диапазона 2001–2018: 0).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. circ=46 / comm=663. KM#1129 перешёл в comm после ремонта металла («0.999 SIlver» → «0.999 Silver», precious). Themed-записей (с series): 606 (Subject present: 497; series-only: 109).

**Исправления данных (верифицированы по исходным строкам):** (1) **15 чанков с пустым металлом** — METAL_ALT (r84) не содержит Electrum/Virenium; KM#1129 «0.999 SIlver» (опечатка источника, заглавная I) не матчится регистрозависимым «Silver»; KM#1293 «(No Composition)». METAL_FIX: KM#953/1011 → «Virenium» (запатентованный базаметаллический сплав Pobjoy Mint, семейство nickel-silver, 81Cu/10Sn/9Ni — внешний не-каталожный источник pobjoy.com; ru-рендеринг «вирениум» — транслитерация торгового имени); KM#1003–1010/1058–1061 → «Electrum» (9 чанков) / «0.999 Electrum» (KM#1007) / «1.000 Electrum» (KM#1058) — сплав равных частей золота и серебра (описание источника); ru-рендеринг «электрум» (ru.wikipedia, статья «Электрум»); KM#1129 → «0.999 Silver» (исправлена опечатка «SIlver»); KM#1293 → «(No Composition)» (дословно; ru «состав не указан»). (2) **KM#1272 years=[]** — дата-строка чанка начинается с «Est. 14500» без года, Subject-текст «Elizabeth II, 79th Birthday» протёк в Date-область; все сестринские выпуски серии (KM#1263–1274) датированы 2005 → YEARS_FIX [2005] (верифицировано: соседи 1271/1274 имеют years=[2005]). (3) **KM#1185 subject** содержит лигатурный артефакт кодпоинта U+00C0 (сломанная лига «fl» в слове «flag»; проверено по контексту Reichstag L85389/L88150) → SUBJECT_FIX «Red Army soldier waving flag at Reichstag in Berlin». Единственный артефакт в извлекаемых полях. (4) **KM#1060 series** «Ancient Coins.» (точка перед «Obv:» в источнике, L87888; 10 сестринских чанков серии «Ancient Coins» без точки) → SERIES_FIX «Ancient Coins».

**Конвенции номиналов (25 семейств — полная таблица в build):** PENCE — bare PENNY → «пенни»/"penny", 2 PENCE → «2 пенса»/"2 pence", N≥5 → «N пенсов»/"N pence" (ru.wikipedia: «100 пенсов, ед. ч. пенни», «Два пенса»; greatbritain.json «N пенни» — противоречит ru.wikipedia, НЕ следует). CROWN — bare → «крона»/"crown", дробные «1/N кроны»/"1/N crown" (прецедент falkland r95 «1/25 кроны»/"1/25 crown"), целые по русскому согласованию: 2 кроны, 5 крон, 32 кроны; en плюрализуется для N>1 («2 crowns», «5 crowns», «32 crowns»; прецедент germany.json). POUND — bare → «фунт», 2 → «2 фунта», N≥5 → «N фунтов» (falkland/guernsey). SOVEREIGN — bare → «соверен», 1/5 → «1/5 соверена» (род. ед. после дроби; ru.wikipedia «Четверть соверена»). ROYAL — «роял» (мужской род; tiebreaker vp-coins/Яндекс.Маркет/Авито: «Номинал: 1 роял», «десятую часть рояла»); дробные → «1/N рояла». АНГЛИЙСКИЕ номиналы — достоверно нижний регистр источника с плюрализацией N>1.

**Металлы:** generic r77 (Copper-Nickel → «медно-никелевый сплав (мельхиор)», 0.925/0.999 Silver → «серебро», Gold → «золото», Platinum → «платина», биметалл/триметалл-конструкции). Ручные ru-оверрайды (generic-путь теряет квалификаторы; прецеденты корпуса): «Bronze Plated Steel» → «сталь, плакированная бронзой» (andorra/barbados/belgium «сталь, плакированная медью»); «Copper-Nickel Silverplated» → «медно-никелевый сплав, плакированный серебром» (benin.json KM#53); «Nickel-Copper» (KM#1122) → «никель-медный сплав» (generic даёт «никель», теряет медь). Appearance-квалификаторы «Copper-Nickel color» (KM#1374.2) / «Copper-Nickel dark patina» (KM#1013) — дословно в metal_en, ru рендерит состав («мельхиор») без appearance-хвоста.

**Тиражи (r98-эвристика):** единственный год + единственная date-line + числовой токен ≠ «—»/«0»: 146 записей с notes, включая KM#1026 «Тираж 30 000 шт.» (восстановлен GIBRALTAR_DL_RE). **Конвенция «Est.»** (прецедент east_caribbean_states.json): ~240 строк «Est. NNNN» (оценочный тираж proof-выпусков) НЕ захватываются ни одним DL-regex → notes='' для этих чанков; новая конвенция «оценка» не вводилась. Прочие незахваченные year-starting строки (in-range, 248 всего): Est.=240, «In Proof»=5 (KM#926/928/929.2/931.2/933.2), «Proof — — — —»=3 (KM#1254/1257/1477); 1 строка вне диапазона «1980 -» (хвост заголовка CROWN SERIES у KM#1038, у самой KM#1038 своя дата 2003).

**Артефакты дампа:** кодпоинт U+00C0 ×48, U+00BF ×34, U+FB01 ×1 в секции — единственный артефакт ВНЕШНЕ извлекаемых полей кроме KM#1185 subject (исправлен); остальные — в Obv/Rev-описаниях (не хранятся в схеме). Guard-скан всех извлекаемых полей (denom/subject/series/metal) + всех строковых полей записей + unstructured_notes — чист (артефакты=0, CJK/Bengali=0, запрещённый токен=0).

**Формат/гейты:** gibraltar.json после build: 263775 bytes, sha256 06488aff…; round-trip check (parse == build); three-way копии идентичны (hash-verified); coverage recount: числитель 17078→17787 (+709), знаменатель 23411→24120 (+709), покрытие 73.7%; three-way check всех 130 файлов: 0 расхождений. Smoke-gate: countries=130 entries=24120 errors=0, exit=0; en nominal=18101 (+709), series=10550 (+606 — ровно themed-счёт), metal=17247 (+709).

**Следующая секция SCOWC:** GREAT BRITAIN (интро L89005 «The United Kingdom of Great Britain and Northern Ireland...»; greatbritain.json СУЩЕСТВУЕТ в старой схеме r16 — для будущего раунда нужно additive-merge/schema-решение).


## Completed This Round (round 102)

### ✅ Round 102: GHANA (new-country build из SCOWC 2001-Date → ghana.json, +16 записей: circ=7, comm=9) → числитель **17078** (+16), покрытие working-tree **17078/23411 (72.9%)**, integrity 0

**Тип раунда — new-country build** (прецеденты r94/r95/r99): ghana.json отсутствовал во всех трёх директориях и не отслеживался git → создан новый файл по шаблону falkland_islands.json (indent=2/ensure_ascii=False/CRLF/завершающий CRLF/БЕЗ BOM — формат byte-verified до записи, репродукция ТОЧная). Итог: circulating=7 / commemorative=9 (total 16; filled 16 — все catalog_numbers заполнены). Файл: 12569 bytes, sha256 7349873d…; three-way копии идентичны (references + обе bin-директории, hash-verified); dir files 128→129 во всех трёх.

**Секция GHANA:** START = интро «The Republic of Ghana...» (L84435); END = интро Гибралтара «The British Colony of Gibraltar...» (L84544). Срез lines[84434:84543] = 109 строк; NOISE_RE не удалил НИ ОДНОЙ строки (filtered=109 — секция чистая). Блуждающий колонтитул «GIBRALTAR 603» (L84434) находится ПЕРЕД началом среза — артефакт класса «GAMBIA, THE 583» (r99/r100), вне среза, defensive-запись в NOISE_RE не сработала (не нужна). Структура: интро + MONETARY SYSTEM («1 Cedi = 100 Pesewas, 1965-2007»; «1 (new) Cedi = 10,000 (old) Cedis, 2007-») + REPUBLIC / DECIMAL COINAGE (KM#36 — единственный выпуск старой эпохи седи, 2003, Gorilla family) + REFORM COINAGE / 2007- (KM#37–42 — оборотная реформа нового седи, все 2007) + памятные выпуски 2013 (KM#50/51 «Birth of Prince George»; KM#43/45 — 5 CEDIS .999 Silver; KM#47/48/49 «60th Anniversary - East African Safari Rally» Gold/Platinum; KM#44/46 — 20 CEDIS .999 Silver). Маркеров MINT SETS/PROOF SETS/BULLION COINAGE в секции НОЛЬ (diag: все пустые) — отсечение не требовалось. Легенды MINT MARKS нет → mints=[] у всех записей (locked-практика r95/r96/r99).

**Извлечение:** базовый DATE_LINE_RE (r81) — немецкое расширение r85 НЕ требовалось (ганские date-lines стандарта: «2003 — — —...», «2007 ————...», «2013  2,000...»). Строки «2013  IRB —...» (KM#50/51) и «2013  Proof ...» (KM#47/48/49) не матчатся DATE_LINE_RE (нечисловой токен IRB/Proof между годом и тиражом) → dl=0 у этих 5 памятных чанков; YEAR_RE захватывает 2013 → years полны. 16 чанков KM#36–51, дублей refs нет, годовой диапазон 2003–2013 (вне диапазона 2001–2018: 0).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm. circ=7 (KM#36–42 — базаметалльные decimal-выпуски без Subject/Series: Copper-Nickel, Copper Plated Steel, Nickel Clad/Plated Steel, Bi-Metallic Brass center in Nickel Plated Steel ring) / comm=9 (KM#43–51 — драгметаллы .999 Silver/.999 Gold/.900 Gold/.999 Platinum и/или Subject). Оверрайды НЕ потребовались (все comm-чанки имеют precious-металл или явный Subject). Themed-записей (с series): 5 — KM#47/48/49 («60th Anniversary - East African Safari Rally») + KM#50/51 («Birth of Prince George»); KM#43/44/45/46 (precious, без Subject/Series) — без поля series (key-порядок CIRC_K в commemorative — прецедент r101 Germany).

**Исправления данных (верифицированы по исходным строкам):** (1) KM#36 years — строка «2007-» (L84454) является заголовком секции REFORM COINAGE, но попадает в region чанка KM#36 через YEAR_RE → generic-извлечение даёт years=[2003, 2007]; в исходнике у KM#36 ровно одна date-line «2003 — — — 1.50 2.00 2.50» (L84452) → исправлено на [2003] (монета Gorilla family — выпуск старой эпохи седи 2003 года; assert pre-state [2003, 2007] + проверка исходных строк L84452/L84454). (2) KM#50/51 metal — generic METAL_ALT обрывает «Silver Plated Copper-Nickel» до «Silver Plated Copper» (альтернатива `Silver\s+Plated\s+Copper` без продолжения); исходные строки L84494/L84500 содержат полную структуру «0.000 Silver Plated Copper-Nickel» → исправлено на «0.000 Silver Plated Copper-Nickel» (прецедент r101 Germany — ручной METAL_FIX, верифицированный по исходным строкам; assert pre-state + проверка L84494/L84500).

**Конвенции номиналов (семейства CEDI/CEDIS/PESEWA/PESEWAS — новые, прямого корпусного прецедента нет; опора: ru.wikipedia «Ганский седи» + африканский прецедент gambia.json):** bare CEDI → «седи»/"cedi" (имя существительное ед. ч.; ru.wikipedia: «1 седи», заголовок статьи; locked bare-denom practice); N CEDIS → «N седи»/"N cedis" (неизменяемое заимствование после числительного; ru.wikipedia: «Банкнота 50 седи», «1, 2, 5, 10, 20, 50, 100 и 200 седи»); bare PESEWA → «песева»/"pesewa" (имя дробной единицы ед. ч.; ru.wikipedia: «песева (1⁄100)»; параллель gambia.json bare dalasi «даласи»); N PESEWAS → «N песев»/"N pesewas" (родительный мн.; ru.wikipedia: «5 песев», «10 песев», «20 песев», «50 песев»; параллель gambia.json «50 бутутов» — но там иное окончание, опора на ru-источник). АНГЛИЙСКИЕ номиналы — достоверно нижний регистр источника («cedi», «5 cedis», «pesewa», «5 pesewas»; прецедент gambia.json «50 bututs»/"dalasi").

**Металлы:** Copper-Nickel → «медно-никелевый сплав (мельхиор)» (generic r77); Copper Plated Steel → «сталь, плакированная медью» (r75/r77); Nickel Clad/Plated Steel → «никелированная сталь» (r75/r77); 0.999 Silver → «серебро», 0.999/0.900 Gold → «золото», 0.999 Platinum → «платина» (generic; purity-префиксы сохранены в metal_en: «0.999 Silver»/«0.900 Gold»/«0.999 Platinum» — прецедент r101 Germany). Ручные ru-оверрайды (generic-путь r77 теряет квалификаторы; прецеденты корпуса): KM#42 «Bi-Metallic Brass center in Nickel Plated Steel ring» → «биметалл: латунь в центре, никелированная сталь в кольце» (generic part_ru даёт «...сталь в кольце», теряя никель-квалификатор; прецеденты canada/egypt/ethiopia/israel/botswana — полный рендер пластинированной стали); KM#50/51 «0.000 Silver Plated Copper-Nickel» → «медно-никелевый сплав, плакированный серебром» (generic даёт «медь, плакированная серебром» — теряет никель; прямой прецедент benin.json KM#53 «Copper-Nickel Silver plated» → «медно-никелевый сплав, плакированный серебром»).

**Тиражи (r98-эвристика):** единственный год + единственная date-line + числовой токен ≠ «—»/«0»: 3 записи — KM#43 «Тираж 2 000 шт.», KM#44/KM#46 «Тираж 500 шт.»; остальные notes='' (токены «—» у KM#36–42/45 или dl=0 у KM#47–51). mints=[] у всех 16 записей.

**Артефакты дампа:** лигатурный кодпоинт U+00BF («fi» с потерянным пробелом) — ровно 5 occurrences в секции, все ВНЕ извлекаемых полей (Obv/Rev-описания не хранятся в схеме): KM#41 Rev (слово «figure» отображается повреждённым, L84482), Obv KM#43/44/45/46 (слово «field» отображается повреждённым, L84508/L84530/L84513/L84535). Guard-скан всех извлекаемых полей (denom/subject/series/metal) + всех строковых полей записей + unstructured_notes — чист (артефакты=0, CJK/Bengali=0, запрещённый токен=0). Кодпоинт U+00BF верифицирован по исходным строкам (probe: ровно 5 вхождений в секции).

**Формат/гейты:** ghana.json после build: 12569 bytes, sha256 7349873d…; round-trip check (parse == build); three-way копии идентичны (hash-verified); coverage recount: числитель 17062→17078 (+16), знаменатель 23395→23411 (+16), покрытие 72.9%; three-way check всех 129 файлов: 0 расхождений. Smoke-gate: countries=129 entries=23411 errors=0, exit=0; en nominal=17392 (+16), series=9944 (+5 — ровно themed-счёт), metal=16538 (+16).

**Следующая секция SCOWC:** GIBRALTAR (интро L84544 «The British Colony of Gibraltar...»).


## Completed This Round (round 101)

### ✅ Round 101: GERMANY (additive merge из SCOWC 2001-Date → germany.json, +161 записей: circ=11, comm=150) → числитель **17062** (+161), working-tree покрытие **17062/23395 (72.9%)**, integrity 0

**Тип раунда — additive merge** (прецеденты r93/r96/r97/r98): germany.json уже существовал (старый формат: ru.wikipedia «Монеты евро Германии» — 8 circulating + записи Bundesländer/OpenNumismat — 48 commemorative; 41 заполненных / 15 пустых catalog_numbers задокументированы ранее) → diff-анализ против SCOWC-секции выявил 161 отсутствующих чанка — все добавлены. Формат byte-verified до изменений: indent=2/ensure_ascii=False/CRLF/БЕЗ завершающего переноса/БЕЗ BOM — повторная сериализация воспроизводит файл ТОЧНО (24242 bytes, sha256 16e1f0e6…).

**Секция GERMANY:** START = интро «The Federal Republic of Germany...» (L80538); END = интро Ганы «The Republic of Ghana...» (L84435). Срез lines[80537:84434] = 3897 строк; NOISE_RE отфильтровал running-колонтитулы («GERMANY - FEDERAL REPUBLIC 585»), indd и PAGE → filtered=3844. Структура: интро + MINT MARKS (легенда A — Берлин, D — Мюнхен, F — Штутгарт, G — Карлсруэ, J — Гамбург) + MONETARY SYSTEM + EURO COINAGE + STANDARD COINAGE (эпоха pfennig/mark, KM#105–206) + памятные блоки (KM#215–369) + инертные таблицы MINT SETS/PROOF SETS. Отсечение по маркеру MINT SETS (filtered-idx 3372; assert: маркер ровно один, после отсечения ни одного KM#-чанка — все 191 чанк до маркера).

**Извлечение — критическая проблема решена:** немецкие date-lines несут буквы монетных дворов («2001 A 78,000 PF65 5.00») — базовый DATE_LINE_RE (r81) требует заключительного привиза «(a)» → dl==0 у всех 191 чанков. Применён прецедент Дании r85 (DENMARK_DL_RE с необязательной группой инициалов): dl==0 сократилось 191→5, захвачено 1719 date-lines. Инициалы не извлекаются в поля (locked-практика — как в Дании r85); mints=[] у всех новых записей. Оставшиеся 309 несовпавших строк — «Sets only»/«Est.»/«Prooflike»/«Inc. above»: регуляркой корректно не захватываются.

**Математика merge:** file refs парсятся в 43 части → 30 уникальных (41 заполненных записей, 2 мульти-ref); overlap=30 (сохранены как есть), missing=161 (все добавлены), orphan=0. Итог: circulating 8→19 (+11), commemorative 48→198 (+150). Новые записи добавлены в конец списков в современном key-порядке (CIRC_K/COMM_K — схема r98 France); старые записи не тронуты (preservation asserts: deep-equal префиксов).

**Классификация (locked-правило r80/r84):** precious|Subject|Series → comm: по правилу circ=13/comm=148 + ручные оверрайды KM#328/348 (тематические базаметалльные выпуски без Subject/Series — реверс «Old lady with Hansel and Gretel» и полимерный выпуск с гравировкой края «BLAUER PLANET EARTH»; прецедент France r98 KM#1633/1723/1691) → итог circ=11/comm=150. Circulating-набор: pfennig/mark-эпоха 2001 (KM#105/106a/107/108/109.2/110/140.1 — переходные выпуски до евро) + euro-оборотные (KM#254 10 EURO CENT Brass 2007–2018, KM#257 1 EURO 2007–2018, KM#214 2 EURO 2002–2006, KM#A261 2 EURO mule 2008).

**Исправления данных (верифицированы по исходным строкам):** лигатурные артефакты дампа (кодпоинт U+00BF = «fi» с потерянным пробелом): subject KM#290 восстановлен в «German Unification, 20th Anniversary», KM#345 → «25th Anniversary of German Reunification»; KM#226 «Ill-f ated» → «Ill-fated» (артефакт пробела); KM#286 «Wûrzburg» → «Würzburg» (замена ü на û; KM#225 печатает München корректно — несогласованность кодировки источника); опечатки источника: KM#266 «Aniversary» → «Anniversary», KM#294 «Archaology» → «Archaeology»; KM#300a «Til Eulenspiegel» → «Till Eulenspiegel» (двойник KM#300 печатает «Till»); висячий предлог «of» отсечён в KM#309/309a (обрыв источника перед Obv:); металл полимерных монет KM#348/357 нормализован (дублирующий начальный токен + обрыв строки дампа → полная структура «Copper-Nickel center in blue/red polymer ring with Copper-Nickel outer ring»; ru-резюме «медно-никелевый сплав в синем/красном полимерном кольце»); систематическая примесь Edge Lettering в 12 subjects (KM#290/291/295/298/299/299a/300/300a/301/301a/302/302a) — поле Subject в дампе не закрывается маркером «Edge Lettering:», хвост отсечён по маркеру.

**Конвенции номиналов:** семейство PFENNIG — bare → «пфенниг»/"pfennig", N=2–4 → «N пфеннига» (родительный ед.), N≥5 → «N пфеннигов» (родительный мн.; прямого корпусного прецедента нет — новая конвенция по образцу finland.json «марка»/«5 марок»); семейство MARK — bare → «марка»/"mark", N=2–4 → «N марки», N≥5 → «N марок» (прецеденты finland/bosnia_herzegovina); семейство EURO по правилам r98 France: N EURO → «N EUR»/"N euro", 10 EURO CENT → «€0,10»/"10 euro cents" (стиль KM#1285 france.json), bare EURO → «1 EUR»/"1 euro" (KM#257 — достоверный оборотный 1-евро, не аномалия bare-EURO Франции r98).

**Тиражи (r98-эвристика):** единственный год + единственная date-line + числовой токен ≠ «—»/«0»: 46 записей. KM#A261 («Inc. above») и чанки со строками «Sets only»/«Est.» — notes=''. mints=[] у всех новых записей: секция имеет явную легенду MINT MARKS и буквы дворов в date-lines, но извлечение меток не выполняется по locked-практике (прецедент Дании r85).

**Сохранённые аномалии (committed data + source-faithful):** 13 дублирующихся refs в старых записях (пары русско- и англоязычных описаний одних и тех же монет — KM#366×2/KM#337×2 и др.), 15 записей с пустыми catalog_numbers — не тронуты, дедупликация не выполнялась; опечатки источника сохранены достоверно: KM#342/342a «Maritime Sear and Rescue Service», KM#349 «FairyTales» (слитно), KM#267 «Lubeck»; в series KM#229 сохранена редакторская пометка каталога «Mint determination same as KM-223»; KM#A261 — mule-монета 2-EURO («Note: Mule with old reverse Euro Zone map»), классифицирована circulating по locked-правилу; тема записи берётся из Subject с приоритетом над Series (правило r98): у 20 чанков с явной серией (UNESCO World Heritage Sites — 12, German Forest Trees — 6, Grimm's Fairy Tales — 2) в поле series оказывается Subject-имя объекта. Внутреннее разночтение каталога: 10-EURO выпуски печатаются в разных металлах — .925 Silver (KM#215–294, 2002–2010), парные Cu-Ni/.625 Silver (KM#295a–344a, 2011–2015); извлечение достоверно, сохранено.

**Формат/гейты:** germany.json после merge: 88328 bytes, sha256 2c538ea4…; three-way копии идентичны (references + обе bin-директории, hash-verified); guard-скан чист (артефакты=0, CJK/Bengali=0, запрещённый токен=0 — новая область только); coverage recount: числитель 16901→17062 (+161), знаменатель 23234→23395 (+161), покрытие 72.9%; three-way check всех 128 файлов: 0 расхождений. Smoke-gate: countries=128 entries=23395 errors=0, exit=0; en nominal=17376 (+161), series=9939 (+140 — ровно themed-счёт), metal=16522 (+161).

**Следующая секция SCOWC:** GHANA (интро L84435 «The Republic of Ghana...»).


## Completed This Round (round 100)

### ✅ Round 100: GABON + GAMBIA + GEORGIA (verification-only — все три файла завершены относительно SCOWC-секций; ноль изменений данных) → числитель 16901 (без изменений), покрытие working-tree 16901/23234 (72%), integrity 0

**Тип раунда — verification-only:** директива «разбери каждую страницу каждого каталога» применена к трём последовательным SCOWC-секциям после FRENCH POLYNESIA. Все три reference-файла уже существовали (gabon/gambia созданы в раунде 42 — коммит `e8fc5dc` «GABON + GAMBIA from SCOWC 2001-Date text-layer, one page p584 (printed 583)»; georgia.json — раунд 38, коммит `a6c387b` «GEORGIA from SCOWC 2001-Date text-layer (19 entries: 3 circ + 16 comm)») → план additive merge; diff-анализ показал полное покрытие всех трёх секций → ноль изменений данных, покрытие не изменилось.

**GABON (L80210–L80355, 146 строк):** секция = интро + MINT MARKS («(a) - Paris, privy marks only» / «(t) - Poissy, privy marks only, thunderbolt») + REPUBLIC + DECIMAL COINAGE; таблиц MINT SETS/PROOF SETS нет (отсечение не требуется). 25 чанков — все precious (0.999 Silver ×23, 0.999 Gold ×2): KM#18–22 (1000 FRANCS, животные, 2012), KM#15.1–15.5 (1000 FRANCS CFA, серия Springbock с Subject), KM#26.1/26.2/30/34.1/34.2/38.1/38.2 (животные 2013–2016), KM#A21/23/27/31.1/31.2 (2000 FRANCS CFA), KM#24/32 (5000 FRANCS CFA золото), KM#25 (10000 FRANCS CFA серебро 8.991 oz ASW). gabon.json: circ=0/comm=25 — все 25 refs присутствуют, missing=∅, orphan=∅, field-diff (кроме notes) = 0. mints=[] естественны: буквы маркеров отсутствуют во всех date-lines. Расхождение задокументировано и сохранено: r98-эвристика добавила бы тиражи в notes 8 записям (KM#18–21 «2,000», KM#A21/23 «500», KM#24 «1,000», KM#25 «300») — в файле notes='' → preservation committed-данных.

**GAMBIA (L80356–L80407, 52 строки):** секция = интро + RULER (British until 1970) + REPUBLIC + DECIMAL COINAGE («100 Bututs = 1 Dalasi»); ровно 3 чанка: KM#58a (50 BUTUTS, Nickel Plated Steel, 2008/2011), KM#72 (DALASI золото, Subject «7th Conference of the African Union in Banjul», 2006 — токен тиража «Proof» нечисловой → notes='' корректно), KM#59a (DALASI, Nickel Plated Steel, 7-sided, 2008/2011). gambia.json: circ=2/comm=1 — все 3 refs присутствуют, missing=∅, orphan=∅. Расхождение задокументировано и сохранено: формат лет «2008, 2011» (старый формат через запятую) против современной конвенции «2008—2011».

**GEORGIA (L80408–L80537, 130 строк):** секция = интро + MONETARY SYSTEM («100 Thetri = 1 Lari») + INDEPENDENT STATE (C.I.S.) + STANDARD COINAGE (13 чанков) + BULLION COINAGE (6 чанков Golden Fleece золото KM#96–101). georgia.json: circ=3/comm=16 = 19 — все 19 refs присутствуют, missing=∅, orphan=∅, field-diff (кроме series/notes) = 0. Задокументированные расхождения (всё сохранено): (1) old-format конвенция хранит rev-описания в поле "series" для чанков без Subject — KM#92/103 «UEFA Winners Cup and soccer player», KM#93/102 «Map with Baku-Tbilisi-Ceyhan route», KM#104/105 «Exterior of Bird's Nest Stadium, torch», KM#96–101 «Golden Fleece»; (2) классификационное расхождение: KM#92/93 (Copper-Nickel, без Subject в источнике) — comm в файле, но circ по locked-правилу r80/r84 → классификация файла сохранена (committed data); (3) KM#107 subject-артефакт дампа (лигатурный кодпоинт U+00C0 в слове «Tiflis») — файл уже содержит чистый «Tiflis» (починен при создании файла, раунд 38), артефакт существует только вне файла; (4) KM#97 «Golden Feece» — достоверно повторяет опечатку источника (L80512 «Rev: Golden Feece») → сохранено как source-faithful аномалия; (5) r98-эвристика добавила бы тиражи в notes 10 записям (KM#92/93/95/96/102/103/104/106/107/108) — в файле notes='' → preservation.

**Аномалия колонтитула «GAMBIA, THE 583» разрешена:** строка перед интро Габона — аномальный running header текстового слоя дампа (коммит-сообщение раунда 42 «one page p584 (printed 583)» объясняет путаницу смещения страниц); реальное интро Гамбии — L80356. На данные не влияет: границы секций определены по уникальным интро-текстам (все три пары интро уникальны, assert прошли).

**Формат/гейты:** все три файла byte-verified: indent=2/CRLF/trailing CRLF/БЕЗ BOM; three-way копии идентичны (gabon 7835 bytes sha256 3ea400ac…, gambia 1351 bytes sha256 e2bcf696…, georgia 7023 bytes sha256 030ea2ad…); guard-скан чист (артефакты=0, CJK/Bengali=0, запрещённый токен=0); catalog_numbers заполнены: gabon 25/25, gambia 3/3, georgia 19/19. Покрытие не изменилось: 16901/23234 (72%). Smoke-gate не выполнялся — изменений данных нет, результат идентичен раунду 99 (countries=128 entries=23234 errors=0).

**Следующая секция SCOWC:** GERMANY (интро L80538 «The Federal Republic of Germany...»; колонтитул «GERMANY - FEDERAL REPUBLIC 585» на L80537). germany.json существует (заполнено 41/56, 15 незаполненных задокументированы ранее) — анализ объёма pending: размер SCOWC-секции Германии vs 56 записей файла → возможен additive merge по образцу FRANCE r98.


## Completed This Round (round 99)

### ✅ Round 99: FRENCH POLYNESIA (new-country build → новый french_polynesia.json из SCOWC, +11 записей: circ=11, comm=0) → числитель 16901 (+11), working-tree покрытие 16901/23234 (72%), integrity 0

**Ключевое — план подтверждён как new-country build:** french_polynesia.json отсутствовал во всех трёх references-директориях и не трекался в git → new-country build (шаблон r94/r95: falkland_islands.json). Формат шаблона byte-verified до изменений: indent=2/ensure_ascii=False/CRLF/trailing CRLF/БЕЗ BOM — повторная сериализация воспроизводит шаблон ТОЧНО.

**Секция FRENCH POLYNESIA SCOWC:** START = интро «The Territory of French Polynesia...» (L80025); END = интро Габона «The Gabonese Republic...» (L80210). Срез lines[80024:80209] = 185 строк; NOISE_RE удалил 3 строки (indd, PAGE 584, аномальный колонтитул «GAMBIA, THE 583») → filtered=182. Структура: интро + RULER (French) + MINT MARKS («- Paris, privy marks only») + MONETARY SYSTEM («100 Centimes = 1 Franc») + FRENCH OVERSEAS TERRITORY / DECIMAL COINAGE (KM#8–14a; порядок дампа = порядок номиналов FRANC→100 FRANCS) + инертная таблица MINT SETS (L80202).

**Аномалия колонтитула:** строка «GAMBIA, THE 583» стоит непосредственно перед интро Габона — аномальный колонтитул текстового слоя дампа (реальное интро Гамбии — L80356; у секции Габона собственного колонтитула нет). Отфильтрован как шум NOISE_RE; граница секции определена по тексту интро (оба интро уникальны, assert прошёл).

**Отсечение inert-таблицы:** срез обрезан по маркеру MINT SETS (filtered-idx 177, удалено 5 хвостовых строк; assert: маркер ровно один, после отсечения ни одного KM#-чанка). Строки MS1–MS3 содержат «KM#8-14» в колонке Identification — STRICT_KM_RE не матчит (якорь по началу строки + отсутствие пробела после «#»), отсечение чист.

**Классификация (r80/r84 field-rule locked):** precious|Subject|Series → comm. Все 11 записей — базаметалльные decimal-выпуски без полей Subject/Series → circulating=11 / commemorative=0.

**Датирование:** все выпуски 2001–2011 (фильтр 2001–2018; вне диапазона 0). KM#11 — две variant-строки года 2007 («Coin rotation» / «Medal rotation») не матчатся DATE_LINE_RE (нечисловой токен) → dl=10, но YEAR_RE захватывает 2007 из обеих строк → years полны ('2001—2011').

**Тиражи:** все чанки многолетние/много-date-line → notes='' у всех 11 записей (правило r98: единственный год + единственная date-line + числовой токен; diag: 0 кандидатов).

**mints=[]:** легенда MINT MARKS «- Paris, privy marks only» не даёт явного сопоставления маркера с двором (буква маркера утрачена в текстовом слое; ср. легенду Габона «(a) - Paris, privy marks only» / «(t) - Poissy... thunderbolt»); все date-lines несут привизку «(a)» — извлечение не выполняется по locked-практике корпуса (r95 Falkland / r96 FIJI).

**Конвенции номиналов (семейство FRANC):** bare FRANC → «франк»/"franc" (r77; прецедент France r98); N FRANCS при N≥5 → «N франков»/"N francs" (r77: burundi/dr_congo/comoros/djibouti); N=2 → «2 франка»/"2 francs" — родительный ед. после 2–4 (норма русской грамматики; прямой прецедент central_african_states.json KM# 17). Задокументировано расхождение корпуса: france.json (раунд 98) содержит «2 франков» ×2 по generic-правилу r77 — исправление committed-данных вне зоны этого раунда (preservation).

**Металлы:** Aluminum → «алюминий», Nickel → «никель», Copper-Nickel → «медно-никелевый сплав (мельхиор)», Aluminum-Bronze → «алюминиевая бронза» (r77); Nickel-Bronze → «никелевая бронза» — кастомный оверрайд без прецедента корпуса (generic-путь r77 терял никель-квалификатор; параллель r77 «никелевая латунь»; australia.json хранит непереведённую old-format запись).

**Артефакты дампа:** лигатурные кодпоинты U+00C0/U+00BF в Obv-описаниях (потерянный пробел после артефакта), U+FB01 в заголовке таблицы MINT SETS — только вне извлекаемых полей; guard-скан всех полей чист.

**Apply mechanics:** новый файл записан в references + обе bin-директории (pre-state check: файл отсутствует во всех трёх); hash-verified копирование (sha256 433ca1d5…, 7806 bytes); счётчики 127→128 во всех трёх директориях; three-way byte-identity invariant сохранён.

**Гейты:** coverage числитель 16890→**16901** (+11 точно), знаменатель 23223→**23234** (+11 = новый файл; без dilution — краулер закрыт, все файлы tracked). **Smoke gate точен:** countries=127→**128**, entries 23223→**23234** (+11), errors=**0**; en nominal +11 (17215), series **+0** (9799 — comm нет), metal +11 (16361).

**Закрытие краулера (коммит `e75c71d`, вне файлов этого раунда):** estonia.json = ровно один entry-diff (KM# 64 circulating[3], только +obverse_url, формат не тронут); east_timor (+83)/el_salvador (+2)/england (+212)/eritrea (+1) верифицированы как Commons-схема (0 catalog_numbers, все commons URL, сканы чисты); bin-sync в обе директории (hash-verified), счёт 123→127, полная three-way идентичность всех 127 файлов: ноль расхождений; post-sync smoke countries=127 entries=23223 errors=0. **finland.json revert:** внешнее переформатирование в 11:35:35 (HEAD blob indent=2/LF → WT indent=1/CRLF, git diff 2028/2028; parsed objects identical=True; WT байтово воспроизводимо json.dumps(indent=1)+CRLF) → reverted по прецеденту r90 cyprus (форматный шум не коммитится); refs-копия снова байтово идентична обеим bin-копиям (75766 bytes, sha256 36a171cb…). Краулер закрыт (PID отсутствует, python-процессов нет).

**Отложено (без изменений):** решение по двойному файлу Боснии — за пользователем; армянский bullion-спилловер (p50 KM#196–291) и секция Belgium SCOWC (p196–203) — pending Commons-schema решения; дыры Latvia 4 / Armenia 3 / Ukraine 300 / USA 12 / Germany 15 / Poland 10 («ZàOTY» mojibake) — document-only.

**Следующая секция SCOWC:** GABON (интро L80210; первые чанки — серебряные proof 1000 FRANCS KM#18–22, далее CFA-франки).


## Completed This Round (round 98)

### ✅ Round 98: FRANCE (additive merge → существующий france.json из SCOWC, +993 записей: circ=8→27 + comm=29→1003) → числитель 16890 (+993), working-tree покрытие 16890/23223 (72%), integrity 0

**Ключевое открытие — план раунда подтверждён как merge:** france.json УЖЕ существует (37 записей, 22 уникальных refs) → additive merge, не new-country build. Состав файла до merge: circulating — euro-записи ru.wikipedia «Монеты евро Франции» (KM#1282–1288 + мульти-ref «KM# 105; KM# 1289», годы 1999—2016, стиль «€N,NN»); commemorative — юбилейные 2-EURO записи OpenNumismat (refs KM#1459/1460/1590/1676/1789/1846/1894/2094/2102/2174/2192/2256/2281 + 12 записей с пустыми catalog_numbers). Формат файла byte-verified до изменений: indent=2/ensure_ascii=False/CRLF/БЕЗ trailing newline/no BOM — повторная сериализация воспроизводит оригинал ТОЧНО (sha256 pre-state зафиксирован в apply-скрипте).

**Секция FRANCE SCOWC:** START = интро «The French Republic...» (L73202); END = интро Френч-Полинезии «The Territory of French Polynesia...» (L80025). Срез lines[73201:80024] = 6823 строк; NOISE_RE удалил 138 строк (indd, PAGE, колонтитулы «FRANCE 537–581» в обоих порядках — regex заякорен по `\s*$`, поэтому «FRANCE» не матчит протёкший хвостовой «FRENCH POLYNESIA») → filtered=6685. Структура: интро + MONETARY SYSTEM (евро-эпоха) + реформенные выпуски финальных франков (KM#925–964, KM#1008.2 — датированы только 2001) + euro COINAGE (включая разделение 2001–2006 / 2007–2014) + высокономинальные коллекционные выпуски Monnaie de Paris + инертные таблицы MINT SETS/PROOF SETS.

**Отсечение inert-таблиц:** срез обрезан по маркеру MINT SETS (filtered-idx 6579, удалено 106 хвостовых строк; PROOF SETS L79981 внутри отсечённого хвоста) — assert: маркер ровно один, после отсечения ни одного KM#-чанка.

**Diff-анализ (ядро раунда):** 1014 KM#-чанков дампа vs 22 refs файла → **ровно 993 отсутствующих** — все добавлены (21 из 22 file-refs присутствует в дампе). Обратный diff: единственный orphan «km 105» существует только в файле — внутри мульти-ref записи «KM# 105; KM# 1289»; сохранён без изменений. После merge все 1014 refs секции представлены + file-orphan сохранён; записей файла 37→1030 (circ 8→27, comm 29→1003); coverage france: 1018/1030 заполнено (circ 27/27, comm 991/1003 — 12 незаполненных = старые записи с пустыми catalog_numbers).

**Классификация (r80/r84 field-rule locked):** precious|Subject|Series → comm. Итог: circ=19 / comm=974 = 709 themed (поле Subject/Series присутствует; theme = Subject при наличии обоих полей) + 262 precious-only + 3 ручных оверрайда: KM#1633 (Olympique Lyonnais, Al-Bronze 1-1/2 EURO, 2009), KM#1723 (Girondins de Bordeaux, 2010), KM#1691 (Marcel Dassault/Mirage III, 2010) — тематические базаметалльные выпуски без поля Subject/Series → comm. Locked circ ref set (19): реформенная эпоха 925.1/925.2, 926a.1/926a.2, 928, 929, 930, 931.1/931.2, 933, 942.1/942.2, 964.2 + три-металльный паттерн Mont St. Michel 1008.2 + обиходные евро 2007–2014 KM#1410–1414.

**Конвенции номиналов (новые в этом раунде):** N EURO → «N EUR»/"N euro" (правило r93; существующий файл уже имеет «2 EUR»); дроби: ru десятичной запятой («1,5 EUR»/«0,25 EUR»), en достоверно («1-1/2 euro»/"1/4 euro"); N EURO CENT → «€0,N»/"N euro cents" (стиль существующих KM#1285–1287 и всех файлов еврозоны; дамп печатает единственное «EURO CENT» для всех сумм); семейство FRANC по r77: bare FRANC → «франк»/"franc", N FRANCS → «N франков»/"N francs", «1/2 FRANC» → «0,5 франка»/"1/2 franc"; весовые номиналы (официальный курс конвертации 6,55957 FRF/EUR): ru десятичная запятая + родительный ед. («6,55957 франка», «65,5957 франка», «655,957 франка»), en достоверно lowercase; CENTIME: bare → «сантим»/"centime" (достоверное ед. число), N CENTIMES → «N сантимов»/"N centimes". Деномы: 33 уникальных, сумма 993 (assert Counter).

**Аномалия bare-EURO (решение задокументировано):** KM#1413 — обиходный 1-евро выпуск 2007–2014 (7,50 г биметалл; проверен во внешнем не-каталожном источнике Foronum) → «1 EUR»/"1 euro" (правило r97). 10 коллекционных proof-монет Monnaie de Paris (KM#1464/1470/1486/1490–1493/1495/1514/1587) напечатаны в SCOWC как bare «EURO» — дробная часть номинала утрачена в текстовом слое (номинальная цифра отсутствует во всём тексте чанка, probe8/probe9; Edge Lettering и таблицы MINT/PROOF SETS номиналов не содержат); внешние источники расходятся между собой по нумерации этой серии → сохранена исходная форма источника «EURO»/"euro" как документированная аномалия (BARE_EURO_KEEP override с assert d_disp=='EURO').

**Исправления данных (верифицированы по сырым строкам дампа):** KM#1266 номинал «65.5997 FRANCS» → «65.5957 FRANCS» (L73446; опечатка дампа, = 6,55957 × 10 — официальный курс конвертации; SCOWC сам печатает 6,55957 и 655,957 корректно в семействе весовых номиналов); KM#1347 металл «0.900 Bi-Metallic» (усечён экстрактором, терял precious-инфо) нормализован к строке-близнецу KM#1371 «Bi-Metallic .750 Gold 2.7 g insert on .900 Silver 22.2g planchet» — та же физическая монета (Сеятель 5 EURO: 24,90 г; вставка .750 золото 2,7 г; заготовка .900 серебро 22,2 г; сырые строки L74890–74891 vs L74897–74898, probe11) → precious → comm автоматически; KM#1691 металл «Nickel-Copper Aeronotical alloy» → «...Aeronautical alloy» (Марсель Дассо/Миранж III); лигатурные артефакты дампа (кодпоинты U+00C0/U+00BF = «fl»/«fi» с потерянным пробелом после артефакта) восстановлены в subjects — ровно 3 загрязнённых поля (probe10): KM#1434 (L74325) → «50th Anniversary of the Europe flag», KM#1440 (L74347, плюс опечатка «Bordeax»→«Bordeaux») → «150th Anniversary of Classification of Bordeaux Wines» (Бордо: классификация вин 1855 г., 150-летие = 2005), KM#2315 → «The Little Prince - Coming back from fishing»; KM#1514 «Stanislas Lesczynski» → «Leszczynski» (дворец Станислава, Нанси).

**Тиражи (уточнённое правило r98 vs r97):** note только при единственном годе + единственной date-line + числовом токене ≠ «—» и ≠ «0» — 723 записей (probe12: 724 кандидатов под базовым правилом; KM#1757 заблокирован). KM#1757 — слитная строка дампа «(a) 0 50,000————275» → токен '0' (литеральный нулевой тираж в источнике) заблокирован как недостоверный: notes=''. Блокировка нечисловых токенов подтверждена: «In sets only», «Est.», «Matte», «Bee», «(Ht)», «P», «Special Unc.» → dl=0; маркер «(a)» + числовой тираж матчится корректно (KM#1542: две «(a)»-строки → dl=2 → notes=''; KM#1851 → 10,000). Подлинные малые тиражи золотых монет верифицированы по сырым строкам (probe13): KM#1677/1682 — 39, KM#1641 — 361, KM#2071 — 200, KM#1396 (500 EURO 1 кг золото) — 20, KM#1269 — 105, KM#1696 (5000 EURO 1 кг золото) — 29.

**Реформенные выпуски датированы только 2001:** KM#925–964 и KM#1008.2 — финальные франковые монеты; таблицы SCOWC дают единственный год 2001 (примечания источника упоминают монеты 1991–1993 годов — описательный текст до региона «Date Mintage», не извлекается) → years='2001' достоверно. Фильтр годов 2001–2018 сохранён: probe6 обнаружил 0 пустых years-чанков и ровно 1 внедиапазонный токен региона (KM#2075 — ложное срабатывание от тиража «20000»; YEAR_RE заякорен по строке, безопасно).

**Высокономинальные коллекционные выпуски приняты:** золотые 1000/5000 EURO (KM#1595 Concorde / KM#1600 Berlin Wall, KM#1620 Kremlin-UNESCO, KM#1696 Taj Mahal) — внутренне согласованные записи Monnaie de Paris (вес/проба/тираж/цена полны) → включены по авторитету SCOWC; precious → comm.

**SCOWC делит обиходные номиналы евро на две записи:** KM#1282–1289 = таблицы 2001–2006 (существующие записи файла сохранены как есть — wikipedia-эпоха, годы 1999—2016), KM#1410–1414 = выпуски 2007–2014 добавлены; таблица PROOF SETS PS29 перечисляет «KM#1282-84, 1410-1414» — подтверждение разделения (центры 1/2/5 сохраняют старые номера; 10/20/50 центов, 1€/2€ получают новые с 2007).

**Металлы:** кастомные ru-переводы без прецедента корпуса: «Nickel Clad Copper-Nickel» → «никелированный мельхиор» (KM#926a.1/926a.2); три-металльная строка KM#1008.2 → «триметалл: медно-алюминиево-никелевый сплав в центре, никель во внутреннем кольце, медно-алюминиево-никелевый сплав во внешнем кольце» (прецедент costa_rica для Copper-Aluminum-Nickel); строка-близнец KM#1347/1371 → «биметалл: золотая вставка .750 (2,7 г) на серебряной заготовке .900 (22,2 г)»; «никель-медный авиационный сплав» (KM#1691 после починки). Все прочие металлы через r77 ru_metal/en_metal автоматически; проба сохраняется только в metal_en (прецедент r97 Finland/azerbaijan). 26 уникальных металлов (assert Counter). mints=[] у всех новых записей: все новые чанки — монетный двор Paris.

**Merge mechanics:** новые записи ДОБАВЛЕНЫ в конец списков (прецедент r93/r96/r97); новые записи получают современный key-order («nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, catalog_numbers, notes»); старые keysets не тронуты. Сохранение существующих: circulating[:8]/commemorative[:29] deep-equal до и после; issuer/sources/top-level key order не изменены; unstructured_notes — префикс сохранён (133 → 4091 символов, документация merge); дельта строк ровно +11348 (19 circ × 10 + 709 themed comm × 12 + 265 themeless comm × 10; unstructured_notes — одна строка). Формат после merge byte-verified заново (canonical indent=2/CRLF/no-tail).

**Предсуществующие аномалии сохранены и задокументированы (не тронуты):** 4 refs встречаются дважды в старых committed-записях (KM#1846/1894/2094/2102 — пары русско- и англоязычных описаний одних и тех же монет); 12 записей с пустыми catalog_numbers; записи старого формата не тронуты. Дедупликация не выполнялась (preservation of committed data). Новые 993 записей: без дублей внутри себя и с существующими (assert overlap=∅, независимый verify-скрипт).

**Гейты:** coverage числитель 15897→**16890** (+993 точно), знаменатель 22017→**23223** (+1206 = +993 france + 213 dilution краулера: england.json +212, eritrea.json +1 — атрибуция арифметически точна; east_timor/el_salvador уже входили в базу r97); без всех untracked краулер-файлов (83+2+212+1=298): 16890/22925 = 74% — знаменатель точно равен smoke entries. File-scan: артефакты U+00C0/U+00BF/U+FB01 = 0 в новых полях и notes, CJK/Bengali = 0, запрещённый токен = 0. Bin-копии: france.json in-place в обе refs dirs (15130→353660 bytes, hash-verified; счёт 123 не изменился; pre-state check: все три копии байтово идентичны до записи). **Smoke gate точен:** countries=123 (merge, не новый файл), entries 21932→**22925** (+993), errors=**0**; en nominal +993 (17204), series **+709** (9799 — только themed comm), metal +993 (16350).

**Краулер:** interference расширилась во время раунда: к east_timor/el_salvador добавились england.json (212 записей, Commons-схема nominal/obverse_url/reverse_url) и eritrea.json (1 запись) — новые untracked файлы; краулер инжектил obverse_url в KM# 64 estonia.json (изменённый tracked-файл НЕ входит в этот коммит); finland.json переформатирован извне в 11:35:35 (семантически идентичен HEAD, иная форматировка: WT CRLF 70079 bytes vs HEAD LF 73737; git diff 2028/2028) — исключён из r98-коммита (explicit paths only), доложено пользователю. Всё краулер-изменение — pending отдельной верификации при закрытии (PID 18956 ещё работает; single instance, gentle mode CRAWL_WORKERS=1/MIN_GAP=4.0).

**Отложено (без изменений):** решение по двойному файлу Боснии — за пользователем; армянский bullion-спилловер (p50 KM#196–291) и секция Belgium SCOWC (p196–203) — pending Commons-schema решения; дыры Latvia 4 / Armenia 3 / Ukraine 300 / USA 12 / Germany 15 / Poland 10 («ZàOTY» mojibake) — document-only.

**Следующая секция SCOWC:** FRENCH POLYNESIA (интро L80025; KM# 11 FRANC начинается на L80055).


## Completed This Round (round 97)

### ✅ Round 97: FINLAND (additive merge → существующий finland.json из SCOWC, +130 записей: circ=8→35 + comm=48→151) → числитель 15897 (+130), working-tree покрытие 15897/22017 (72%), integrity 0

**Ключевое открытие — план раунда подтверждён как merge:** finland.json УЖЕ существует (56 записей, 27 уникальных refs — euro-записи из ru.wikipedia, статья «Монеты евро Финляндии»: KM#98–105/114/119/125/130/138/139/143/144/149/154/163/178/182/190/193/194/212/230/233) → additive merge, не new-country build. Формат файла byte-verified до изменений: indent=2/ensure_ascii=False/CRLF/БЕЗ trailing newline/no BOM — повторная сериализация воспроизводит оригинал ТОЧНО (в отличие от fiji.json с trailing CRLF).

**Секция FINLAND SCOWC:** START = интро «The Republic of Finland...» (L71528); END = интро Франции «The French Republic...» (L73202). Срез lines[71527:73201] = 1674 строк; NOISE_RE удалил 35 строк (indd, PAGE, колонтитулы FINLAND в обоих порядках) → filtered=1639. Структура: интро + MONETARY SYSTEM + MINT MARKS + MINT OFFICIALS' INITIALS + REPUBLIC/REFORM COINAGE (марочная эпоха) + EURO COINAGE + инертные таблицы MINT SETS (L72963)/PROOF SETS (L73140).

**Отсечение inert-таблиц:** срез обрезан по маркеру MINT SETS (filtered-idx 1402, удалено 237 хвостовых строк) — assert: маркер ровно один, после отсечения ни одного KM#-чанка; это также убрало протёкший колонтитул «536 FRANCE» из хвоста среза. ND-токенов в секции: 0.

**Diff-анализ (ядро раунда):** 157 KM#-чанков дампа vs 27 refs файла → **ровно 130 отсутствующих** — все добавлены. Обратного diff нет: все 27 file-refs присутствуют в дампе. После merge все 157 refs секции представлены; записей файла 56→186 (circ 8→35, comm 48→151).

**Классификация (r80/r84 field-rule locked):** precious|Subject|Series → comm. В circulating ушли: марочная эпоха KM#65/66/73/76/77 (без Subject/Series), редизайн евро 2007+ KM#126–129 и группы 5 EURO 2013–2015 без Subject/Series (KM#195/197–200/205–211/213/224/239–242 — прецедент denmark/czech: юбилейные дизайны без поля Subject остаются circulating). В commemorative: 101 запись с темой (Subject/Series) + 2 precious без темы (KM#176 — 100 EURO bare «Gold»; KM#201 — 10 EURO 0.925 Silver). Итог новых: circ +27, comm +103.

**Конвенции номиналов (новые в этом раунде; tiebreakers — внешние не-каталожные источники):** N EURO → «N EUR»/"N euro" (правило r93; существующий файл уже имеет «2 EUR»); bare EURO (KM#129 — 1-euro редизайн) → «1 EUR»/"1 euro" (число восстановлено из системы номиналов); N EURO CENT → «€0,N»/"N euro cents" (стиль существующих KM#101–103 и всех файлов еврозоны; множественное число по корпусу, хотя дамп печатает единственное «EURO CENT»); MARKKA → «марка»/"markka", N MARKKAA → «N марок»/"N markkaa" (ru.wikipedia «Финляндская марка»: «одна марка делилась на 100 пенни», «10 марок»; russian-money.ru/ccoins.ru: «5 марок», «20 марок»); PENNI'A' с апострофом U+2019 → «N пенни»/"N penni'a'" («пенни» неизменяемое; U+2019 сохранён в en как в estonia series).

**DATE_LINE_RE (финский частный случай):** дефолтный r84 regex требует токен сразу после года и не ловит финские date-lines с голыми маркерами монетного двора («2001 M 25,000,000», «M P-M», «S-M», «FI»). Кастомный regex: год + необязательная группа маркеров (до 3 токенов A-Z с дефисами) + тираж/дефис. Проверено non-matching: строки «Est.» (KM#191 — обе не матчатся → dl=0 → notes=''), «Proof, numbered 100», строки «(5)» в MINT SETS. Аномалия KM#96: токен Proof-like с кодпоинтом U+00C0 между маркером и тиражом ломает regex → тираж 100 000 извлечён вручную с assert (прецедент r93 KM#41/45); вторая строка «2001 M Proof 15,000» (KM#98, уже в файле) отсеяна по наличию U+00C0.

**Тиражи (правило r93):** единственная date-line + числовой тираж → «Тираж N шт.» — 37 записей (KM#95: 55 000; KM#96: 100 000 — аномалия; KM#181: 100 000; KM#223: 5 900 и др.). fmt_mintage использует обычные пробелы (сверено с lib).

**Металлы:** Copper-Aluminum-Nickel (KM#73) → «медно-алюминиево-никелевый сплав» (прецедент costa_rica.json; generic r77-перевод даёт «алюминий» — некорректно для сплава); Bi-Metallic-паттерны через r84 METAL_ALT (включая починку переноса строки в KM#135 и хвостовой «ring.,» в KM#146); bare «Bi-Metallic» (KM#191) → «биметалл». Металлы извлечены через r84-regexes, не наивным diag-сканом (тот терял чистые золото-строки вида «0.917 Gold»).

**mints=[] у всех новых записей:** легенда MINT MARKS сопоставляет метки с диапазонами дат (M – 1987–2006, Fl – FINLAND – 2007–), а не названиями монетных дворов; извлечение чистых значений двора невозможно (как во всех предыдущих раундах SCOWC).

**Merge mechanics:** новые записи ДОБАВЛЕНЫ в конец списков (прецедент r93/r96). Сохранение существующих: circulating[:8]/commemorative[:48] deep-equal до и после; issuer/sources/top-level key order не изменены; дельта строк ровно +1502 (27 circ × 10 строк + 101 themed comm × 12 + 2 themeless comm × 10; unstructured_notes — одна строка). Формат после merge byte-verified заново (canonical indent=2/CRLF/no-tail).

**Предсуществующие дубли задокументированы (не тронуты):** в старых committed-записях 11 refs встречаются дважды (KM#138/139/144/149/178/182/190/193/230/233 — пары «русская серия» + «2 EUR»; KM#194 — три записи): русско- и англоязычные описания одних и тех же монет. Сохранены как есть (preservation of committed data), дедупликация не выполнялась; факт задокументирован в unstructured_notes файла. Новые 130 записей: без дублей внутри себя и с существующими.

**Гейты:** coverage числитель 15767→**15897** (+130 точно), знаменатель 21887→**22017** (+130), integrity 0; без краулер-файлов 15897/21932 = 72%. File-scan: артефакты U+00C0/U+00BF/U+FB01 = 0 в новых полях и notes, CJK/Bengali = 0, запрещённый токен = 0. Bin-копии: finland.json in-place в обе refs dirs (20189→75766 bytes, hash-verified; счёт 123 не изменился; pre-state check: все три копии байтово идентичны до записи). **Smoke gate точен:** countries=123 (merge, не новый файл), entries 21802→**21932** (+130), errors=**0**; en nominal +130 (16211), series **+101** (9090 — только themed comm), metal +130 (15357).

**Краулер:** interference расширилась во время раунда (mtime 11:30–11:31): к east_timor.json (+83) и el_salvador.json (+2, Commons-схема) добавились england.json (212 записей, Commons-схема nominal/obverse_url/reverse_url) и eritrea.json (1 запись) — новые untracked файлы; краулер также инжектил obverse_url в KM# 64 estonia.json (прецедент ночных bulgaria/canada) — изменённый tracked-файл НЕ входит в этот коммит. Coverage-замер (22017) сделан до появления england/eritrea. Всё краулер-изменение — pending отдельной верификации при закрытии (PID 18956 ещё работает; single instance, gentle mode).

**Отложено (без изменений):** решение по двойному файлу Боснии — за пользователем; армянский bullion-спилловер (p50 KM#196–291) и секция Belgium SCOWC (p196–203) — pending Commons-schema решения; дыры Latvia 4 / Armenia 3 / Ukraine 300 / USA 12 / Germany 15 / Poland 10 — document-only.

**Следующая секция SCOWC:** FRANCE (интро L73202).


## Completed This Round (round 96)

### ✅ Round 96: FIJI (additive merge → существующий fiji.json из SCOWC, +3 записи: circ=8→9 + comm=441→443) → числитель 15767 (+3), working-tree покрытие 15767/21887 (72%), integrity 0

**Ключевое открытие — план раунда уточнён (урок Эстонии r93 применён превентивно):** премиса «FIJI = секция для разбора» ПРОВЕРЕНА как merge, НЕ new-country build: fiji.json УЖЕ существует и отслеживается git (создан в **Round 20** `d276af5` — «add FIJI reference catalog (449 entries) from SCOWC 2001-Date text-layer», тот же дамп). Формат файла byte-verified до изменений: indent=2/ensure_ascii=False/CRLF/trailing CRLF/no BOM — повторная сериализация воспроизводит оригинал ТОЧНО.

**Секция FIJI SCOWC:** START = интро «The Republic of Fiji consists of about 320 islands...» (L68735); END = интро Финляндии «The Republic of Finland, the third most northerly state...» (L71528). Срез lines[68734:71527] = 2793 строк; NOISE_RE удалил 63 строки (indd ×21, PAGE ×21, колонтитулы FIJI ×21) → filtered=2730. Структура: интро + MINT MARK легенда («(o) - Royal Canadian Mint, Ottawa») + REPUBLIC + DECIMAL COINAGE («100 Cents = 1 Dollar») + памятные серии (Birds of Fiji, Pacific Explorers, Wildlife и др.) + GOLD BULLION COINAGE (конец секции).

**Diff-анализ (ядро раунда):** 452 KM#-чанков в дампе vs 449 refs в файле → **ровно 3 отсутствующих**: KM#95 (20 CENTS — чанк пересекает границу страниц 504/505: заголовок до indd/PAGE/колонтитула, date-lines после) + KM#136/KM#215 (PACIFIC SOVEREIGN 0.999 Gold — подраздел GOLD BULLION COINAGE в самом конце секции). Обратного diff нет: все 449 file-refs присутствуют в дампе, дублей нет.

**Классификация (r80 rule locked):** KM#95 — базовый металл Copper-Nickel без Subject/Series → circulating (дизайн «South Pacific Games Flame logo» памятный, но правило чисто полевое); KM#136/215 — precious (0.999 Gold) → commemorative. Итог: circ 8→9, comm 441→443; всего 452 refs = все чанки секции представлены.

**Номинал PACIFIC SOVEREIGN:** «тихоокеанский соверен»/«pacific sovereign» — корпусный прецедент «соверен»/«sovereign» (greatbritain.json, 6 записей) + web tiebreaker rarecoin.store «Тихоокеанский Соверен» (внешний не-каталожный источник); en дословно lowercase по конвенции файла.

**Конвенции файла сохранены (сверены с существующими 449 записями):** mints=[] у всех (маркеры (o)/(l) в date-lines с легендой MINT MARK не извлекались — Round 20 так же, как во всех существующих записях); notes по правилу «единственная date-line + числовой тираж → Тираж N шт.» (KM#95: две date-lines обе 2003 → years='2003', notes='' — прецедент KM#49a в этом файле; KM#136/215: дефис+цены Proof-grade → notes=''); тиражи через артефакт-токен «Proof-like» с кодпоинтом U+00C0 не захватываются (прецедент KM#114–118: notes='' при наличии числового тиража в такой строке). Металлы: Copper-Nickel → «медно-никелевый сплав (мельхиор)» (16 существующих), 0.999 Gold → «золото» (34 существующих) — совпадают с r77 lib.

**Merge mechanics:** новые записи ДОБАВЛЕНЫ в конец списков (прецедент r93 Estonia: circ tail KM#22/23a/24/35/44 после существующей KM#68). Сохранение существующих: circulating[:8]/commemorative[:441] deep-equal до и после; issuer/sources/catalog_number_structure не изменены; дельта строк ровно +30 (3 × 10-строчных записей; unstructured_notes — одна строка). unstructured_notes (был пуст) заполнен документацией merge.

**Гейты:** coverage числитель 15764→**15767** (+3 точно), знаменатель 21884→**21887** (+3), integrity 0. File-scan: артефакты U+00C0/U+00BF/U+FB01 = 0 во всём файле, CJK/Bengali = 0, запрещённый токен = 0. Bin-копии: fiji.json in-place в обе refs dirs (143590→146283 bytes, hash-verified; счёт 123 не изменился). **Smoke gate точен:** countries=123 (merge, не новый файл), entries 21799→**21802** (+3), errors=**0**; en nominal +3 (16081), series **+0** (8989 — нет новых theme-полей), metal +3 (15227).

**Краулер:** east_timor.json (+83) и el_salvador.json (+2, создан во время раунда 95) остаются untracked — верификация отдельным коммитом при закрытии краулера (PID 18956 ещё работает).

**Следующая секция SCOWC:** FINLAND (интро L71528; KM#65 10 PENNI'A' начинается на L71563).


## Completed This Round (round 95)

### ✅ Round 95: FALKLAND ISLANDS (new-country build falkland_islands.json из SCOWC, +209 записей: circ=31 + comm=178) → числитель 15764 (+209), working-tree покрытие 15764/21884 (72%), integrity 0

**Проверка до билда (урок Эстонии r93):** премиса «FALKLAND ISLANDS = new-country build» ПРОВЕРЕНА — glob по references/*falkland*.json не нашёл файла → falkland_islands.json действительно НОВЫЙ. Чистый билд как r90–r92/r94.

**Секция FALKLAND ISLANDS SCOWC:** START = интро «The Colony of the Falkland Islands and Dependencies,...» (L67196); END = интро Фиджи «The Republic of Fiji consists of about 320 islands located...» (L68735). Срез lines[67195:68734] = 1539 строк — крупнейшая секция из обработанных; NOISE_RE удалил 29 строк (indd ×10, PAGE ×10, колонтитулы FALKLAND ISLANDS ×9) → filtered=1510. Граница END разрешена расширенным окном (1700 строк): «The »-интро не нашлось в первых 800 строках. Структура: интро + RULER (Elizabeth II) + MONETARY SYSTEM («100 Pence = 1 Pound») + BRITISH COLONY + DECIMAL COINAGE (KM#130–137) + памятные 50 PENCE (KM#70/71, KM#86–89, серия Golden Jubilee KM#73.x–84.x с реверс-вариантами .1/.2 и метал-вариантами a/b, тематическая серия KM#90–102) + CROWN COINAGE (KM#129–177) + инертная таблица PIEDFORT (строки P4–P26, не KM# → не извлекаются).

**Инвентарь чанков:** 209 KM#-чанков (деномы: 50 PENCE ×148, CROWN ×49, 2 POUNDS ×2, PENNY/2/5/10/20 PENCE/POUND/5 POUNDS/25 POUNDS/1-25 CROWN/1-5 CROWN ×1). Классификация (r80 rule locked): precious|Subject|Series → comm. Результат circ=31 / comm=178. Circ: decimal KM#130–134 (Copper Plated Steel ×2, Copper-Nickel ×3) + KM#135/136/137 + KM#86–89 (CuNi исторические дизайны без Subject) + базовые CuNi-варианты KM#90–101 (×12) + KM#102 + кроны KM#129/138/139/140/162/170 (CuNi, без Subject). 119 записей с Subject → series/series_en (U+2019 дословно — прецедент alderney.json).

**Датирование (кастомный парсер):** double-date «2002(2001)» ×5 (KM#73.1/74.1/75.1/76.1/77.1 — Golden Jubilee .1 CuNi): взят основной год 2002, скобочный 2001 не вводился. ND(2002) ×3 (KM#102/102a/103): год из скобок (прецедент r94 Ethiopia EE). Ведущий год в скобках «(2014) 2,014» ×2 (KM#177/177a — WWI кроны): год из скобок + тираж 2 014 → «Тираж 2 014 шт.». Маркер «PM» ×28 в date-lines CROWN COINAGE между годом и тиражом: легенда MINT MARKS в секции отсутствует → не извлечён в mints (прецедент r85 Denmark: коды без локальной легенды пропускаются); общекаталожная легенда определяет «PM - Pobjoy Mint» (7 вхождений в других секциях) — задокументировано, но не применено. Маркер «Proof» ×2 (KM#82.1/83.1) пропущен аналогично. Est. ×2 (KM#71b — 100; KM#169a — 10 000): notes='' по конвенции (прецедент r94), значения в unstructured_notes; число Est. в отдельном токене после «Est.» — парсер берёт следующий токен. Числовой тираж → «Тираж N шт.» при единственной date-line и числе (прецедент alderney — 62 таких заметок в том же источнике SCOWC).

**Конвенции номиналов (все с прецедентами корпуса):** PENNY→«пенни»/penny (guernsey «1 пенни»), 2 PENCE→«2 пенса» (guernsey), N PENCE→«N пенсов» (alderney «50 пенсов»), POUND→«фунт», 2 POUNDS→«2 фунта» (british_indian_ocean_territory), 5/25 POUNDS→«N фунтов» (cyprus «20 фунтов» — согласование), CROWN→«крона»/crown (корпус denmark/czech + внешние tiebreakers monetnik.ru/gcoins.net), 1/25 и 1/5 CROWN→«1/25 кроны»/«1/5 кроны». **Металлы (r77 lib):** Copper-Nickel→«медно-никелевый сплав (мельхиор)» (alderney — НЕ голое «мельхиор»), Nickel-Brass→«никелевая латунь», Copper Plated Steel→«сталь, плакированная медью»; проба снижена в ru, сохранена дословно в metal_en (ethiopia/alderney). Bi-Metallic KM#137 → «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце».

**Лигатурные артефакты дампа:** кодпоинт U+00BF в Subject KM#153 разрывал слово (Spit + артефакт + re) — восстановлено до «Spitfire» (валидация: тот же кодпоинт в других местах даёт fireworks/shortfin/sacrifice; правило «артефакт + следующий пробел → слитно»). U+00C0 ×13 и U+FB01 ×2 — только в не-извлекаемых описаниях Obv/Rev и заголовке таблицы PIEDFORT, в поля не попали. Guard-scan всего файла: артефакты 0, CJK/Bengali 0, запрещённый токен 0; U+2019 встречается ТОЛЬКО в series/series_en (проверено независимым скриптом).

**Формат и гейты:** new-country формат byte-verified — indent=2, ensure_ascii=False, CRLF, trailing CRLF, без BOM (шаблон ethiopia.json r94). Key-order: 10-key (с theme) = 119 записей, 8-key = 90. Независимая проверка temp-файла: bare-LF=0, round-trip OK, mints=[] у всех 209. Apply: hash-verified копирование в references + обе bin-директории (122→123 в каждой). **Smoke gate точен:** countries 122→**123**, entries 21590→**21799** (+209 точно), errors=**0**; en nominal +209, series **+119** (ровно 10-key записи), metal +209.

**Coverage:** числитель 15555→**15764** (+209 — все Falkland), знаменатель 21673→**21884** (+211 = +209 Falkland +2 el_salvador от краулера), integrity 0. **Краулер-интерференция:** во время apply краулер создал новый файл el_salvador.json (Commons-schema, wikidata Q792, минимальные записи с reverse_url/obverse_url) — НЕ коммитится в этом раунде; верификация отдельным коммитом вместе с east_timor.json при закрытии краулера (паттерн f668db2/27a5cac).

**Не применено (задокументировано):** мints=[] у всех записей (нет локальной легенды MINT MARKS); Est. значения 100/10 000 только в unstructured_notes; скобочный год double-dates не вводился.


## Completed This Round (round 94)

### ✅ Round 94: ETHIOPIA (new-country build ethiopia.json из SCOWC, +7 записей: circ=5 + comm=2) → числитель 15555 (+7), working-tree покрытие 15555/21673 (71%), integrity 0

**Проверка до билда (урок Эстонии r93):** премиса «ETHIOPIA = new-country build» ПРОВЕРЕНА — glob по references/*ethiopia*.json не нашёл файла → ethiopia.json действительно НОВЫЙ (в отличие от Эстонии, где файл уже существовал). Чистый билд как r90–r92 (без merge-сложности).

**Секция ETHIOPIA SCOWC:** START = интро «The People’s Federal Republic of Ethiopia (formerly the Peoples Democratic Republic and the Empire of Ethiopia)...» (L67115, апостроф U+2019 в «People’s»); END = интро Фолклендских островов «The Colony of the Falkland Islands and Dependencies,...» (L67196). Срез lines[67114:67195] = 81 строк; NOISE_RE-фильтр не удалил НИ ОДНОЙ строки (filtered=81 — секция чистая, нет indd/PAGE/колонтитулов ETHIOPIA/FALKLAND). Структура: интро + DATING/EXAMPLE (эфиопская Era-календарь, L67125–67134) + «PEOPLES DEMOCRATIC REPUBLIC» (L67135–67136) + DECIMAL COINAGE («100 Santeems (Cents) = 1 Birr (Dollar)», L67137–67139) + STANDARD-монеты CENTS (KM#44.3/45.3/46.3/47.2) + «FEDERAL DEMOCRATIC REPUBLIC» (L67178–67179) + BIRR/памятные (KM#78/76/77). Легенды MINT MARKS нет, маркеров дворов нет → mints=[] у всех записей.

**КЛЮЧЕВАЯ ОСОБЕННОСТЬ — датирование Ethiopian Era (E.E.):** все 21 date-line имеют формат «EE<год> (<AD-год>)» (напр. «EE1996 (2004)»; эфиопский календарь commenced на 7 лет 8 месяцев позже AD, см. DATING/EXAMPLE L67125–67134). Дефолтный YEAR_RE НЕ работает (строка начинается с «EE», не с цифр — ^[ \t]* затем требует (19|20)\d{2}, встречает «E») → кастомный EE_LINE_RE `^\s*EE(\d{4})\s+\((\d{4})\)\s+(.*)$` захватывает AD-год из скобок (эфиопский год отброшен как не-AD). DATE_LINE_RE частично работает для числовых тиражей (AD-год preceded by «(», lookbehind OK), но ломается на «Est.»-строках KM#76/77 («Est.» между годом и тиражом → dl==0). Единый кастомный парсер EE_LINE_RE извлёк годы И тиражи для всех 7 чанков.

**Инвентарь чанков:** 7 KM#-чанков (немонотонный порядок: KM#44.3/45.3/46.3/47.2 → KM#78 → KM#76 → KM#77 — сохранён verbatim). Классификация (r80 rule locked): precious|Subject|Series → comm. Результат circ=5 / comm=2. Circ: KM#44.3/45.3 (Brass Plated Steel), KM#46.3/47.2 (Copper-Nickel Plated Steel), KM#78 (Bi-Metallic Brass Plated Steel center in Nickel Plated Steel ring — базовые металлы, не precious). Comm: KM#76 (0.900 Silver), KM#77 (Gold) — драгметаллы. Полей Subject/Series в секции НОЛЬ → все 7 записей без series (8-ключевой порядок nominal/nominal_en/years/mints/metal/metal_en/catalog_numbers/notes).

**Деном-конвенции (новые, этот раунд — задокументированы в unstructured_notes):** N CENTS → «N центов»/«N cents» (род. мн.; faithful к source-word CENTS — НЕ «сантимов»: ru.wikipedia «Эфиопский быр» использует «сантимов», но SCOWC source = CENTS; выбор «центов» подтверждён русскими нумизматическими источниками calc.ru/gcoins.net/lubercoin/monetnik.ru для этих же монет — разрешённый tiebreaker, websearch). Bare BIRR → «быр»/«birr» (r77 bare-FRANC прецедент). N BIRR → «N быров»/«N birr» (род. мн.; «20 быров» подтверждено ru.wikipedia «банкноты... 10, 50, 100 и 200 быров» + gcoins.net). En faithful lowercase (написание источника SCOWC).

**Металлы (r77 ru_metal/en_metal):** Brass Plated Steel → «латунированная сталь» (r75/r77 прецедент); Copper-Nickel Plated Steel → «сталь, плакированная мельхиором» (НОВАЯ конвенция — прецедента в корпусе НЕТ, grep=0; паттерн «сталь, плакированная X-ом» по аналогии с «сталь, плакированная медью/бронзой»; мельхиор = house-term для copper-nickel); Bi-Metallic Brass Plated Steel center in Nickel Plated Steel ring → «биметалл: латунированная сталь в центре, никелированная сталь в кольце» (ТОЧНЫЙ прецедент egypt.json KM#940a/1001 — кастомный comp_ru сохраняет qualifiers «plated», naive part_ru теряет их); 0.900 Silver → «серебро», Gold → «золото» (чистота удаляется в ru, сохраняется в metal_en; oz ASW отброшен).

**Оценочные тиражи «Est.»:** KM#76 «Est. 50000» (2007), KM#77 «Est. 1000» (2007) — каталог помечает как оценочные; по устоявшейся конвенции (прецеденты congo_republic KM#67, colombia KM#301, east_caribbean_states A88/B88/KM#88-90: «новая конвенция оценка не вводилась») → notes='' у обеих, значения задокументированы в unstructured_notes, но НЕ фиксируются как Тираж-notes. Единственный числовой тираж: KM#78 «416,000,000» (2010) → «Тираж 416 000 000 шт.» (circulating-монета с числовым тиражом — прецедент r93 estonia KM#44).

**Годы:** min=2004 max=2012. У CENTS-монет неполные наборы годов с разрывами (напр. KM#44.3: 2004/2006/2007/2008/2012) → format_years перечисляет все годы через запятую (без range-compression для частичных разрывов). KM#78/76/77 — одиночные годы (2010/2007/2007).

**Артефакты/апострофы:** в секции U+00BF ×1 (ломаная лигатура «fi» — слово figure искажено в Rev-описании KM#44.3, НЕ извлекается в поле), U+2019 ×2 (интро People’s / Africa’s — НЕ извлекаются в поля). File-скан записанного ethiopia.json: U+00C0/U+00BF/U+FB01 = 0 во всём файле; numista=0; CJK/Bengali=0; U+2019 ×5 только в unstructured_notes (цитаты), 0 в полях записей.

**Формат файла (new-country convention):** ethiopia.json = indent=2, ensure_ascii=False, CRLF, trailing CRLF, no BOM — ТОЧНО воспроизводит формат egypt.json (r91) / equatorial_guinea.json (r92) (byte-verified реконструкция). НЕ формат estonia.json (indent=1, merge-исключение). On-disk verify: bytes match, round-trip entries+notes equal.

**Issuer:** SCOWC интро «The People’s Federal Republic of Ethiopia» — вариантная формулировка; официальное название (конституция 1995, секция-заголовок «FEDERAL DEMOCRATIC REPUBLIC») → issuer_ru = «Федеративная Демократическая Республика Эфиопия», issuer_en = «Ethiopia» (r91 convention: official full name / common short form). issuer = slug «ethiopia».

**Краулер-интерференция:** фоновый Commons-краулер (PID 18956, активен) ранее создал untracked east_timor.json (Commons-schema, ~83 записей, dual-file с timor_leste.json); mtime стабилен (не перезаписывается). НЕ коммитится в этом раунде (pending verification при закрытии краулера). Влияет на знаменатель покрытия (+83 denom-only).

**Гейты:**
- Coverage recount: числитель **15548→15555 (+7, ровно catalog_numbers Эфиопии)**; знаменатель working-tree 21666→21673 (+7 = записи Эфиопии). Ratio 71% (разбавление east_timor +83 denom-only); без east_timor → 15555/21590 = 72% (Эфиопия не регресс). integrity 0.
- File-scan ethiopia.json (re-read с диска): U+00C0/U+00BF/U+FB01=0 везде, numista=0, CJK/Bengali=0, U+2019 ×5 только в unstructured_notes (0 в полях), refs=7 unique=7, key-order violations=0 (все 8-ключевые), sources=1 (SCOWC), формат CRLF/trailing/no-BOM.
- Bin-копии: ethiopia.json скопирован в обе refs dirs → счёт **121→122** (файл НОВЫЙ; east_timor НЕ копировался — pending).
- xaml-smoke: `ReferenceWindow OK countries=122 entries=21590 errors=0 en: nominal=15869 series=8870 metal=15015`, exit=0. Дельты ТОЧНЫ по расчёту: countries +1 (новый файл), entries +7, nominal_en +7 (все 7), series_en +0 (нет series в Эфиопии), metal_en +7 (все 7). Stack-traces «CARD CLOSED at:» — benign headless-WPF shutdown.

**Результат:** `_r94_build.py` (извлечение 7 записей + asserts) + `_r94_apply.py` (unstructured_notes + guard-scan + запись). ethiopia.json: issuer «Федеративная Демократическая Республика Эфиопия»/«Ethiopia», circulating=5, commemorative=2. Re-parse OK.

**Следующие раунды:** FALKLAND ISLANDS (интро L67196). Проверить до билда, существует ли falkland_islands.json (урок Эстонии).


## Completed This Round (round 93)

### ✅ Round 93: ESTONIA (additive merge SCOWC → существующий estonia.json, +29 записей) → числитель 15548 (+29), working-tree покрытие 15548/21666 (71%), integrity 0

**Ключевое открытие — план раунда уточнён:** премиса «Round 93 = ESTONIA new-country build, estonia.json создать» оказалась ЛОЖНОЙ. Проверка до билда выявила: **estonia.json УЖЕ существует** и отслеживается git (создан в раннем раунде a987bf4 «Add 24 eurozone reference JSONs from ru.wikipedia crawl», затем обогащён OpenNumismat в c3ff052 и Round 6 b6bc21f/c1140d6). Текущее состояние: circulating=8 (KM#61–68, евро), commemorative=13 (все «2 EUR», только KM#70 с catalog_numbers, 12 пустых) → всего 9 catalog_numbers. Файл euro-фокусный (источник — ru.wikipedia «Монеты евро Эстонии» + OpenNumismat БД), НЕ из SCOWC.

**Решение пользователя (question-tool):** additive merge — добавить 29 НОВЫХ записей из SCOWC, НЕ трогая существующие. Альтернативы (skip → Ethiopia; rebuild из SCOWC) отклонены. Конфликт источников зафиксирован: KM#61–68 есть в обоих источниках но с разными годами/металлами (Wikipedia «скандинавское золото» vs SCOWC «Brass») — эти ref НЕ дублируются (пропущены при merge, collision=∅).

**Секция ESTONIA SCOWC:** START = интро «The Republic of Estonia (formerly the Estonian Soviet...» (L66818); END = интро Эфиопии «The People’s Federal Republic of Ethiopia...» (L67115, U+2019 в «People’s»). Срез lines[66817:67114] = 297 строк; NOISE_RE-фильтр удалил 9 строк (indd/PAGE/колонтитулы ESTONIA + bleed «FALKLAND ISLANDS 493») → filtered=288. Структура: интро + MODERN REPUBLIC («1991 - present») + STANDARD COINAGE (крон-эра) + EURO COINAGE + MINT SETS (MS2) + PROOF SETS (PS1, инертные таблицы).

**Инвентарь чанков:** 38 KM#-чанков (KM#22…KM#69). Классификация (r80 rule): circ=13 / comm=25. circ refs: KM#22/23a/24/35/44 (крон-эра: 10/20/50 SENTI + 2×KROON, базовые металлы) + KM#61–68 (евро-circulating). comm: крон-эра памятные KM#38–56 (серебро/золото/платина) + евро-памятные KM#69/70/71–75.

**Merge — что добавлено (29 записей):** circulating +5: KM#22 (10 SENTI), KM#23a (20 SENTI), KM#24 (50 SENTI), KM#35 (KROON), KM#44 (KROON) — крон-эра, базовые металлы. commemorative +24: KM#38/40/42/46/48/49/51/53/55/50/54/39/41/43/45/47/52/56 (крон, 18) + KM#69/71/72/73/74/75 (евро, 6). Пропущены (уже присутствуют): KM#61–68 (circulating) + KM#70 (commemorative «Ten years of the Euro») → дублей catalog_numbers НЕТ. Итог файла: circulating 8→13, commemorative 13→37; catalog_numbers 9→38 (все 38 чанков SCOWC представлены).

**Конвенции деномов (новые, этот раунд — задокументированы в unstructured_notes):** KROON (bare) → «крон»/«kroon» (r77 bare-FRANC прецедент). N KROONI → «N крон»/«N krooni» (род. мн.; «10 крон» подтверждено русскими нумизматическими источниками russian-money.ru/monetnik.ru через websearch — разрешённый tiebreaker). N SENTI → «N сентов»/«N senti» (род. мн., паттерн r77 «сантимов»; monetnik.ru «5, 10, 20, 50 сентов»). N EURO (памятные) → «N EUR»/«N euro» (прецедент austria.json + existing comm estonia «2 EUR»/«2 euro»). En — faithful lowercase (написание источника SCOWC, r92 прецедент).

**Металлы (r77 ru_metal/en_metal):** Aluminum-Bronze → «алюминиевая бронза»; Nickel Plated Steel → «никелированная сталь»; 0.9xx Silver/Gold/Platinum → «серебро»/«золото»/«платина»; Bi-Metallic .9999 Gold center in .9999 Silver ring → «биметалл: золото в центре, серебро в кольце»; Bi-Metallic Copper-Nickel/Nickel-Brass → соответствующие комбо. KM#54 «Estonian Nature»: металл захвачен как «0.999 Silver» (Wood insert не входит в поле metal — зафиксировано в notes).

**Аномалия «Proof-like» (KM#41/KM#45):** date-lines «2004  Proo<U+00C0> ike 5,000————550» и «2007  Proo<U+00C0> ike 6,000    PF63 600» содержат текстовый токен «Proof-like» с артефактом U+00C0 (ломаная лигатура) между годом и тиражом → стандартный DATE_LINE_RE не матчит (dl==0). Тиражи захвачены КАСТОМНО (regex по date-line, артефакт-токен отброшен как не-данные каталога): KM#41 «Тираж 5 000 шт.» (5 000), KM#45 «Тираж 6 000 шт.» (6 000). Asserts верифицировали точные значения + уникальность date-line.

**Артефакты/апострофы:** артефакты секции (U+00C0 ×7, U+00BF ×1, U+FB01 ×2) — ВСЕ в Rev/date-line/инертных таблицах MINT SETS/PROOF SETS, НЕ в извлекаемых полях. File-скан записанного estonia.json: U+00C0/U+00BF/U+FB01 = 0 во всех полях. U+2019 (апострофы) легитимны в Subject KM#71 «Estonia’s Future» и KM#69 «Estonia’s entry into Eurozone» — сохранены verbatim в series+series_en (прецедент egypt.json «National Women’s Council»). U+2019 ×8 в файле = 5 в полях записей (KM#71/69 series+series_en + 1 существующая comm-запись) + 3 в unstructured_notes (цитаты).

**Формат слияния (byte-identical preservation):** формат estonia.json верифицирован: indent=1, ensure_ascii=False, CRLF, без trailing newline — json.dumps(...).replace(LF, CRLF) воспроизводит оригинал ТОЧНО. Существующие записи сохранены байт-идентично (assert: circulating[:8] и commemorative[:13] deep-equal до merge). Git diff: 335 insertions / 2 deletions — удаления ТОЛЬКО metadata-строки (запятая в sources + unstructured_notes), НИ ОДНА существующая запись не модифицирована. Новые записи — по текущему стандарту дома (key order egypt.json/r91: nominal, nominal_en, [series, series_en], years, mints, metal, metal_en, catalog_numbers, notes); существующие old-format записи не тронуты.

**Тиражи:** 15 числовых notes среди новых записей — KM#44 (circ, «Тираж 20 000 000 шт.»; корпусный прецедент bulgaria.json KM#22.1 подтверждает, что circulating-монеты ДОПУскают Тираж-notes) + 12 comm numeric (KM#38/40/42/46/43 «10 000», KM#39 «2 000», KM#47 «3 000», KM#69 «10 000», KM#71 «30 000», KM#72/73/74 «7 500») + KM#41/45 anomaly (5 000/6 000). Dash-token dl==1 → notes пустые (KM#48/49/51/53/55/50/54/52/56/75).

**Краулер-интерференция:** во время раунда фоновый Commons-краулер (PID 18956, активен) создал untracked east_timor.json (Commons-schema: issuer «Timor-Leste»/«Восточный Тимор», nominal/years/obverse_url/reverse_url, БЕЗ catalog_numbers/metal; ~83 записей; dual-file с существующим timor_leste.json reference-схемой — аналогично боснийскому флагу). Файл написан ~8.7 мин назад, краулер ещё работает → НЕ коммитится в этом раунде (pending verification при закрытии краулера). Влияет на знаменатель покрытия (+83 denom-only).

**Гейты:**
- Coverage recount: числитель **15519→15548 (+29, ровно catalog_numbers Эстонии)**; знаменатель working-tree 21554→21666 (+112 = Эстония +29 + east_timor +83 denom-only). Ratio 72%→71% ИСКЛЮЧИТЕЛЬНО из-за разбавления east_timor (denom-only без числителя); без east_timor → 15548/21583 = 72% (Эстония не регресс). integrity 0.
- File-scan estonia.json (re-read с диска): numista=0, CJK/Bengali=0, U+00C0/U+00BF/U+FB01 в полях=0, U+2019 только в series/series_en, dupes=0, key-order violations (новые записи)=0, sources=4 (3 существующих + SCOWC), unstructured_notes начинается с оригинала + содержит merge-doc.
- Bin-копии: estonia.json обновлён в обеих refs dirs (счёт 121→121 — файл не новый, in-place update; east_timor НЕ копировался — pending).
- xaml-smoke: `ReferenceWindow OK countries=121 entries=21583 errors=0 en: nominal=15862 series=8870 metal=15008`, exit=0. Дельты ТОЧНЫ по расчёту: entries +29, nominal_en +29, series_en +21 (21 comm с Subject; KM#50/55/56 без), metal_en +29. Stack-traces «CARD CLOSED at:» — benign headless-WPF shutdown.

**Результат:** `_r93_extract.py` (зонд) + `_r93_merge.py` (построение 29 записей → temp) + `_r93_apply.py` (слияние + guards + запись). estonia.json: issuer «Эстония»/«Estonia» (без изменений), circulating=13, commemorative=37. Re-parse OK.

**Следующие раунды:** ETHIOPIA (интро L67115), FALKLAND ISLANDS (L67196).


## Completed This Round (round 92)

### ✅ Round 92: EQUATORIAL GUINEA (new-country build equatorial_guinea.json, +5 записей) → **15519/21554 (72%)**, 121 файлов references, integrity 0

**Открытие:** после Египта по обходу — **EQUATORIAL GUINEA**. equatorial_guinea.json НЕ существовал (проверено до билда) → new-country build по шаблону _r91_build.py. Секция маленькая (48 строк, 5 монет).

**Секция EQUATORIAL GUINEA:** START = интро «The Republic of Equatorial Guinea (formerly Spanish...» (L66770); END = интро Эстонии «The Republic of Estonia (formerly the Estonian Soviet...» (L66818). Срез lines[66769:66817] = 48 строк; NOISE_RE-фильтр не удалил НИ одной строки (filtered=48 — секция чистая, нет indd/PAGE/колонтитулов). Структура: интро + легенда MINT MARK («(a) - Paris, privy marks only», L66778–66779) + REPUBLIC (L66780) + REFORM COINAGE (L66781) + «1985» (L66782). Легенда MINT MARK есть, но ни один date-line НЕ использует маркер → mints=[] у всех записей.

**Инвентарь чанков:** 5 монет KM#155–KM#159, все деном «1000 FRANCOS». Металлы: Copper-Nickel ×1 (KM#155), 0.925 Silver ×1 (KM#156), 0.999 Gold ×1 (KM#157), 0.999 Silver ×2 (KM#158/159). Годы: 2001/2014/2014/2015/2016 (min=2001 max=2016), пустых нет. Датирование — обычные AD-годы (без AH-префикса) → дефолтный YEAR_RE Suffice. Date-lines в proof-стиле («2014  1,500    PF65 55.00»): год + тираж/дроч + PF65 + цена; DATE_LINE_RE берёт первый токен после года (mintage) корректно.

**Решение по классификации (правило r80, locked в r84–r91):** precious | Subject | Series → comm. Результат — **circ=0 / comm=5** (ПУСТОЙ circulating-список schema-valid, прецедент poarch). KM#155 Copper-Nickel (базовый металл) но с Subject → comm по Subject-правилу; KM#156–159 драгметаллы → comm. Полей Series в секции нет.

**Деном-конвенция:** N FRANCOS → «N франков» (род. мн.; прецедент cameroon/chad/burkina/central_african_states «1000 франков»). En faithful lowercase «1000 francos» — написание источника FRANCOS (испанская колония), НЕ «francs» (как у французских FRANCS в cameroon). Примечание: Экваториальная Гвинея входит в ЦАФ-денежный союз (см. central_african_states.json), но её собственная секция SCOWC использует «FRANCOS» без суффикса CFA → verbatim.

**КЛЮЧЕВАЯ ОСОБЕННОСТЬ — артефакт U+00C0 ВНУТРИ извлекаемого поля Subject:** KM#158 «Butter<U+00C0> ies of the World» (ломаная лигатура «fl» → кодтовая точка U+00C0 + ЛИШНИЙ пробел перед «ies»; всего 24 символов). Сохранён VERBATIM по прецеденту sierraleone.json KM#363 («skater<U+00C0> anking» в series+series_en) — первый случай U+00C0 в извлечённом поле. Второй U+00C0 в секции (L66807, Rev «3D color butter<U+00C0> y») НЕ извлекается (Rev не входит в поля записи). File-скан entry-полей: U+00C0 ровно ×2 = series + series_en KM#158 только; U+00BF/U+FB01=0. Артефакты описаны через имя кодовой точки (house rule), без литеральных глифов.

**Дефект билдера пойман asserts-ом:** первый прогон упал на subject-assert — я захватил «Butter<U+00C0>ies» БЕЗ пробела, а источник даёт «Butter<U+00C0> ies» (пробел после артефакта). Codepoint-диагностика выявила расхождение (idx 7: U+0020 vs U+0069; len 24 vs 23), исправлено в EXP_SUBJECT + спот-чеках + notes — вербатим требует точного совпадения. Второй прогон прошёл все asserts зелёными.

**Тиражи:** 3 числовых notes (KM#156 «1 500», KM#158 «2 500», KM#159 «999»; dl==1 + numeric token). Dash-token dl==1 ×2 (KM#155, KM#157 — тираж «—» U+2014) → notes пустые по конвенции r80. Subject verbatim: «Fernao do Po» ×2 (KM#156/157), «Codex Gigas - Devils Bible» (в источнике «Devils» без апострофа — verbatim), «100th Anniversary - Chocolate Association» (multi-line join через пробел).

**Краулер-интерференция (важно):** во время раунда фоновый Commons-краулер изменил cyprus.json (formatting-only — semantically identical к HEAD, parsed-object comparison; 398+/398−) и добавил новый czechoslovakia.json (Commons-schema: issuer «Czechoslovakia»/«Чехословакия», sources=Commons category, 16 записей nominal/years/obverse_url/reverse_url, БЕЗ catalog_numbers/metal, есть wikidata). Действия по прецеденту r90 f668db2: cyprus.json REVERT'нут через git checkout (noise не коммитится); czechoslovakia.json верифицирован (скан чист: numista=0, CJK/Bengali/лигатуры=0, все URL Commons, нет дублей, нет пустых nominal) и коммитится ОТДЕЛЬНЫМ verification-коммитом apart от раунда.

**Результат билда:** `_r92_extract.py` + `_r92_build.py`. Файл `equatorial_guinea.json`: issuer equatorial_guinea / Республика Экваториальная Гвинея / Equatorial Guinea (r89 naming rule: official full name ru + common short form en); **circulating=0, commemorative=5**. Slug underscore-конвенция многословных имён (central_african_republic/costa_rica/timor_leste). Re-parse OK.

**Гейты:**
- Coverage recount: **15519/21554 = 72%**, integrity 0, **121 файлов references**. Дельта точна: EG +5 numerator/denominator; czechoslovakia (краулер) +16 denominator only (Commons-schema без catalog_numbers). Покрытие осталось на 72%.
- Валидация файла equatorial_guinea.json: numista=0, CJK=0, Bengali=0, U+00BF/FB01=0, empty required fields=0, dupes=0, key-order drift=0; U+00C0 ×2 (легитимно, KM#158 series+series_en), U+201C/D=0 в полях; unstructured_notes без литеральных глифов.
- Bin-копии: оба refs dirs обновлены 119→121 файлов — скопированы equatorial_guinea.json + czechoslovakia.json (оба новых файла раунда/краулера).
- xaml-smoke: `ReferenceWindow OK countries=121 entries=21554 errors=0 en: nominal=15833 (+5) series=8849 (+5) metal=14979 (+5)`, exit=0. Дельты точны по расчёту (czechoslovakia без en-полей → +0 к en). Stack-traces «CARD CLOSED at:» в выводе — диагностика headless-WPF shutdown (Program.cs), не ошибка загрузки.

**Commons-краулер:** единственный экземпляр, мягкий режим; изменений references за раунд — czechoslovakia.json (new, verification-коммит) + cyprus.json (reverted, formatting-only noise).

**Бэклог (обновлён):** после Экваториальной Гвинеи в порядке обхода — **ESTONIA** (интро L66818), затем ETHIOPIA (L67115), FALKLAND ISLANDS (L67196). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 91)

### ✅ Round 91: EGYPT (new-country build egypt.json, +95 записей) → **15514/21533 (72%)**, 119 файлов references, integrity 0

**Открытие:** после Эквадора по обходу — **EGYPT**. egypt.json НЕ существовал (проверено до билда: glob *egypt* → пусто) → new-country build по шаблону _r90_build.py. **Покрытие впервые превысило 71% → 72%**.

**Секция EGYPT:** START = интро «The Arab Republic of Egypt, located on the northeastern...» (L66135); END = интро Экваториальной Гвинеи «The Republic of Equatorial Guinea (formerly Spanish...» (L66770). Срез lines[66134:66769] = 635 строк; после NOISE_RE-фильтра — 623 (noise ровно 12: indd ×4, PAGE ×4, бегущие колонтитулы «EGYPT» ×3, bleed «490 EQUATORIAL GUINEA» ×1). Структура: интро + ARAB REPUBLIC (L66143) + «AH1391- / 1971- AD» (L66144) + DECIMAL COINAGE (L66145). Легенды MINT MARKS нет, маркеров дворов в date-lines нет → mints=[] у всех записей.

**КЛЮЧЕВАЯ ОСОБЕННОСТЬ — двойное датирование AH/AD:** date-lines имеют три формата: «AH1425-2004» (дефис), «AH1429/2008» (слэш), «AH1429 (2008)» (скобки). Дефолтный DATE_LINE_RE Suffice без расширений (AD-год preceded by -, / or ( — не-alphanumeric lookbehind OK; опциональная группа \)? поглощает закрывающую скобку «(2008)»). Дефолтный YEAR_RE НЕ работает (строка начинается с «AH») → **новый EGYPT_YEAR_RE** расширяет его AH<3-4 цифр><sep>[-/(] префиксом (r86 DJIBOUTI_YEAR_RE обрабатывает только «AH-2002», НЕ «AH1425-2004» — потребовалось новое расширение). Захвачен AD-год (хиджра-год отброшен как не-AD). Аномалия KM#920: «AH1424-2004» (AH1424 spans 2003–2004) — AD-год захвачен as printed (2004), verbatim.

**Инвентарь чанков:** 95 монет KM#903–KM#1006 + A-префикс refs (11: A998/A936/A989/A957/A958/A986/A961/A962/A963/A988/A999) + дробные 942.1/942.2 + суффиксы 941a/940a. Деномы: 5 PIASTRES ×2, 10 PIASTRES ×2, 20 PIASTRES ×1, 25 PIASTRES ×1, 50 PIASTRES ×3, 1/2 POUND ×1, POUND ×36, 5 POUNDS ×43, 10 POUNDS ×6. Металлы: 0.720 Silver ×49, 0.875 Gold ×32, Brass ×2, Brass Plated Steel ×2, Copper-Nickel ×2, Nickel Plated Steel ×2, Copper Plated Steel ×1, 0.725 Silver ×1 (KM#934), 0.925 Silver ×1 (KM#911), биметаллы ×3 (KM#940 Brass/CuNi-ring; KM#940a/1001 Brass Plated Steel/Nickel Plated Steel ring). Годы: min=2001 max=2015, пустых нет. Порядок каталога немонотонен по номерам KM — сохранён verbatim.

**Решение по классификации (правило r80, locked в r84–r90):** precious | Subject | Series → comm. Результат — **circ=8 / comm=87**. Circulating: {941, 941a, 990, 991, 942.1, 942.2, 940, 940a} — базовые металлы без Subject/Series (включая два биметалла KM#940/940a). Comm: 85 записей с Subject + KM#918/KM#925 (серебро без Subject → comm по precious-полю locked правила, ключ series отсутствует). **Полей Series в секции ровно ОДИН: KM#958 «Series: Value»** — каталожная особенность (строка «Series: Value» перед Subject); тема взята из Subject по приоритету r77 («Radio and Television Festival»), «Value» не используется как тема.

**Деном-конвенции НОВЫЕ (прецедента нет):** N PIASTRES → «N пиастров» (род. мн., мужской род пиастр); POUND → «фунт» (bare, faithful — число не добавляется, прецедент CENTAVO bare-denom); 1/2 POUND → «1/2 фунта» (faithful дробь + род. ед.); N POUNDS → «N фунтов» (прецедент alderney «5 фунтов»). En faithful lowercase: «5 piastres», «pound», «1/2 pound», «5 pounds», «10 pounds».

**Металлы:** r77 base (Brass → «латунь»; Copper Plated Steel → «сталь, плакированная медью»; Copper-Nickel → «медно-никелевый сплав (мельхиор)»; Nickel Plated Steel → «никелированная сталь»; Brass Plated Steel → «латунированная сталь»; пробы stripped в ru, faithful в en). **Биметаллы: плакировка СОХРАНЯЕТСЯ по компонентам** (прецедент azerbaijan/bolivia/botswana/brazil «биметалл: латунированная сталь в центре...») — кастомный _bm_part_ru применяет plated-ветки к каждому компоненту (r77 part_ru потерял бы плакировку: translate_metal_ru находит «brass» → «латунь»). Итог: KM#940 → «биметалл: латунь в центре, медно-никелевый сплав (мельхиор) в кольце»; KM#940a/1001 → «биметалл: латунированная сталь в центре, никелированная сталь в кольце».

**Date-lines / тиражи:** 68 числовых notes (dl==1 + numeric token; min=25 KM#988, max=8,000 KM#912). Multi-dl чанки ×5 (KM#991 ×5 лет, KM#942.1 ×2, KM#942.2 ×5, KM#940 ×2, KM#940a ×4) → notes пустые по конвенции r80 dl!=1. DL==1 с dash-token (22 чанки) → notes пустые. Формат «AH1429-2008 250————175» (KM#984): mintage=250 numeric, цены склеены без пробелов — DATE_LINE_RE берёт первый токен (mintage) корректно. KM#942.2 пропускает AH1432-2011 в источнике (годы 2007–2010, 2012 — non-consecutive, format_years даёт список через запятую) — verbatim gap.

**Subject verbatim:** опечатки источника сохранены — «Enviromental» ×2 (KM#963 «Silver Jubilee Egyptian Enviromental Protection», KM#983 «Silver Jubilee Enviromental Protection Agency»); строчная «jubilee» (KM#977 vs заглавная в A962/965/960); truncated subjects «50th Anniversary» (KM#998, KM#999 — обрыв в источнике). U+2019 ×4 в Subject («National Women’s Council» KM#922/923/930/931) — легитимный символ, verbatim (прецедент british_antarctic_territory «Shackelton’s»).

**Артефакты (НЕ извлекаются):** U+00C0 ×8 (в Rev-описаниях KM#910/936/915/957/911/A936/916/A957 — кодтовая точка U+00C0 перед пробелом + «ag», ломаная лигатура «fl»); U+00BF ×3 («Cu» + U+00BF + «c» в Obv KM#938; «Raised » + U+00BF + «st» в Rev KM#1005/1006 — ломаная лигатура «fi»); U+201C/U+201D ×7 каждый (кавычки-ёлочки в Rev-описаниях: IFOS, 50, 100); интро-артефакт «(1,1001,450 sq.» (L66136, text-layer glitch площади). File-скан entry-полей чист: U+00C0/BF/FB01=0, CJK=0, Bengali=0, numista=0, U+201C/D=0 в полях (кавычки confined to non-extracted Rev), U+2019 ×8 = 4 subjects × (series + series_en).

**Результат билда:** `_r91_extract.py` + `_r91_build.py`. Два дефекта unstructured_notes пойманы ДО запуска (компилировались, но контент неверен): экранирование кавычек в описании пустых notes + ASCII-апостроф вместо U+2019 — исправлены и верифицированы codepoint-сканом; билд прошёл с первого прогона (все asserts: границы 66134/66769, raw=635/filtered=623, 95 чанков, полный порядок refs, denom/metal Counters, circ=8/comm=87, subject dict 85 записей, Series=[(958, Value)], dl-счётчики, годы 2001–2015, 68 notes + спот-значения, denom/metal ru/en mapping per entry, key order). New-file guard прошёл. Файл `egypt.json`: issuer egypt / Арабская Республика Египет / Egypt (r89 naming rule: official full name ru + common short form en); **circulating=8, commemorative=87**. Re-parse OK.

**Гейты:**
- Coverage recount: **15514/21533 = 72%**, integrity 0, **119 файлов references**. Дельта точна (+95/+95 от 15419/21438). Краулер не мешал раунду (git status чист кроме egypt.json).
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF/FB01=0, empty required fields=0, dupes=0, key-order drift=0; U+2019 ×8 (легитимно), U+201C/D ×0 в полях.
- Bin-копии: оба refs dirs обновлены 118→119 файлов — скопирован ТОЛЬКО файл раунда.
- xaml-smoke: `ReferenceWindow OK countries=119 entries=21533 errors=0 en: nominal=15828 (+95) series=8844 (+85 = 85 записей с темой) metal=14974 (+95)`, exit=0. Дельты точны по расчёту.

**Commons-краулер:** единственный экземпляр, мягкий режим (CRAWL_WORKERS=1, MIN_GAP=4.00), python PID 18956; изменений references за время раунда нет (ancient_rome/colonial_america закоммичены в f668db2 до раунда).

**Бэклог (обновлён):** после Экваториальной Гвинеи в порядке обхода — **EQUATORIAL GUINEA** (интро L66770), затем ESTONIA (L66818), ETHIOPIA (L67115), FALKLAND ISLANDS (L67196). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 90)

### ✅ Round 90: ECUADOR (new-country build ecuador.json, +19 записей) → **15419/21438 (71%)**, 118 файлов references, integrity 0

**Открытие:** после Восточного Тимора по обходу — **ECUADOR**. ecuador.json НЕ существовал (проверено до билда: glob *ecuador* → пусто) → new-country build по шаблону _r89_build.py.

**ВАЖНО — граница секции (ловушка зонда):** END = интро Египта «The Arab Republic of Egypt, located on the northeastern...» (L66135, idx 66134). Первичный зонд, искавший строку, начинающуюся с «Egypt», нашёл idx 66137 (середина интро Египта — L66138 «Egypt is an almost rainless expanse...») — НЕВЕРНО (захватил бы 3 строки чужого интро). Исправлено: END = начало абзаца-интро. Срез lines[65996:66134] = 138 строк; после NOISE_RE-фильтра — 135 (noise ровно 3: indd L66132, PAGE 487 L66133, бегущий колонтитул «486 EGYPT» L66134).

**Секция ECUADOR:** START = интро «The Republic of Ecuador, located astride the equator...» (L65997); структура: интро + REPUBLIC (L66004) + REFORM COINAGE (L66005) + «100 Centavos = 1 Dollar» (L66006). Легенды MINT MARKS нет, маркеров дворов нет → mints=[] у всех записей.

**Инвентарь чанков:** 19 монет KM#104–KM#127 (включая суффикс **104a**). Деномы: CENTAVO (Un) ×2, 5 CENTAVOS (Cinco) ×1, SUCRE (Un) ×12, 25000 SUCRES ×4. Металлы: Brass ×1, Copper Plated Steel ×1, Steel ×1, 0.900 Gold ×1, 0.999 Gold ×3, 0.999 Silver ×4, 0.925 Silver ×8. Годы: min=2002 max=2015, пустых нет. Порядок каталога немонотонен по номерам KM (…127, 112, 113, 120, 114) — сохранён verbatim.

**Решение по классификации (правило r80, locked в r84–r89):** precious | Subject | Series → comm. Результат — **circ=2 / comm=17**. Circulating: KM#104 (Brass) и KM#104a (Copper Plated Steel) — базовые металлы без тематических полей. Comm: 15 записей с Subject («Juan Montalvo», «Homage to Jefferson Pérez Quezada», «World Cup Soccer», «450th Anniversary - Founding of Cuenca», «Independence 200th Anniversary», «Massacre, 200th Anniversary», «200th Anniversary - Independence Movement» ×3, «FIFA» ×2, «Ibero- American series», «IBERO-AMERICA Series», «IBERO- AMERICAN series», «2006 World Cup Soccer») + KM#119/KM#113 (серебро без Subject → comm по precious-полю locked правила; ключ series отсутствует). Полей Series в секции НОЛЬ (проверено вручную) → тема только из Subject.

**Деномы со скобочными пометками:** «(Un)»/«(Cinco)» сохранены **verbatim** (прецедент canada.json «1 доллар (Луи)»); значение пометок в секции не поясняется — интерпретация НЕ вводилась (discard-unverified-data policy). Конвенция цент/сукре: CENTAVO → «центаво», N CENTAVOS → «N центаво» (несклоняемо, bolivia/brazil прецедент); SUCRE → «сукре» (новая конвенция, прецедента нет — стандартный ru термин, несклоняемо); 25000 SUCRES → «25000 сукре» (без разделителя тысяч, faithful). En faithful: «centavo (Un)», «5 centavos (Cinco)», «sucre (Un)», «25000 sucres». Баг билдера пойман asserts-ами: .upper() в d_disp верхний регистр применял и к пометкам («(UN)») — убран; regex en «sures» → «sucres» (опечатка пропущена «c») — исправлено.

**Date-lines / тиражи:** 9 числовых notes: KM#118 «Тираж 25 000 шт.», KM#121 «Тираж 1 000 шт.», KM#116 «Тираж 200 шт.», KM#122 «Тираж 125 шт.», KM#124 «Тираж 120 шт.», KM#125 «Тираж 10 000 шт.», KM#126 «Тираж 500 шт.», KM#113 «Тираж 1 000 шт.», KM#120 «Тираж 12 000 шт.». Аномалия KM#123: date-line «2011  Proof, rare 25 — — — — —» — слово «Proof» ломает DATE_LINE_RE → dl==0 (прецедент r86 KM#41); год 2011 захвачен YEAR_RE; notes='' по конвенции r80 dl!=1; пометка «rare 25» не фиксируется. KM#114: «ND(2006)» → год 2006 через ND-префикс YEAR_RE (расширение r86, теперь в дефолте). Маркеров дворов нет → mints=[] у всех 19 записей.

**Subject с артефактами переноса строк:** «Ibero- American series» (KM#127) и «IBERO- AMERICAN series» (KM#120) сохранены **verbatim** — устоявшийся прецедент cuba/brazil/china/belarus/liberia/cookislands/czech/kazakhstan (конвенция НЕ сшивает дефисный перенос; проверено grep по references до билда). Subject KM#115 содержит U+00E9 «Pérez» (легитимный латинский символ, verbatim — file-скан подтвердил 2 вхождения = series + series_en).

**Артефакты:** U+00BF ×1 в Rev-легенде KM#115 (кодтовая точка U+00BF перед пробелом + «gure» — ломаная лигатура «fi», НЕ извлекается); «Pacifi c» (L65998, ASCII пробельный артефакт) и «world’s» (U+2019, L66002) в интро — не извлекаются. Файл-скан: numista=0, CJK=0, Bengali=0, U+00C0/BF/FB01=0 (скан чист с первого прогона после правки билдера).

**Металлы:** r77 base: Brass → «латунь»; Copper Plated Steel → «сталь, плакированная медью» (r77 ветка); Steel → «сталь»; пробы .900/.925/.999 stripped в ru («золото»/«серебро»), faithful в en. En metal верbatim-регистр источника.

**Результат билда:** `_r90_extract.py` + `_r90_build.py` (все asserts прошли; таблица 19 записей верифицирована визуально по сырым чанкам). New-file guard прошёл. Файл `ecuador.json`: issuer ecuador / Эквадор / Ecuador; **circulating=2, commemorative=17**; верхнеуровневая схема по прецеденту timor_leste.json. Re-parse OK. Базовые regex suffice (расширений не потребовалось).

**Гейты:**
- Coverage recount: гейт раунда (до появления colonial_america.json) — **15419/21433 = 71%**, integrity 0, 117 файлов; после гейта краулер добавил новый файл colonial_america.json (+5 записей Commons-схемы без catalog_numbers) → покрытие на момент коммита — **15419/21438 = 71%**, 118 файлов references. Знаменатель также включает +1 запись ancient_rome.json (краулер, не закоммичена; верифицируется отдельно).
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF/FB01=0, empty required fields=0, dupes=0, key-order drift=0; U+00E9 ×2 (series + series_en KM#115 — легитимно).
- Bin-копии: оба refs dirs обновлены 116→117 файлов — скопирован ТОЛЬКО файл раунда (ancient_rome в bin остаётся старой версии → smoke entries атрибутирован чистно).
- xaml-smoke: `ReferenceWindow OK countries=117 entries=21432 errors=0 en: nominal=15733 (+19) series=8759 (+15 = 15 записей с темой) metal=14879 (+19)`, exit=0. Дельты точны по расчёту (entries=21413+19; ancient_rome +1 краулера в bin не попал — атрибуция чистая).

**Commons-краулер:** единственный экземпляр, мягкий режим (CRAWL_WORKERS=1, MIN_GAP=4.00), python PID 18956 (pwsh-обёртка 18656), лог tools/refcrawl/crawl_r86_log.txt (пуст — stdout block-buffered). Состояние references на момент коммита раунда: (1) ancient_rome.json +1 запись Commons-схемы (nominal «1999.17 med», years 1999, reverse_url — валидна, НЕ закоммичена); (2) colonial_america.json НОВЫЙ файл краулера: issuer «U.S. Colonial Period», 5 circulating-записей Commons-схемы (nominal/obverse_url/reverse_url/years), notes — валидная кириллица (U+0410–U+044F + U+2014; CJK/Bengali/mojibake-range = 0; кракозябры в PowerShell-выводе были артефактом ANSI-чтения UTF-8, не данных) — НЕ закоммичен, верифицируется отдельно (прецедент 0d30d57); (3) croatia.json перезаписан краулером formatting-only (LF→CRLF + отступы; JSON семантически идентичен HEAD — проверено сравнением parsed-объектов) → ОТКАЧЕН через git checkout (форматирование-шум в историю не тащим).

**Бэклог (обновлён):** после Эквадора в порядке обхода — **EGYPT** (интро L66135 «The Arab Republic of Egypt...»), затем EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 89)

### ✅ Round 89: EAST TIMOR / TIMOR-LESTE (new-country build timor_leste.json, +7 записей) → **15400/21414 (71%)**, 116 стран, integrity 0

**Открытие:** секция EAST TIMOR была обнаружена в раунде 88 (находится между EAST CARIBBEAN STATES и ECUADOR; старый бэклог её полностью пропускал — исправлено там же). timor_leste.json НЕ существовал (проверено до билда: glob *timor* → пусто) → new-country build по шаблону _r88_build.py.

**Секция EAST TIMOR (DEMOCRATIC REPUBLIC OF TIMOR-LESTE):** L65879–L65996 (printed page ~485), START = интро «East Timor, population: 522,433...» (L65879, idx 65878), END = интро Эквадора «The Republic of Ecuador, located astride the equator...» (L65997, idx 65996). Срез lines[65878:65996] = 118 строк; после NOISE_RE-фильтра — 115 (noise ровно 3: indd L65971, PAGE 486 L65972, бегущий колонтитул «ECUADOR 485» L65973). Структура: интро + заголовок «DEMOCRATIC REPUBLIC OF / TIMOR-LESTE» (L65899–L65900, две строки) + DECIMAL COINAGE (L65901); строки MONETARY SYSTEM нет; легенды MINT MARKS нет, маркеров дворов нет → mints=[] у всех записей.

**Инвентарь чанков:** 7 монет KM#1–KM#7. Деномы: CENTAVO ×1, 5/10/25/50/100/200 CENTAVOS ×1 каждая. Металлы: Nickel Clad Steel ×3, Nickel-Brass ×2, два биметалла (Copper-nickel center in aluminum-bronze ring ×1; Aluminum-bronze center in Copper-nickel ring ×1). Годы: min=2003 max=2017, пустых нет. dl-структура: KM#1=7, KM#2=9, KM#3=10, KM#4=9, KM#5=9, KM#6=2, KM#7=1 date-lines.

**Классификация (правило r80, locked в r84–r88):** precious | Subject | Series → comm. Результат — **circ=7 / comm=0**: все чанки базовые металлы без тематических полей (полей Subject/Series в секции НОЛЬ — проверено вручную). Пустой список commemorative допустим по схеме (прецедент poarch_creek_indians.json с пустым circulating).

**Хвост MINT SETS/PROOF SETS (MS1-3/PS1-3, L65987–L65996):** НЕ извлекается — наборы не имеют номинала, locked конвенция = чанки монет KM#. Технически инертен: строки MS/PS не матчат STRICT_KM_RE (требует цифры после «KM#»; заголовочная строка «KM# Date Mintage...» — тоже нет), года в начале строк нет → YEAR_RE/DATE_LINE_RE инертны для хвоста. Задокументировано в unstructured_notes.

**Тиражи:** многострочные блоки (член+proof чередуются: например KM#1 — 2003 с тиражом 1,500,000 + proof 12,500; 2004 — 1,500,000; 2005 — proof 12,500; 2012 — proof 2,000) → dl!=1 у 6 из 7 чанков, у KM#7 единственная date-line с токеном «—» → по конвенции r80 notes='' у всех записей; тиражи присутствуют в источнике но не фиксируются (прецедент Djibouti KM#89, раунд 86).

**Конвенции номиналов:** центаво-конвенция по прецеденту bolivia/brazil — «N центаво» несклоняемо («5/10/25/50/100/200 центаво»), bare CENTAVO → «центаво»; en faithful строчные («centavo», «N centavos»). Проверено grep по существующим справочникам до билда.

**Конвенции металлов:** r77 base: Nickel Clad Steel → «никелированная сталь» (прецедент r75/r77: bosnia/barbados/azerbaijan/seychelles); Nickel-Brass → «никелевая латунь»; два биметалла через r77 bm-шаблон («биметалл: ... в центре, ... в кольце»): KM#6 → «биметалл: медно-никелевый сплав (мельхиор) в центре, алюминиевая бронза в кольце»; KM#7 → «биметалл: алюминиевая бронза в центре, медно-никелевый сплав (мельхиор) в кольце». en faithful (включая регистр источника «Copper-nickel»/«aluminum-bronze»).

**Артефакты:** U+FB01 ×2 ТОЛЬКО в строках заголовков MINT/PROOF SETS («Identi…cation», L65988/L65993) — НЕ извлекаются (leak-guard билдера расширен кодовой точкой U+FB01); «fl edgling» (L65884) и «fi rst» (L65897) в интро — чистый ASCII пробельный артефакт (non-ascii codepoints = 0), не извлекается. Файл-скан: numista=0, CJK=0, Bengali=0, U+00C0/BF/FB01=0.

**Issuer naming:** каталожный заголовок verbatim «DEMOCRATIC REPUBLIC OF TIMOR-LESTE»; интро: «Emerging as the Democratic Republic of Timor-Leste and commonly known as East Timor» → issuer_ru = официальное полное название «Демократическая Республика Восточный Тимор», issuer_en = общепринятая короткая форма «Timor-Leste». Первая монета новой республики — 2003 (интро L65897–L65898).

**Результат билда:** `_r89_extract.py` + `_r89_build.py` (все asserts прошли; таблица 7 записей верифицирована визуально по сырым чанкам). New-file guard прошёл. Файл `timor_leste.json`: issuer timor_leste / Демократическая Республика Восточный Тимор / Timor-Leste; **circulating=7, commemorative=0**; верхнеуровневая схема по прецеденту east_caribbean_states.json. Re-parse OK. Базовые regex suffice (расширений не потребовалось).

**Гейты:**
- Coverage recount: **15400/21414 = 71%**, integrity 0, **116 стран**. Примечание: знаменатель включает +1 запись из параллельного Commons-краула (ancient_rome.json — ещё не закоммичена; верифицируется отдельно после завершения прохода).
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF/FB01=0 (скан чист с первого прогона), empty required fields=0, dupes=0, key-order drift=0.
- Bin-копии: оба refs dirs обновлены 115→116 файлов — скопирован ТОЛЬКО файл раунда (ancient_rome в bin остаётся старой версии → smoke entries атрибутирован чистно).
- xaml-smoke: `ReferenceWindow OK countries=116 entries=21413 errors=0 en: nominal=15714 (+7) series=8744 (+0 — тем в секции нет) metal=14860 (+7)`, exit=0. Дельты точны по расчёту (entries=21406+7; ancient_rome +1 краулера в bin не попал — атрибуция чистая).

**Commons-краулер:** единственный экземпляр, мягкий режим (CRAWL_WORKERS=1, MIN_GAP=4.00), PID 18656, лог tools/refcrawl/crawl_r86_log.txt; изменений references сверх ancient_rome (+1) за время раунда нет.

**Бэклог (обновлён):** после Тимора в порядке обхода — **ECUADOR** (L65997), затем EGYPT (L66135), EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 88)

### ✅ Round 88: EAST CARIBBEAN STATES (new-country build east_caribbean_states.json, +39 записей) → **15393/21407 (71%)**, 115 стран, integrity 0

**Открытие:** после Доминиканы по обходу — **EAST CARIBBEAN STATES**. east_caribbean_states.json НЕ существовал (проверено до билда: glob *caribbean*/east_* → пусто; grep «Caribbean/Кариб» по references → только unstructured_notes доминиканы + series niue) → new-country build по шаблону _r87_build.py.

**ВАЖНО — граница секций (исправление бэклога):** между ECS и Эквадором находится секция **EAST TIMOR (TIMOR-LESTE)** (L65879–L65996, включая хвост MINT/PROOF SETS); старый бэклог полностью пропускал Восточный Тимор — исправлено здесь. Итог: ECS = **L65591–L65878** (288 строк), END = интро «East Timor, population:...» (idx 65878). Следующая секция после ECS = **EAST TIMOR**, не ECUADOR (ECUADOR — L65997).

**Секция EAST CARIBBEAN STATES:** START = интро «The East Caribbean States, formerly the British Caribbean Territories (Eastern Group)...» (L65591, idx 65590); заголовок «EAST CARIBBEAN STATES» L65611 + STANDARD COINAGE L65612 + «100 Cents = 1 Dollar» L65613 (восточно-карибский доллар — валютный союз Восточной группы; строк MONETARY SYSTEM/REFORM COINAGE нет). Срез lines[65590:65878] = 288 строк; после NOISE_RE-фильтра — 282 (noise ровно 6: indd ×2 L65656/L65831, PAGE-заголовки ×2 L65657/L65832, бегущие колонтитулы «EAST CARIBBEAN STATES 483»/«484 EAST CARIBBEAN STATES» L65658/L65833). Легенды MINT MARKS нет, маркеров дворов нет → mints=[] у всех записей.

**Групповой эмитент:** отдельный файл east_caribbean_states.json (прецедент группового эмитента r80: poarch_creek_indians.json); Барбадос вышел из союза в 1973 и имеет собственный barbados.json (поздняя секция) — гейт-скан подтвердил **ноль пересечений каталожных номеров** с barbados.json.

**Инвентарь чанков:** 39 монет KM#. Деномы: CENT ×2, 2/5 CENTS ×1, 10 CENTS ×2, 25 CENTS ×2, DOLLAR ×8, 2 DOLLARS ×5, 8 DOLLARS ×1, 10 DOLLARS ×17. Металлы: Aluminum ×4, Copper-Nickel ×8, Copper-Nickel Gilt ×8, Nickel Plated Steel ×2, Silver ×1, 0.925 Silver ×11, 0.9166 Gold ×5. Буквенные ref: префиксы **A88/B88** + суффиксы **37a/38a/41a/43a/45a/47a/49a** — STRICT_KM_RE ([A-Z]?\d+[a-z]?) обрабатывает оба типа. Порядок каталога немонотонен по номерам KM (…86, 58, 51…) — сохранён verbatim.

**Решение по классификации (правило r80, locked в r84/r85/r86/r87):** precious | Subject | Series → comm. Результат — **circ=9 / comm=30**. Circulating: KM#10/34/35/36 (алюминий), 37/38/39 (Copper-Nickel), 37a/38a (Nickel Plated Steel) — без тематических полей. Comm: 28 записей с Subject («Golden Jubilee Monarchs» ×15, «British Military Leaders» ×3, «80th Birthday - Queen Elizabeth II» ×2, «Coronation Jubilee», «25th Anniversary», «Financial Information Month», «Financial Information Month, 10th Anniversary», «OECS Economic Union», «Queen Elizabeth II Celebration», «Queen Elizabeth II - Country Life», «Queen Elizabeth II 60th Wedding Anniversary») + KM#59/KM#91 (серебро без Subject/Series → comm по precious-полю locked правила; ключ series отсутствует — field-based решение без ad-hoc). Полей Series в секции НОЛЬ (проверено вручную) → тема только из Subject.

**Date-lines / тиражи:** 19 числовых notes: 5× «Тираж 5 000 шт.» (KM#40/42/44/46/48), «Тираж 500 000 шт.» (KM#58), 8× «Тираж 10 000 шт.» (KM#51/54/57 + KM#41/43/45/47/49), 5× «Тираж 100 шт.» (золотые KM#41a/43a/45a/47a/49a). **ОЦЕНОЧНЫЕ тиражи «Est.»**: A88/B88 (2006, Est. 25000), KM#88/89/90 (2007, Est. 30000) — каталог помечает их как оценочные; DATE_LINE_RE не матчит такие строки (dl==0 у всех пяти); по конвенции числового токена + правилу r80 dl!=1 → notes='' (значения задокументированы в unstructured_notes, новая конвенция «оценка» не вводилась). У circulating-чанков тиражи — прочерки.

**Конвенции номиналов:** цент/доллар по прецеденту belize/barbados/australia — bare CENT → «цент», 2 CENTS → «2 цента» (australia), N CENTS → «N центов»; bare DOLLAR → «доллар», 2 DOLLARS → «2 доллара» (belize), N DOLLARS → «N долларов»; en faithful строчные («cent», «2 cents», «dollar», «10 dollars»). Проверено grep по существующим справочникам до билда.

**Конвенции металлов:** r77 base: Aluminum → «алюминий»; Copper-Nickel → «медно-никелевый сплав (мельхиор)»; **Copper-Nickel Gilt → «медно-никелевый сплав, позолоченный»** (ветка gilt r77; прецедент benin.json + british_virgin_islands.json — тот же валютный союз); Nickel Plated Steel → «никелированная сталь» (прецедент r75/r77: bosnia/barbados/azerbaijan/seychelles). Пробы .925/.9166 stripped в ru («серебро»/«золото»), faithful в en («0.925 Silver»/«0.9166 Gold»). KM#59 «Silver partially gilt» — квалификатор отброшен по конвенции metal-поля r77 (захвачено designation «Silver»), задокументировано.

**Неизвлечённые поля (задокументированы):** KM#10 «Note: Prev. KM#1» + «Shape: Scalloped»; KM#88/89/90 «Shape: 7-Sided» — схема не имеет полей shape/cross-ref.

**Лигатурные артефакты:** в срезе = 0 кодовых точек; «fi rst» (L65602, интро) — чистый ASCII пробельный артефакт (проверено: non-ascii codepoints в строке = 0), не извлекается.

**Результат билда:** `_r88_extract.py` + `_r88_build.py` (все asserts прошли; таблица 39 записей верифицирована визуально по сырым чанкам). New-file guard прошёл. Файл `east_caribbean_states.json`: issuer east_caribbean_states / Восточно-Карибские Штаты / East Caribbean States; **circulating=9, commemorative=30**; верхнеуровневая схема по прецеденту dominican_republic.json. Re-parse OK. Базовые regex suffice (расширений не потребовалось).

**Гейты:**
- Coverage recount: **15393/21407 = 71%**, integrity 0, **115 стран**. Примечание: знаменатель включает +1 запись из параллельного Commons-краула (ancient_rome.json — ещё не закоммичена; верифицируется отдельно после завершения прохода).
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF=0 (скан чист с первого прогона), empty required fields=0, dupes=0, key-order drift=0, **barbados overlap=0**.
- Bin-копии: оба refs dirs обновлены 114→115 файлов — скопирован ТОЛЬКО файл раунда (ancient_rome в bin остаётся старой версии → smoke entries атрибутирован чистно).
- xaml-smoke: `ReferenceWindow OK countries=115 entries=21406 errors=0 en: nominal=15707 (+39) series=8744 (+28 = 28 записей с темой) metal=14853 (+39)`, exit=0. Дельты точны по расчёту (entries=21367+39; ancient_rome +1 краулера в bin не попал — атрибуция чистая).

**Commons-краулер:** единственный экземпляр, мягкий режим (CRAWL_WORKERS=1, MIN_GAP=4.00), PID 18656, лог tools/refcrawl/crawl_r86_log.txt; изменений references сверх ancient_rome (+1) за время раунда нет.

**Бэклог (обновлён):** после ECS в порядке обхода — **EAST TIMOR** (интро L65879, секция L65879–L65996; обнаружена в этом раунде), затем ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 87)

### ✅ Round 87: DOMINICAN REPUBLIC (new-country build dominican_republic.json, +6 записей) → **15354/21368 (71%)**, 114 стран, integrity 0

**Открытие:** обход раундов 60–86 — алфавитный/страничный по странам «B/C/D» (... → Czech Republic → Denmark → Djibouti). Следующая секция SCOWC после Джибути — **DOMINICAN REPUBLIC**. dominican_republic.json НЕ существовал (урок r61 проверен до билда: `*dominican*.json` среди 113 справочников → пусто; grep «Dominican/Доминикан» по references → единственное упоминание в границе djibouti.json) → new-country build по шаблону _r86_build.py/djibouti.json.

**Секция DOMINICAN REPUBLIC:** L65523–L65590 (printed pages ~482–483), START = интро «The Dominican Republic, which occupies the eastern two-thirds of the island of Hispaniola...» (L65523, idx 65522), END = интро Восточно-Карибских штатов «The East Caribbean States, formerly the British Caribbean Territories...» (L65591, idx 65590). ВАЖНО: заголовок секции «EAST CARIBBEAN STATES» находится на L65611 — ВНЕ среза; интро-абзац ECS занимает L65591–L65610. Срез lines[65522:65590] = 68 строк; после NOISE_RE-фильтра — 68 (noise в срезе отсутствует). Структура: заголовки REPUBLIC + REFORM COINAGE; строка MONETARY SYSTEM «1937: 100 Centavos = 1 Peso Oro» (Доминиканская Республика использует песо, не доллар); легенды MINT MARKS нет, маркеры в date-lines отсутствуют → mints=[] у всех записей.

**Инвентарь чанков (denom/metal Counters):**
- Деномы: PESO ×2, 5 PESOS ×1, 10 PESOS ×1, 25 PESOS ×1, 60 PESOS ×1 (сумма 6).
- Металлы: Brass ×1, Copper-Nickel ×2 (= 3 базовых), три биметалла: Stainless Steel center in Brass ring ×1, Brass center in Copper-Nickel ring ×1, Gold .750 center in Silver .925 ring ×1.
- Годы: min=2002 max=2010, пустых нет.

**Решение по классификации (правило r80, locked в r84/r85/r86):** precious | Subject | Series → comm. Результат — **circ=3 / comm=3**. KM#80.2 (Subject «Juan Pablo Duarte») и KM#89 (Subject «Sanchez») → comm; KM#123 (Bi-Metallic Gold .750 center in Silver .925 ring + Subject «60th Anniversary - Central Bank») → comm; KM#90/106/107 (базовые металлы, без тематических полей) → circ. Аномалия KM#90: Obv описывает «Pan American Games logo» (2003), но Subject/Series-поля каталогом не предоставлены → по locked field-based правилу относится к circulating — judgment-case задокументирован (locked правило существует именно ради отказа от ad-hoc решений; прецедент r85: классификация чисто по полям). Позиционная заметка: порядок каталога немонотонен по номерам KM (80.2, 90, 89, 106, 107, 123) — сохранён verbatim.

**Date-lines / тиражи:** KM#80.2 — 3 date-lines (тираж 2002 г. 80,000,000); KM#89 — ДВА блока «Date Mintage» в одном чанке (всего 4 date-lines: 2002 с тиражом 40,000,000 + 2005/2007/2008) → по конвенции r80 notes='' (dl!=1), тиражи присутствуют в источнике но не фиксируются; KM#106 — 4 date-lines, KM#107 — 3, KM#90 — 1 (прочерк); KM#123 — единственный числовой тираж секции: «Тираж 2 000 шт.» (2007, цена грейда PF65 450). Маркеров дворов нет → mints=[] у всех 6 записей.

**Конвенции номиналов:** песо-конвенция по прецеденту chile/colombia/cuba — «N песо» несклоняемо («5/10/25/60 песо»), bare PESO → «песо» (куба-прецедент); en faithful строчные («peso», «N pesos»). Проверено grep по существующим справочникам до билда.

**Конвенции металлов:** r77 base: Brass→«латунь»; Copper-Nickel→«медно-никелевый сплав (мельхиор)». Три биметалла через r77 bm-шаблон («биметалл: ... в центре, ... в кольце»): KM#89 → «биметалл: нержавеющая сталь в центре, латунь в кольце»; KM#106 → «биметалл: латунь в центре, медно-никелевый сплав (мельхиор) в кольце»; KM#123 → «биметалл: золото в центре, серебро в кольце» (пробы .750/.925 stripped в ru — конвенция r77/r82/r85; metal_en faithful: «Bi-Metallic Gold .750 center in Silver .925 ring»).

**Темы verbatim:** «Juan Pablo Duarte» (основатель Доминиканы), «Sanchez» (только фамилия в источнике — сохранена verbatim + задокументирована), «60th Anniversary - Central Bank» (KM#123, Rev-легенда «60 ANNIVERSARIO BANCO CENTRAL • 1947-2007»). Subject priority, Series fallback (r77) → series; у всех трёх памятных есть тема → ключ series присутствует.

**Лигатурные артефакты:** в срезе Доминиканы = 0 (артефакт «fi rst» U+00BF находится в интро ECS L65602 — вне среза). Легенды «REPUBLICA DOMINICANA»/«BANCO CENTRAL DE LA REPUBLICA DOMINICANA» — чистый ASCII, не извлекаются (Obv/Rev текст).

**Результат билда:** `_r87_extract.py` + `_r87_build.py` (все asserts прошли; таблица 6 записей верифицирована визуально по сырым чанкам). New-file guard прошёл. Файл `dominican_republic.json`: issuer dominican_republic / Доминиканская Республика / Dominican Republic; **circulating=3, commemorative=3**; верхнеуровневая схема по прецеденту djibouti.json. Re-parse OK. Базовые regex suffice (расширений YEAR_RE/DATE_LINE_RE не потребовалось).

**Гейты:**
- Coverage recount: **15354/21368 = 71%**, integrity 0, **114 стран**. Примечание: знаменатель включает +1 запись из параллельного Commons-краула (ancient_rome.json — новая circulating-запись схемы Commons без catalog_numbers; изменение НЕ закоммичено в этом раунде, будет верифицировано отдельно после завершения прохода краулера).
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF=0 (скан чист с первого прогона), empty required fields=0, dupes=0, key-order drift=0.
- Bin-копии: оба refs dirs обновлены 113→114 файлов — скопирован ТОЛЬКО файл раунда (ancient_rome в bin остаётся старой версии → smoke entries атрибутирован чистно).
- xaml-smoke: `ReferenceWindow OK countries=114 entries=21367 errors=0 en: nominal=15668 (+6) series=8716 (+3 = KM#80.2/89/123 с темой) metal=14814 (+6)`, exit=0 (бэкенд run.py 127.0.0.1:8300 жив, PID 19056). Дельты точны по расчёту (entries=21361+6; ancient_rome +1 краулера в bin не попал — атрибуция чистая).

**Commons-краулер (перезапущен в этом раунде):** единственный экземпляр, мягкий режим (CRAWL_WORKERS=1, MIN_GAP=4.00), PID 18656, лог tools/refcrawl/crawl_r86_log.txt; вчерашний проход остановился в 6:23 на странах «C» без COVERAGE SUMMARY. Первый результат нового прохода: +1 запись в ancient_rome.json (fill-логика существующих каталогов). Изменения краулера верифицируются и коммитятся отдельно от раундов (прецедент `0d30d57`).

**Бэклог (обновлён):** после Доминиканы в порядке обхода — **EAST CARIBBEAN STATES** (интро L65591, заголовок L65611; секция общей валюты — East Caribbean Dollar; решение по issuer-файлу pending), ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 86)

### ✅ Round 86: DJIBOUTI (new-country build djibouti.json, +11 записей) → **15348/21361 (71%)**, 113 стран, integrity 0

**Открытие:** обход раундов 60–85 — алфавитный/страничный по странам «B/C/D» (... → Croatia → Cuba → Cyprus → Czech Republic → Denmark). Следующая секция SCOWC после Дании — **DJIBOUTI**. djibouti.json НЕ существовал (урок r61 проверен до билда: `*djibouti*.json` среди 112 справочников → пусто) → new-country build по шаблону _r85_build.py/denmark.json.

**Секция DJIBOUTI:** L65423–L65522 (printed pages ~481–483), START = интро «The Republic of Djibouti (formerly French Somaliland and the French Overseas Territory of Afars and Issas)...» (L65423, idx 65422), END = интро «The Dominican Republic» (L65523, idx 65522). Срез lines[65422:65522] = 100 строк; после NOISE_RE-фильтра — 97 (отфильтрованы indd-строка, «===== PAGE 483 =====», running-header «482 DJIBOUTI»). Структура: заголовки REPUBLIC + STANDARD COINAGE; легенды MINT MARKS НЕТ; MONETARY SYSTEM-строки нет (деномы FRANCS — джибутийский франк).

**Инвентарь чанков (denom/metal Counters):**
- Деномы: 10 FRANCS ×2, 20 FRANCS ×1, 50 FRANCS ×1, 100 FRANCS ×4, 250 FRANCS ×2, 500 FRANCS ×1 (сумма 11).
- Металлы: Aluminum-Bronze ×3, Copper-Nickel ×3, Nickel Possibly Copper-Nickel-Zinc ×3 (= 9 базовых), 0.900 Silver ×1, Bi-Metallic Copper-Nickel center in Aluminum-Bronze ring ×1.
- Годы: min=2002 max=2012, пустых нет (KM#39 через AH-расширение).

**Решение по классификации (правило r80, locked в r84/r85):** precious | Subject | Series → comm. Результат — **circ=7 / comm=4**. KM#38/39/40 (Subject «25th Anniversary of Independence») → comm; KM#41 (0.900 Silver, без тематических полей) → comm только через precious, ключ series отсутствует (прецедент r41/r85 KM#929); KM#42 (Bi-Metallic, 2012, без тематических полей) → circ несмотря на national-motto легенду Rev («UNITE EGALITE PAIX»). Позиционная заметка: порядок каталога немонотонен по номерам KM (23, 34, 24, 25, 26, 38, 39, 40, 41, 42, 27 — KM#27 после разрыва страницы, позиция 10; KM#42 — позиция 9); заголовок STANDARD COINAGE есть, но классификация чисто по полям (locked правило).

**Марки монетных дворов:** маркер «(a)» присутствует в date-lines KM#23/24/25/26/27 (5 чанков), но легенды MINT MARKS в секции НЕТ → маркер не верифицируем → **mints=[] у всех 11 записей** (политика discard-unverified-data; внешняя веб-верификация недоступна). KM#34 — единственная запись без маркера в источнике.

**Расширение YEAR_RE (r86):** KM#39 date-line «AH-2002» — AH-префикс + невозможный хиджра-год (AH 2002 ≈ 2444 г. н.э.); сёстры KM#38/40 = ND-2002; серия = 25th Anniversary of Independence (2002 г. н.э.) → расширенный паттерн (необязательная группа (ND|AH) перед годом, get_chunks параметризован year_re — дефолт не изменён) захватывает число 2002. Diff-тест: единственное изменение по отношению к базовому regex — KM#39 years []→[2002]; все прочие поля идентичны.

**Аномалии KM#41:** date-line «2002  (a) Proof — — — — — —» — слово «Proof» между маркером и прочерками ломает DATE_LINE_RE → dl==0 только у этого чанка; годы захвачены YEAR_RE ([2002]); notes='' и mints=[] не затронуты. Строка «Note: Con...rmation requested» (артефакт U+00BF) не извлекается.

**Лигатурные артефакты (7 штук, confined to non-extracted text):** U+00C0 ×3 в Obv-тексте KM#38/39/40 («state ... ag» — флаг); U+00BF ×3 в metal-строке KM#38/39/40 («con...rmation of magnetic quality requested») + U+00BF ×1 в Note KM#41. Metal-извлечение останавливается на запятой после «Zinc» → leaks=0 по всем полям записей (leak-guard). Урок r85 применён превентивно: unstructured_notes описывает артефакты только по кодпоинтам (ASCII) → файл-скан чист с первого прогона.

**Конвенции металлов:** r77 base: Aluminum-Bronze→«алюминиевая бронза»; Copper-Nickel→«медно-никелевый сплав (мельхиор)». Djibouti-override: «Nickel Possibly Copper-Nickel-Zinc»→«никель (возможно медно-никель-цинковый сплав)» — сохранена неопределённость каталога («Possibly»; r77 base потерял бы её); metal_en faithful. 0.900 Silver → ru «серебро» (проба stripped), en «0.900 Silver» faithful (конвенция r77/r82/r85). Bi-Metallic Copper-Nickel center in Aluminum-Bronze ring → r77 bm-шаблон («биметалл: медно-никелевый сплав (мельхиор) в центре, алюминиевая бронза в кольце»).

**Конвенции номиналов:** r77 franc-family (benin-прецедент): «N франков» / «N francs» (10/20/50/100/250/500). Джибути использует франк; MONETARY SYSTEM-строки в секции нет.

**Тиражи:** все date-lines имеют прочерк тиража → notes='' у всех 11 записей (конвенция r80: token[2] = прочерк); хвостовые числа («180», «2.50/4.50» и т.п.) — цены грейдов, не тиражи.

**Результат билда:** `_r86_extract.py` + `_r86_build.py` (все asserts прошли; таблица 11 записей верифицирована визуально по сырым чанкам). New-file guard прошёл. Файл `djibouti.json`: issuer djibouti / Джибути / Djibouti; **circulating=7, commemorative=4**; верхнеуровневая схема по прецеденту denmark.json. Re-parse OK. Записей с темой 3 (KM#38/39/40); KM#41 — precious-no-theme без ключа series; mints=0; числовых notes=0.

**Гейты:**
- Coverage recount: **15348/21361 = 71%**, integrity 0, **113 стран**.
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF=0 (скан чист с первого прогона), empty required fields=0, dupes=0, key-order drift=0.
- Bin-копии: оба refs dirs обновлены 112→113 файлов (xaml-smoke bin + app win-x64 bin).
- xaml-smoke: `ReferenceWindow OK countries=113 entries=21361 errors=0 en: nominal=15662 (+11) series=8713 (+3 = KM#38/39/40 с темой) metal=14808 (+11)`, exit=0 (бэкенд run.py 127.0.0.1:8300 жив, PID 19056). Дельты точны по расчёту.

**Бэклог (обновлён):** после Джибути в порядке обхода — **DOMINICAN REPUBLIC** (L65523), EAST CARIBBEAN STATES (L65591), ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770). Commons-краулер: вчерашний проход остановился в 6:23 на странах «C» (Cape Verde/Ceylon/Chile, без COVERAGE SUMMARY) → перезапуск единственным экземпляром в мягком режиме (CRAWL_WORKERS=1, MIN_GAP=4.00) после коммита раунда; djibouti.json/denmark.json будут обработаны как существующие каталоги (fill-only-missing). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 85)

### ✅ Round 85: DENMARK (new-country build denmark.json, +67 записей) → **15337/21350 (71%)**, 112 стран, integrity 0

**Открытие:** обход раундов 60–84 — алфавитный/страничный по странам «B/C» (... → Croatia → Cuba → Cyprus → Czech Republic). Следующая секция SCOWC после Чехии — **DENMARK**. denmark.json НЕ существовал (урок r61 проверен до билда: `*denmark*.json` среди 111 справочников → пусто) → new-country build по шаблону _r80_build.py/costa_rica.json.

**Секция DENMARK:** L64499–L65422 (printed pages ~476–480), START = интро «The Kingdom of Denmark (Danmark)...» (L64499, idx 64498), END = интро Джибути «The Republic of Djibouti» (L65423, idx 65422). Срез lines[64498:65422] = 924 строки; после NOISE_RE-фильтра — 908. Структура: RULER (Margrethe II 1972—) → MINT MARKS («(h) - Copenhagen, heart» — единственная марка) → MINT OFFICIALS’/MONEYERS’ INITIALS (LG/JP/A/HV — должностные лица, не марки) → MONETARY SYSTEM (100 Øre = 1 Krone; референдум 28.09.2000: евро не вводится) → 67 чанков KM# → хвост MINT SETS (MS46–MS70) + PROOF SETS (PS1–PS12) инертен для regex; stray running-header «DJIBOUTI 481» отфильтрован.

**Инвентарь чанков (denom/metal Counters):**
- Деномы: 25 ØRE ×2, 50 ØRE ×2, KRONE ×2, 2 KRONER ×2, 5 KRONER ×2, 10 KRONER ×12, 20 KRONER ×28, 100 KRONER ×3, 200 KRONER ×1, 500 KRONER ×8, 1000 KRONER ×4, 3000 KRONER ×1 (сумма 67).
- Металлы: Aluminum-Bronze ×34, Bronze ×4, Copper-Nickel ×6 (= 44 базовых), 0.999 Silver ×15, 0.900 Gold ×8 (= 23 precious).
- Годы: min=2001 max=2016, пустых нет.

**Решение по классификации (правило r80, locked в r84):** precious | Subject | Series → comm. Результат — **circ=16 / comm=51**. Базовые тематические выпуски (Danish Towers ×6, Danish Ships ×9 + KM#921 Galathea, Fairy Tales в Aluminum-Bronze ×3) и Subject-монеты (KM#894 «Crown Prince’s Wedding», KM#937 «Queen’s 70th Birthday», KM#942/945, учёные KM#956–964 и др.) имеют оборотные тиражи (0.9–1.2 млн), но каталог позиционирует их как тематические выпуски с полями Series/Subject → comm. Расхождение с прецедентом r83 (Cyprus: базовая Subject-монета в circ) разрешено в пользу locked правила ради консистентности всех раундов. Позиционная заметка: circulating НЕ непрерывны — обычные 20 KRONER KM#944/953/955 переплетены среди памятных на позициях 40/43/44; заголовков STANDARD COINAGE/COMMEMORATIVE в секции нет → классификация чисто по полям.

**Марки монетных дворов:** легенда MINT MARKS — единственная марка «(h) - Copenhagen, heart»; 40 отметок в date-lines, 26 записей → **mints=[«Copenhagen (h)»]** у 26 записей (формат «имя (буква)», прецедент r84 «Jablonec nad Nisou (m)»); остальные 41 — mints=[]. Инициалы должностных лиц монетного двора и чеканщиков (LG=Laust Grove, JP=Jan Petersen, A=Johan Alkjaer, JS/HW/LGS) в date-lines не извлекаются в поля.

**Расширение DATE_LINE_RE (r85):** в датских строках Дании между годом и тиражом стоят инициалы («2001  LG; JP; A 10,530,000») — базовый regex их терял. Расширенный паттерн (необязательная группа инициалов) восстановил 7 строк: KM#868.1/866.2/873.1/874.1/869.1/887.1/955, включая тиражи KM#868.1 «10 530 000», KM#873.1 «14 640 000», KM#874.1 «11 180 000», KM#869.1 «5 700 000», KM#887.1 «4 800 000» + маркер (h). Diff-тест: число чанков не изменилось (67), все поля кроме date-lines идентичны, dl==0 → NONE. Итог: 38 чанков с dl==1 (37 числовых тиражей; KM#965 — прочерк → notes=''), многострочные → notes='' (конвенция r80, индекс [2]).

**Аномалии Subject (политика):**
- Легитимная диакритика сохранена verbatim: U+2019/U+201C/U+201D-апострофы и кавычки в темах («Andersen’s», «Queen’s», «Skyggen»), датские Ø/ø (KM#958/959 «H.C. Ørsted», KM#960/961 «Ole Rømer»).
- Опечатка источника сохранена verbatim + задокументирована: KM#927 «Voyage to Dublin, Irelend, ...» (→ Ireland); HAVHINGSTEN — реальный датский викинг-корабль (парусная реплика, рейс в Дублин 2008) — внутренняя согласованность каталога; внешняя веб-верификация недоступна (websearch 403 и т.п.).
- Регистр KM#921 «Danish ships» (строчная «s») — артефакт источника; в output не попадает (Subject-priority: тема = «The Galathea 3 expedition»).
- Лигатурные артефакты PDF (U+00C0/U+00BF вместо fi/fl-лигатур) обнаружены только в Obv/Rev тексте 16 чанков («hearts…ank» KM#869/873/874, «re…ection» и «…gures» Fairy Tales, «ice…ow» KM#917/918, «World’s …rst» KM#926, хвост MINT SETS) и в поля записей не попадают — leaks=0. Легенда Rev. KM#917/918 «POLARÅR 2007-2009» — легитимная датская надпись (polar year), Å не артефакт.

**Конвенции номиналов (tiebreaker ru.wikipedia «Датская крона», получен):** таблица монет даёт формы — «25/50 эре», «1 крона», «2 кроны», «5/10/20 крон»; субединица — «эре» (дат. øre); 25 эре выведены в 2008 (сходится с KM#868.2, годы 2002—2008). Итоговые ru-конвенции: «N ØRE»→«N эре»; bare «KRONE»→«крона» честно без цифры (прецедент r77/r80 bare-FRANC/DOLLAR/KORUNA); «2 KRONER»→«2 кроны»; «N KRONER» (N≥3)→«N крон» (включая памятные 100/200/500/1000/3000). En — faithful строчные формы источника («25 øre», «krone», «2 kroner», «N kroner»).

**Конвенции металлов:** стандартные через r77 base: Aluminum-Bronze→«алюминиевая бронза»; Bronze→«бронза»; Copper-Nickel→«медно-никелевый сплав (мельхиор)». Серебро/золото с снятым префиксом чистоты в ru («серебро»/«золото»), metal_en сохраняет чистоту источника («0.999 Silver»/«0.900 Gold») — конвенция r77/r82 (oz-strip).

**Результат билда:** `_r85_extract.py` + `_r85_build.py` (все asserts прошли; полная таблица 67 записей верифицирована визуально по сырым чанкам). New-file guard прошёл (denmark.json отсутствовал перед записью; урок r61 инвертирован). Файл `denmark.json`: issuer denmark / Дания / Denmark; **circulating=16, commemorative=51**; верхнеуровневая схема по прецеденту costa_rica.json. Re-parse OK. Памятная без темы: KM#929 (500 KRONER, 0.999 Silver) — только драгметалл, без Subject → ключ series отсутствует (прецедент r41); записей с темой 50; mints=26; notes=37.

**Гейты:**
- Coverage recount: **15337/21350 = 71%**, integrity 0, **112 стран**.
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF=0 (первый скан поймал литеральные глифы U+00C0/U+00BF в unstructured_notes при цитировании артефактов — переписано описанием по кодпоинтам, файл перегенерирован; второй скан чист), empty required fields=0, dupes=0, key-order drift=0.
- Bin-копии: оба refs dirs обновлены 111→112 файлов (xaml-smoke bin + app win-x64 bin).
- xaml-smoke: `ReferenceWindow OK countries=112 entries=21350 errors=0 en: nominal=15651 (+67) series=8710 (+50 = 51 памятных с темой − KM#929) metal=14797 (+67)`, exit=0 (бэкенд run.py 127.0.0.1:8300 жив, PID 19056). Дельты точны по расчёту.

**Бэклог (обновлён):** после Дании в порядке обхода — **DJIBOUTI** (L65423), DOMINICAN REPUBLIC (L65523), EAST CARIBBEAN STATES (L65591), ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.

## Completed This Round (round 84)

### ✅ Round 84: CZECH REPUBLIC (new-country build czech_republic.json, +125 записей) → **15270/21283 (71%)**, 111 стран, integrity 0

**Открытие:** обход раундов 60–83 — алфавитный/страничный по странам «B/C» (... → Croatia → Cuba → Cyprus). Следующая секция SCOWC после Кипра — **CZECH REPUBLIC**. czech_republic.json НЕ существовал (урок r61 проверен до билда: `*zech*.json` среди справочников → пусто; есть отдельный slovakia.json) → new-country build по шаблону _r80_build.py/costa_rica.json.

**Секция CZECH REPUBLIC:** L63062–L64498 (printed pages ~467–474), START = интро «The Czech Republic was formerly united with Slovakia as...» (L63062, idx 63061), END = интро Дании «The Kingdom of Denmark» (L64499, idx 64498). Срез lines[63061:64498] = 1437 строк; после NOISE_RE-фильтра — 1411. Структура: MINT MARKS → MONETARY SYSTEM («1 Koruna = 100 Haleru») → REPUBLIC → STANDARD COINAGE (оборотный блок) → памятные монеты БЕЗ отдельного заголовка COMMEMORATIVE → MINT SETS → PROOF SETS (PS16/PS17 — инертны для regex, не извлекаются). **125 чанков KM#.**

**Инвентарь чанков (denom/metal Counters):**
- Деномы: 10 HALERU ×1, 20 HALERU ×1, 50 HALERU ×2, KORUNA ×1, 2 KORUNY ×1, 5/10/20/50 KORUN ×1 каждый, 200 KORUN ×73, 500 KORUN ×6, 2000 KORUN ×10, 2500 KORUN ×11, 5000 KORUN ×13, 10000 KORUN ×2 (сумма 125).
- Металлы: Aluminum ×4, Nickel Plated Steel ×3, Copper Plated Steel ×1, Brass Plated Steel ×1, Bi-Metallic Brass/Copper ×1 (= 10 оборотных), 0.900 Silver ×47, 0.925 Silver ×32, 0.9999 Gold ×16, 0.999 Gold ×19, Bi-Metallic Au/Ag ×1 (= 115 памятных).
- Годы: min=2001 max=2016, пустых нет; внедиапазонные годы (1989–2000) встречаются только в тексте Notes, не в date-lines — ничего не потеряно cap'ом 2001–2018.

**Решение по классификации (ВАЖНО — отличается от r82):** правило r82 `len(years) >= 2 → circ` здесь НЕ работает: **KM#3.1 50 HALERU — оборотная монета с ОДНИМ годом (2001)** и была бы ошибочно отнесена к памятным по правилу years. Применено **правило r80** (precious | Subject | Series → comm): базовые металлы без Subject → circ, драгметалл/Subject → comm. Результат — чистый сплит **circ=10 / comm=115**. Позиционный cross-check: первые 10 чанков = блок STANDARD COINAGE (KM#6, 2.3, 3.1, 3.2, 7, 9, 8, 4, 5, 1 — деномы ∈ {HALERU, KORUNA, KORUNY, KORUN}), все comm — драгметаллы; отдельного заголовка COMMEMORATIVE между STANDARD COINAGE и MINT SETS нет.

**Марки монетных дворов — ИСПРАВЛЕННОЕ утверждение (ВАЖНО):** утверждение чекпоинта «все 110 существующих reference-файлов используют mints: []» было **НЕВЕРНЫМ**. Python-скан нашёл **12 файлов с непустыми mints**: russia 729, ukraine 564, usa 254, sssr 78, germany 33, poland 16, bulgaria 14, belgium 8, costa_rica 4, sanmarino 24, vatican 23, spain 1. Прецедент r80/usa «Name (letter)» легитимен и согласован. Решение: легенда MINT MARKS перечисляет шесть марок ((c) castle=Hamburg, (cr) cross=British Royal Mint, (l) leaf=Royal Canadian, **(m) crowned b or CM = Jablonec nad Nisou**, (mk) MK in circle=Kremnica, (o) broken circle=Vienna), но в секции встречается только «(m)» — все 190 маркеров. Маркер присутствует во всех date-lines 10 оборотных монет и у KM#59/KM#70/KM#85 (памятные: proof-строка KM#59, circulation-строка KM#70, обе строки KM#85) → **mints заполнены у 13 записей**: «Jablonec nad Nisou (m)»; остальные 112 — mints=[].

**Структура date-line:** оборотные — по 2 строки на год («YYYY (m) <тираж> — — — <цены>» circulation + proof, со склеенными dash-вариантами); памятные — ND-формат («ND(2002)», «ND-2002») или обычный год, как правило dl=2 → notes='' (многострочная конвенция тиража, согласовано с r81/r82). Единственные dl=1: KM#93 («Тираж 9 584 шт.») и KM#76 («Тираж 8 117 шт.») — числовой тираж в третьей группе tuple date-line (индексная конвенция r80). ND-aware YEAR_RE корректно захватывает годы.

**Аномалии Subject (политика):**
- Легитимные чешские диакритики сохранены verbatim: KM#72 «Prokop Diviš» (š), KM#93 «Novotná» (á), KM#108 «Löw» (ö), KM#129 «Lhoták» (á), KM#137 «Zlatá Koruna» (á), KM#156 «Václav Thám» (á), KM#161 «Königgrätz» (ö, ä).
- Легитимные U+2019-апострофы сохранены: KM#64 «Skiers' Union», KM#109 «Kepler's», KM#147 «Bat'a».
- Опечатки источника сохранены verbatim + задокументированы: KM#91 «Bratrska», KM#94 «Satelite», KM#153/155 «Annviversary», KM#163 «Natioanl», KM#164/165 «Cech Republic», KM#158 «Mariansky» (потеря диакритики), KM#150 «Jizersky», KM#151 «Karvina» + «Re- enforced» и KM#63 «Tabor- Bechyne» — артефакты переноса строки.
- **Mojibake репарирован с независимой верификацией:** KM#152 Subject «ýeské BudČjovice» (повреждённые U+00FD/U+010C) → «České Budějovice» — верифицировано cs.wikipedia «České Budějovice»: город основан Přemysl Otakar II в 1265 году, немецкое имя Budweis; 750-летие = 1265+750 = 2015 = год монеты KM#152. Повреждённые символы ý→Č, Č→ě; é легитимен.
- **KM#157** Subject «Žćákovský Bridge» (повреждён U+0107): конкретное имя моста неверифицируемо через доступные источники (websearch 403, DuckDuckGo CAPTCHA, Bing — нерелевантные результаты по чешскому запросу, Startpage Anubis JS-блок) → тема снижена до верифицируемого префикса серии «Bridges of the Czech Republic», конкретное имя отброшено как garbage (прецедент: discard unvalidated data). KM#158 той же серии сохранён verbatim («Bridges of the Czech Republic - Mariansky bridge»).
- Лигатурные артефакты (U+00C0/U+00BF) встречаются в источнике только в описаниях Obv/Rev (напр. KM#70, KM#159), которые не извлекаются в поля; поля subject/series/denom/metal чисты (leaks = 0).

**Конвенции номиналов (tiebreaker ru.wikipedia «Чешская крона», получен — не Numista):** таблица монет даёт формы — «10/20/50 геллеров», «1 крона», «2 кроны», «5/10/20/50 крон»; субединица — «геллер» (чеш. haléř, 1/100 кроны). Итоговые ru-конвенции: «N HALERU»→«N геллеров» (род. мн.); bare «KORUNA»→«крона» честно без цифры (прецедент r77/r80 bare-FRANC/DOLLAR; альтернатива таблицы «1 крона» отклонена в пользу faithful); «2 KORUNY»→«2 кроны» (род. ед.); «N KORUN»→«N крон» (род. мн., включая памятные 200/500/2000/2500/5000/10000). En — faithful строчные формы источника («10 haleru», «koruna», «2 koruny», «N korun»).

**Конвенции металлов:** стандартные через r77 base: Aluminum→«алюминий»; Nickel Plated Steel→«никелированная сталь»; Copper Plated Steel→«сталь, плакированная медью»; Brass Plated Steel→«латунированная сталь»; серебро/золото с снятым префиксом чистоты (metal_en сохраняет чистоту источника). Би-металл KM#1 (50 KORUN, Brass Plated Steel center in Copper Plated Steel ring) → кастомный ru-handler «биметалл: латунированная сталь в центре, сталь, плакированная медью в кольце» (прецедент botswana/brazil/azerbaijan — полные термины plated-steel; bi-metal ветка r77 теряет plated-steel через part_ru). KM#76 (2500 KORUN, Bi-Metallic .9999 Gold 7.776g center in .999 Silver 23.328g ring): граммы сняты по прецеденту r82 oz-strip → «биметалл: золото в центре, серебро в кольце» (чистоты опущены по прецеденту alderney); metal_en = «Bi-Metallic .9999 Gold center in .999 Silver ring».

**Результат билда:** `_r84_extract.py` + `_r84_build.py` (dry-run preview → все asserts прошли → DO_WRITE=True). New-file guard прошёл (czech_republic.json отсутствовал перед записью; урок r61 инвертирован). Файл `czech_republic.json`: issuer czech_republic / Чешская Республика / Czech Republic; **circulating=10, commemorative=115**; верхнеуровневая схема по прецеденту costa_rica.json (sources list со строкой SCOWC, catalog_number_structure='', unstructured_notes с описанием секции/правила классификации/марок дворов/аномалий/инертности MINT+PROOF SETS). Re-parse OK. Памятные без темы: KM#75 (0.9999 Gold) и KM#77 (0.900 Silver) — только драгметалл, без Subject → ключ series отсутствует (прецедент r41); записей с темой 113.

**Гейты:**
- Coverage recount: **15270/21283 = 71%**, integrity 0, **111 стран**. Первый прогон пометил подстроку «numista» в unstructured_notes (слово использовано в фразе «не Numista») — формулировка убрана, файл перегенерирован; финальный скан чист.
- Валидация файла: numista=0, CJK=0, Bengali=0, U+00C0/BF=0 (self-inflicted leak: литеральные глифы написаны в NOTES при описании лигатурных артефактов — заменены описанием по кодпоинтам + полный guard сериализованных данных добавлен в билдер), empty required fields=0, dupes=0, key-order drift=0, minted entries=13.
- Bin-копии: оба refs dirs обновлены 110→111 файлов (xaml-smoke bin + app win-x64 bin).
- xaml-smoke: `ReferenceWindow OK countries=111 entries=21283 errors=0 en: nominal=15584 (+125) series=8660 (+113 = все записи с темой) metal=14730 (+125)`, exit=0 (бэкенд run.py 127.0.0.1:8300 жив, PID 19056). Дельты точны по расчёту.

**Бэклог (обновлён):** после Чехии в порядке обхода — **DENMARK** (L64499; файл есть? проверить источники при достижении), затем DJIBOUTI (L65423), DOMINICAN REPUBLIC (L65523), EAST CARIBBEAN STATES (L65591), ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770). SHAWNEE TRIBAL NATION (L174394) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема, решение pending). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 (mojibake) — document-only. Bosnia dual-file flag (reference + Commons-схема) — решение за пользователем, пересечений нет.



## Completed This Round (round 83)

### ✅ Round 83: CYPRUS (additive gap-fill существующего cyprus.json, +23 записи) → **15145/21158 (71%)**, 110 стран, integrity 0

**Открытие:** обход раундов 60–82 — алфавитный/страничный по странам «B/C» (Brunei → Bulgaria → ... → Croatia → Cuba). Следующая секция SCOWC после Кубы — **CYPRUS**. cyprus.json существует, но его данные = ДРУГИЕ источники: ru.wikipedia «Монеты евро Кипра» + OpenNumismat DB (14 записей: 8 euro-оборотных KM#78–85 в стиле «€0,01»...«€2,00», годы «2008—2018»; 6 памятных — KM#89/97/102 с тиражами + 3 без catalog_numbers: 2017 Пафос, 2020, 2022 Erasmus). → gap-fill по прецеденту r81 Croatia, НО с перекрытием (в r81 было нулевое): 11 рефов (KM#78–85, 89, 97, 102) уже в файле → пропущены как дубликаты, committed-данные не тронуты.

**Секция CYPRUS:** L62740–L63061 (printed pages ~463–466), START = «The island of Cyprus» (L62740), END = интро Чехии «The Czech Republic was formerly united with Slovakia as...» (L63062). Срез lines[62739:63061] = 322 строк; последняя строка — stray running-header «466 CZECH REPUBLIC» (L63061), инертен для всех regex. Сырой дамп секции полностью прочитан: `C:\Users\admin\AppData\Local\Temp\opencode\r83_cyprus_raw.txt`. Структура: MINT MARKS («no mint mark - Royal Mint, London, England» / «H - Birmingham, England») → REFORM COINAGE («100 Cents = 1 Pound») → EURO COINAGE / European Union Issues → MINT SETS (MS20–MS23, L63051–63058 — инертен: «KM#78-85» с KM# в середине строки, заголовок «KM# Date Mintage» без цифры после #, годы не в начале строк).

**34 чанка KM# (порядок каталога):** 53.3, 54.3, 55.3, 56.3, 62.2, 66, 96, 75, 75a, 76, 76a, 77, 77a, 86, 87, 78, 79, 80, 81, 82, 83, 84, 85, 89, 97, 102, 88, 94, 98, 99, 101, 103, 95, 100. Заголовок REFORM COINAGE — до всех чанков; EURO COINAGE (L62863) — после 15 чанков (до него: фунтовая эра).

**Перекрытие = 11 рефов** (78–85, 89, 97, 102) → пропускаем как дубликаты существующего файла; committed-данные НЕ трогаем (консервативный принцип). Расхождения задокументировать в unstructured_notes: KM#89 — SCOWC 980,000 vs существующие 965,000; KM#102 — SCOWC 336,000 vs существующие 350,000; KM#97 — совпадает (1,000,000); euro-оборотные годы SCOWC 2008–2014 vs существующее «2008—2018».

**Новые = 23 рефа:**
- **Оборотные (6, правило r82 ≥2 лет):** KM#53.3 CENT (Nickel-Brass, 2003/2004), KM#54.3 2 CENTS (2003/2004), KM#55.3 5 CENTS (2001/2004), KM#56.3 10 CENTS (2002/2004), KM#62.2 20 CENTS (2001/2004), KM#66 50 CENTS (Copper-Nickel, 7-sided, Subject «Abduction of Europa», 2002/2004) — оборотная с Subject-полем (прецедент Cuba KM#347; series сохранить честно).
- **Памятные фунтовые (9):** KM#96 POUND (2002, Rev «Butterfly on branch» — без Subject), KM#75/75a POUND (2004, Subject «Cyprus Joins the European Union»; 75a = 0.925 Silver), KM#76/76a POUND (2005, Rev Mediterranean Monk Seal — без Subject), KM#77/77a POUND (2006, Rev Akamas Centaurea flowers — без Subject), KM#86 POUND (2007, Subject «50th Anniversary Treaty of Rome»), KM#87 20 POUNDS (Gold, 2004).
- **Памятные euro (8):** KM#88/94/98/99/101/103 — 5 EURO, 0.925 Silver; KM#95 — 20 EURO, 0.900 Gold; KM#100 — 20 EURO, 0.916 Gold. Subjects: «Entry into Euro Zone» (88), «Republic of Cyprus, 50th Anniversary» (94/95), «Cyprian presidency of European Council» (98), «50th Anniversary - Central Bank of Cyprus» (99/100), «100 Birthday - Kostas Montis» (101), «Greek Mythology» (103). Итого Subject-полей среди новых = 12; без Subject — 5 памятных (96/76/76a/77/77a, темы только в Rev → series пусто по прецеденту r41).

**Независимая верификация (tiebreaker ru.wikipedia «Кипрский фунт», получен):** таблица монет серии 1983 сходится с SCOWC точь-в-точь: 1 цент — 2003, 2004; 2 цента — 2003, 2004; 5 центов — 2001, 2004; 10 центов — 2002, 2004; 20 центов (Зенон Китийский) — 2001, 2004; 50 центов — 2002, 2004, композиция по монете Мариона IV с похищением Европы Зевсом (= Subject KM#66 «Abduction of Europa»). Монетная система: «с 3 октября 1983 года фунт = 100 центов»; банкноты «1, 5, 10 и 20 фунтов». Это подтверждает классификацию всех 6 фунтовых монет как оборотных.

**Конвенции номиналов (ru по tiebreaker):** CENT→«цент», «2 CENTS»→«2 цента», «N CENTS» (5/10/20/50)→«N центов»; POUND→«фунт», «20 POUNDS»→«20 фунтов»; «5 EURO»→«5 евро», «20 EURO»→«20 евро» (евро несклоняемо). en — формы источника faithful строчными («cent», «N cents», «pound», «20 pounds», «5 euro», «20 euro»). Стиль существующего cyprus.json («€0,01») сохраняется для его записей; новые записи — в конвенции текущих раундов (прецедент r81 Croatia: сосуществование стилей в одном файле).

**Металлы — ВСЕ покрыты r77 base (проверено по _r77_drc_conv.py):** Nickel-Brass→«никелевая латунь» (строка 14 translate_metal_ru), Copper-Nickel→«медно-никелевый сплав (мельхиор)», 0.925 Silver→«серебро», Gold/0.900 Gold/0.916 Gold→«золото» (префикс чистости снимается строкой 61; metal_en сохраняет чистоту источника). Новых правил металлов НЕ нужно.

**Тиражи (механическое правило mintage_note_r82 + overrides):**
- 15 памятных с одиночной числовой строкой: 75→3,000; 75a→3,000; 76→4,000; 76a→4,000; 77→6,000; 77a→3,000; 87→1,500; 88→15,000; 94→5,000; 95→750; 98→8,000; 99→4,000; 100→1,000; 101→1,500; 103→4,000.
- Пустые: KM#96 (прочерк «2002 — PF63...»), KM#86 (дата-строка с артефактом U+00C0 в слове 'Prooflike' — текст после года ломает DATE_LINE_RE → dl=[]), все 6 оборотных.
- **Override KM#53.3/56.3 → notes=''**: аннотация 'Narrow figures' (с артефактом U+00BF) разрывает строку тиража 2004 года (12,000,000 / 7,000,000 не захвачены DATE_LINE_RE); механическое правило дало бы одиночную заметку от 2003 — вводящая в заблуждение; при полном захвате строки всё равно многострочные → '' по конвенции. Задокументировать в unstructured_notes.
- Годы: KM#53.3/56.3 — YEAR_RE захватывает оба года (2004 из «2004  Narrow») → классификация не страдает.

**Лигатурные артефакты дампа (только в описаниях Obv/Rev и одной дата-строке, НЕ извлекаются в поля):** описаны только кодпоинтами — буквальные символы намеренно не воспроизводятся (урок r81; конвенция отчёта round 81: кодпоинт + чистое восстановленное слово). U+00BF (разрушенная лигатура 'fi'): аннотация, разрывающая строку тиража 2004 г. у KM#53.3/56.3 ('figures'); Obv/Rev KM#81–84 ('modified'); Rev KM#89 ('figure'). Пары U+00C0/U+00BF (разрушенная лигатура 'fl'): Rev KM#96 ('Butterfly' — НЕ Subject-поле, репар не нужен, в отличие от Cuba KM#847); Rev KM#77/77a ('flowers'); дата-строка KM#86 ('Prooflike' — ломает DATE_LINE_RE → notes=''); Obv KM#78–80 (слово с разрушенной лигатурой, не реконструируется); Obv KM#102 ('flag'). Leak-assert билдера подтвердит ноль утечек в поля. Легитимный U+2019: «bull's head» (KM#55.3 Rev).

**MINT MARKS:** ключи «Royal Mint, London» / «H - Birmingham»; зонд-проверка выполнена: ноль буквенных маркеров в date-line tuples → mints=[] у всех 23 новых записей (assert прошёл).

**Механика билда (выполнена):** `_r83_extract.py` (секционная функция: START «The island of Cyprus» idx 62739, END «The Czech Republic» idx 63061; NOISE_RE для running-headers CYPRUS — оба варианта «464 CYPRUS»/«CYPRUS 465» + indd + PAGE; stray «466 CZECH REPUBLIC» не фильтруется, инертен; r80 STRICT_KM_RE; ND-aware YEAR_RE; DATE_LINE_RE с `\)?`) + `_r83_build.py` как **merge в существующий cyprus.json** по шаблону _r81_build.py: загрузка файла, deep-equality guard существующих 14 записей до/после записи, circulating 8→14, commemorative 6→23, sources += строка SCOWC (существующие 3 источника сохранены как префикс), unstructured_notes += описание секции (существующий текст — префикс), catalog_number_structure остаётся ''. **Все asserts прошли:** 34 чанков, точный ref-order (34 рефов в порядке каталога), denom Counter (10 различимых среди новых) / metal Counter (6 различимых, сумма 23), точный dict Subject (12), Series={}, классификация новых 6/17 (r82 rule len(years)>=2 → circ) + позиционный cross-check с заголовками (REFORM COINAGE pos=683 до чанка 0 pos=720; EURO COINAGE pos=4326 между чанком 15 KM#87 pos=4106 и чанком 16 KM#78 pos=4363), override KM#53.3/56.3 notes='', mints=[] (ноль буквенных маркеров в date-lines — зонд подтвердил NONE), key-order, dupes=0 (включая коллизии с существующими рефами — added-vs-existing NONE), ligature leaks=0 (U+00C0/U+00BF в полях NONE), empty required fields=0 → запись; re-parse OK. Corruption-скан unstructured_notes перед записью: CJK/Bengali/U+00C0/U+00BF = 0.

**Результат раунда:**
- **Файл:** `cyprus.json` — circulating 8→14 (8 euro KM#78–85 + 6 фунтовых центов), commemorative 6→23 (6 существующих + 17 новых: 9 фунтовых эпохи реформы + 8 евро). Копии в bin-справочники обновлены (обе директории 110 файлов — файл существующий, счётчик не изменился).
- **Независимая верификация (vs git HEAD):** существующие 8 circ + 6 comm deep-equality UNCHANGED; top-level key order сохранён; sources = прежние 3 + SCOWC; added refs (23) без коллизий с существующими и без дублей; corruption-скан всего файла: CJK=0, Bengali=0, U+00C0/BF=0, numista=False; легитимная пунктуация €×9 (существующие euro-записи) + U+2019×1 («bull's head» в notes).
- **Покрытие:** 15122/21135 (после ночных изменений) → **+23 записи = 15145/21158 (71%)**, 110 стран, integrity 0 (`_coverage.py`). Знаменатель включает ночные image-only записи без catalog_numbers (+5327) — см. секцию «Overnight changes»; числитель — только KM#-записи справочника.
- **xaml-smoke:** `ReferenceWindow OK countries=110 entries=21158 errors=0` (en-поля: nominal=15459 **+23**, series=8547 **+12** = все 12 записей с темой incl. KM#66, metal=14605 **+23**), exit=0 (бэкенд run.py 127.0.0.1:8300 был поднят ранее, PID 24220). Дельты точны по расчёту.
- **Расхождения тиражей с существующими записями (задокументированы в unstructured_notes, committed-данные не тронуты):** KM#89 — SCOWC 980 000 против существующих 965 000; KM#102 — SCOWC 336 000 против существующих 350 000; KM#97 — совпадает (1 000 000); годы евро-оборотных SCOWC 2008–2014 против существующего «2008—2018».

**Бэклог (обновлён):** после Кипра в порядке обхода — **CZECH REPUBLIC** (L63062, файла нет → new-country build), затем DENMARK (L64499), DJIBOUTI (L65423), DOMINICAN REPUBLIC (L65523), EAST CARIBBEAN STATES (L65591), ECUADOR (L65997), EGYPT (L66135), EQUATORIAL GUINEA (L66770); ESTONIA/FIJI/FINLAND/FRANCE/GABON/GAMBIA/GERMANY/GREECE/GREAT BRITAIN/GUERNSEY уже имеют файлы (проверить источники при достижении — возможен gap-fill). SHAWNEE TRIBAL NATION (L174394, printed p1234) — позже по обходу, племенная политика r80. Belgium SCOWC-секция + Armenian bullion spillover — отложены (Commons-схема). Latvia 4 / Armenia 3 commem gaps; Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) — document-only.


## Completed This Round (round 82)

### ✅ Round 82: CUBA (new-file build cuba.json, +179 записей) → **15122/15808 (95%)**, 105 стран, integrity 0

**Открытие:** следующая в порядке страниц SCOWC после Croatia — CUBA (интро «The Republic of Cuba» L61610). cuba.json НЕ существует (проверено до билда: единственное совпадение «*uba*» среди справочников — aruba.json; урок r61) → new-country build по шаблону costa_rica.json.

**Секция CUBA:** L61610–L62739 (printed pages ~455–463), END = интро Кипра «The island of Cyprus» (L62740 — НЕ «The Republic of Cyprus»; граница разрешена чтением сырого текста). Структура каталога — три блока: заголовок DECIMAL COINAGE (позиция 436 в отфильтрованном тексте; 0 чанков до) → 5 оборотных (KM#33.3/34/35.1/35.2 — CENTAVO, алюминий; KM#347 — PESO, латунированная сталь); блок памятных без заголовка = 167 однолеток; заголовок PESO CONVERTIBLE SERIES (позиция 32732; 172 чанка до) → 7 оборотных (KM#729/733 — CENTAVO, KM#575.2–579.2). **179 чанков KM#.**

**Правило классификации r82 (зафиксировано):** `len(years) >= 2 → circ`, иначе comm. Проверено: два независимых сигнала согласны — 12 многолетних монет точь-в-точь те, что в двух блочных секциях с заголовками; все 167 памятных однолетние. Позиционный cross-check в билдере (заголовки DECIMAL/CONVERTIBLE + первый/последний чанк).

**Ключевые находки раунда:**
- **KM#347** — оборотная монета с Subject-полем в источнике («Jose Marti», 6 date-lines, стандартные ценовые колонки VF/XF/MS) → отнесена к оборотным, series сохранён честно (задокументировано в unstructured_notes).
- **Двусмысленность KM#346a**: 3 песо, никелированная сталь, единственный год 2002, стандартные ценовые колонки «2.50 5.00 7.00» + Note «Shield varieties exist» — позиционно внутри блока памятных → отнесена к памятным по зафиксированному правилу; ru.wikipedia «Кубинское песо» подтверждает номинал 3 песо среди оборотных монет — двусмысленность задокументирована.
- **Репар KM#847**: Subject с U+00C0 (разрушенная лигатура fl + пробел-артефакт) → «Butterfly» (единственное occurrence, явная карта репаров; прецедент STATUS L1211 KM#8). Буквальные артефакты не воспроизводятся ни в данных, ни в этом отчёте.
- **Proof/patina-строки без числового тиража**: KM#828 («2001 proof — PF65 45.00»), KM#907 («2009 Antique patina 2,009...»), KM#924 («2005 Proof —————10.00») — DATE_LINE_RE не матчит (нечисловая колонка тиража) → notes='', годы захвачены YEAR_RE.
- **Двойные строки дат**: KM#764 (прочерк + proof 3,000), KM#804 (прочерк + proof 1,000) → notes='' по конвенции mintage_note.
- **Склеенные dash-строки** («————15.00—») в multicolor-серии фауны/флоры KM#829–833/869/871a → токен «—» → notes=''.
- **Блок MINT SETS** (MS3, L62737–62739) внутри секции, но инертен для всех трёх regex («KM# Date Mintage» — нет цифры после #; «MS3 2001 (3) — KM#831-833» — KM# в середине строки и год не в начале строки). Доказательство инертности: date_lines KM#579.2 == ровно 3.
- **MINT MARK**: «Key - Havana, 1977-» (L61617); ноль буквенных маркеров во всех date-line tuples → mints=[] у всех 179 записей (assert).
- **Опечатки источника сохранены verbatim**: Boliver (KM#846), Fauma (KM#877), Wold Cup (KM#922), Garabaldi (KM#896), Hawk Pilgrin (KM#859), Oso Pards (KM#863), Mao Tse Tung (KM#855), Ship- San Hermene (KM#903). Легитимная юникод-пунктуация сохранена: U+2019 (KM#765/789/811–813), U+201C/U+201D (KM#953 «Ernesto "Che" Guevara»).
- **Памятные записи без Subject-поля** (38 записей — темы только в описаниях Obv/Rev или легендах Rev) → series пуст по прецеденту r41; темы задокументированы в unstructured_notes.

**Конвенции (новые правила r82):**
- **PESO/CENTAVO ru:** по tiebreaker ru.wikipedia «Кубинское песо» (не Numista): песо и сентаво несклоняемы в русском — формы источника: «3 песо» (подпись к фото), «монеты в 1, 5, 10, 25 и 50 сентаво, а также 1 песо», «медно-никелевые монеты в 3 песо». Итог: bare PESO→«песо», «N PESOS»→«N песо», bare CENTAVO→«центаво», «N CENTAVOS»→«N сентаво».
- **PESO/CENTAVO en:** формы самого SCOWC faithful («peso», «N pesos», «centavo», «N centavos»).
- **Металлы:** все 11 различимых металлов покрыты существующими правилами r77 (Copper Plated Steel→«сталь, плакированная медью», Copper-Nickel→«медно-никелевый сплав (мельхиор)» и т.д.) — новых правил не нужно; metal_en сохраняет чистоту источника.
- **notes (тираж):** конвенция mintage_note с 3-групповым DATE_LINE_RE (индекс [2] — собственная функция r82, не 2-групповая версия r77): 57 памятных с одиночной числовой строкой дат → «Тираж N шт.»; у оборотных KM#34/35.1 тиражи существуют в источнике, но многострочные → notes='' по конвенции.
- **years:** format_years r77 — списки через запятую для нецелых последовательностей (KM#33.3: 2001–2008, 2010, 2012–2014); одиночные годы у памятных.

**Механика билда:** new-file build по шаблону _r80_build.py (инверсия merge r81): верхнеуровневая схема по прецеденту costa_rica.json (sources list со строкой SCOWC, catalog_number_structure='', unstructured_notes с описанием структуры/правила классификации/решения KM#347/двусмысленности KM#346a/proof-строк/тем без Subject/инертности MINT SETS/ключа MINT MARK Havana/монетной системы «100 Centavos = 1 Peso»/SECOND REPUBLIC 1962–Present). **New-file guard:** assert отсутствия cuba.json перед записью (инверсия урока r61).

**Manual validation:** зонды (_r82_probe.py/_r82_probe2.py/_r82_probe3.py: границы региона, полный дамп 179 чанков с ND-aware годами, сырые дампы аномалий KM#346a/828/907/924/764/804/871a/954/954a/951/869/829/347/33.3, скан Est.=0, позиции заголовков), tiebreaker ru.wikipedia «Кубинское песо» (формы номиналов + подтверждение оборотных конвертируемых песо). Билдер (_r82_build.py): asserts на counts (179), точный ref-set (179 рефов в порядке каталога — потерянный при транскрипции KM#746 пойман сверкой и восстановлен), denom Counter (13 различимых) / metal Counter (11 различимых, сумма 179), точный dict Subject (130, incl. репарированный KM#847), классификация (12/167) + позиционный cross-check с заголовками, date_lines KM#579.2==3 (доказательство инертности MINT SETS), маркеры дворов=0, spot-checks номиналов ru/en («3 песо»/«3 pesos», «5 сентаво»/«5 centavos», bare «песо»/«peso»), металлов (11 различимых), лет (список KM#33.3), тиражей (57 точных строк + пустые аномалии KM#764/804/828/907/924), key-order, dupes=0, ligature leaks U+00C0/U+00BF=0, empty required fields=0 → запись; re-parse.

**Файл:** `cuba.json` — circulating 12, commemorative 167 (итого 179 записей). Копии в bin-справочники обновлены (обе директории 104→105 файлов — новый файл).

**Покрытие:** 14943/15629 (95%, 104 стран после r81) → **+179 записей = 15122/15808 (95%)**, 105 стран, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, canada 96%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=105 entries=15808 errors=0` (en-поля: nominal=15436 **+179**, series=8535 **+130** = все записи с темой, incl. KM#347, metal=14582 **+179**), exit=0. Дельты точны по расчёту. Corruption-скан cuba.json: CJK/Bengali/U+00C0/U+00BF = NONE; U+2019/U+201C/U+201D — легитимная пунктуация.

### App-валидация / Crawler
- `_coverage.py`: **15122/15808 = 95%**, integrity issues: 0 (все 105 JSON парсятся; numista отсутствует — слово убрано из unstructured_notes после первого прогона, чекер помечает любое вхождение). Cuba 179/179 записей с catalog_numbers.
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **SHAWNEE TRIBAL NATION** (L174394, printed p1234, оглавление L665): следующий кандидат в порядке страниц SCOWC — захватить по племенной политике r80 (не-страновая сущность = отдельный файл).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 81)

### ✅ Round 81: CROATIA (additive-fill существующего croatia.json, +51 записей) → **14943/15629 (95%)**, 104 стран, integrity 0

**Открытие:** следующая в порядке страниц SCOWC после Poarch Creek Indians — CROATIA (интро «The Republic of Croatia» L60895). croatia.json УЖЕ существует (урок r61 проверен до билда) → gap-fill анализ, НЕ new-file build. Но содержимое файла = ДРУГИЕ данные: 8 записей евро (€0,01–€2,00, годы 2023—2024, источник ru.wikipedia «Монеты евро Хорватии», catalog_numbers пустые). Секция SCOWC = монеты эпохи куны (LIPA/KUNA, 2001–2016) → **нулевое пересечение** каталожных номеров и номиналов → чистое additive-дополнение (прецедент r79 Cook Islands).

**Секция CROATIA:** L60895–L61609 (printed pages ~451–454), END = интро «The Republic of Cuba» (L61610). Под-секция REFORM COINAGE с monetary-system строкой «May 30, 1994 - 1000 Dinara = 1 Kuna; 100 Lipa = 1 Kuna» и правилом легенд: хорватская в нечётные годы, латинская в чётные (отсюда пары KM# нечётных/чётных лет: KM#3/KM#12 — 1 липа, KM#4/KM#14 — 2 липы, KM#5/KM#15 — 5 лип, KM#6/KM#16 — 10 лип, KM#7/KM#17 — 20 лип, KM#8/KM#19 — 50 лип, KM#9.1/KM#20.2 — куна, KM#10/KM#21 — 2 куны, KM#11/KM#23 — 5 кун). **51 чанк KM#: 18 оборотных + 33 памятных.**

**Состав:** оборотные (базовые металлы, без Subject/Series): алюминий ×4 (1/2 липы), латунированная сталь ×4, никелированная сталь ×4, медно-никель-цинковый сплав ×6. Памятные: золото 0.999 ×5 (10/20 кун), золото 0.986 ×4 (1000 кун), серебро 0.925 ×15 (100/150/200 кун), биметалл 25 кун ×7 (Subject-темы: признание, ЕВРО-видение, вступление в ЕС, юбилеи независимости/ООН), CNZ-памятные KM#79/104 (10-я/20-я годовщина национальной валюты). Классификация r80: precious|Subject|Series → comm (circ=18, comm=33 — assert).

**Ключевые находки раунда:**
- **Опечатка источника «2 KUNE»** (KM#10 L61247, KM#21 L61272): единственные 2 occurrences слова «KUNE» на весь дамп (210k строк); валюта — KUNA (37 occurrences в секции). Нормализовано к KUNA с НЕЗАВИСИМОЙ верификацией: ru.wikipedia «Хорватская куна» — монета 2 кун = тунец (TUNJ / THUNNUS THYNNUS), что сходится с реверсом KM#10/21 «Bluefin tuna» (в источнике — с лигатурным артефактом U+00BF в этом слове); монета 5 кун = бурый медведь (MRKI MEDVJED / URSUS ARCTOS) — точь-в-точь легенды KM#11/KM#23. Документировано в unstructured_notes.
- **ND-форматы дат:** три варианта в секции — «ND(2004)» (KM#79, без пробела), «ND (2004)» (KM#78, с пробелом), «ND-YYYY» (KM#66/83–87/94/105/106/107). r80 DATE_LINE_RE терял строки KM#78/79 ЦЕЛИКОМ (закрывающая скобка после года ломала паттерн). r81-фикс: optional `\)?` после года + ND-aware YEAR_RE. Итог: KM#79 = 2 строки дат (4 000 000 + 2 000), KM#78 = 2 строки (30 000 + прочерк) → notes='' по конвенции; годы захвачены верно.
- **Лигатурные артефакты дампа в секции** (кодпоинты U+00C0/U+00BF — разрушенные лигатуры в словах «flanked» (KM#79/104 Obv), «Bluefin tuna» (KM#10/21 Rev), «figure» (KM#92 Obv)): только в описаниях Obv/Rev, которые не извлекаются в поля; leak-assert билдера подтвердил ноль утечек в committed-данные; буквальные символы намеренно не воспроизводятся ни в данных, ни в этом отчёте.
- **MINT SETS / PROOF SETS таблицы** (L61575–61609: MS2, PS36–PS47) — инертны для STRICT_KM_RE и DATE_LINE_RE (строки начинаются с MS/PS/«—»; «(9)» — цифры, не буквы маркеров двора; «KM# Date Mintage» без цифры после #). Не захватываются как записи — прецеденты r47/r51/r74. Задокументировано в unstructured_notes.
- **Маркеры монетных дворов:** скан секции — НОЛЬ маркеров вида «(буква)» в date-lines → mints=[] у всех 51 записей (assert).
- **Issuer-поле KM#87** («Croatian National Bank») не извлекается в запись — прецедент r80 (Poarch Creek «Panda America» только в unstructured_notes).

**Конвенции (новые правила r81):**
- **KUNA/LIPA ru:** по tiebreaker ru.wikipedia «Хорватская куна» (не Numista): таблица монет «1 липа», «2 липы», «5/10/20/50 лип», «1 куна», «2 куны», «5 кун»; текст «1, 2 и 5 кун», «25 кун», «100, 150 и 200 кун», «1000 кун». Итог: bare LIPA→«липа», bare KUNA→«куна» (честно без цифры — прецедент r80 bare-DOLLAR); «2 LIPE»→«2 липы»; «N LIPA»→«N лип»; «2 KUNE»→«2 куны» (нормализация опечатки); «N KUNA»→«N кун».
- **KUNA/LIPA en:** формы самого SCOWC faithful: «lipa», «kuna», «2 lipe» (каталог использует собственную форму множественного числа LIPE), «5 lipa», «N kuna»; «2 kune»→«2 kuna» (нормализация опечатки). Документировано в unstructured_notes.
- **Металлы:** r77 base без изменений — Aluminum→«алюминий», Brass Plated Steel→«латунированная сталь», Nickel Plated Steel→«никелированная сталь», Copper-Nickel-Zinc→«медно-никель-цинковый сплав», Bi-Metallic→«биметалл: латунь в центре, медно-никелевый сплав (мельхиор) в кольце», 0.925 Silver→«серебро», 0.986/0.999 Gold→«золото»; metal_en сохраняет чистоту источника («0.999 Gold», «Bi-Metallic Brass center in Copper-Nickel ring»).
- **notes (тираж):** конвенция mintage_note — только одиночная строка даты с числом. 28 памятных с тиражами (KM#94/100/95 «Тираж 5 000 шт.», KM#66 «Тираж 200 000 шт.» и т.д.); KM#78/79/98/101/104 (две строки дат) и все 18 оборотных → notes=''.
- **years:** format_years r77 — списки («2001, 2003, ..., 2017») для пар нечётных/чётных лет; одиночные годы для памятных (ND-aware).

**Merge-механика (урок r79):** билдер загружает существующий croatia.json, мутации in-place (порядок верхнеуровневых ключей сохранён), circulating = 8 euro + 18 новых, commemorative = 0 + 33; sources += строка SCOWC (ru.wikipedia-источник сохранён); unstructured_notes += описание секции (существующий текст сохранён как префикс). catalog_number_structure остаётся '' (прецедент costa_rica.json с KM#-записями). **Round-trip guard:** deep-equality существующих 8 euro-записей до/после записи + re-parse после записи (assert passed).

**Manual validation:** зонды (_r81_probe.py/_r81_probe2.py: границы региона, all-caps-скан — «CIPKARSTVO U HRVATSKOJ» оказался ЛОЖНЫМ заголовком (часть легенды Rev KM#100), дамп всех 51 чанков с ND-aware годами), чтение сырого текста L60895–L61614 (все 51 монета визуально сверены: полные Subject, date-lines, ND-форматы), скан (_r81_scan.py: маркеры дворов=NONE, KUNE=2 occurrences, лигатуры=6 строк только в Obv/Rev, 13 ND-строк), tiebreaker ru.wikipedia «Хорватская куна» (формы + независимая верификация тунец/медведь). Билдер (_r81_build.py): asserts на counts (51), точный ref-set (51 refs incl. 9.1/20.2), denom/metal Counter, точный dict Subject (32) + Series (1), классификация (18/33), spot-checks номиналов ru/en (incl. нормализация «2 куны»/«2 kuna»), металлов, лет (ND-кейсы KM#78/79/66/94), тиражей (28 точных строк + 5 пустых), key-order, no dupes, ref-collision с существующими записями, ligature leaks=0, empty required fields=0, round-trip guard → write только после всех asserts; re-parse.

**Файл:** `croatia.json` — circulating 8→26, commemorative 0→33 (итого 59 записей). Копия в bin-справочники обновлена (104 файлов в xaml-smoke bin и app win-x64 bin — количество не изменилось, файл существующий).

**Покрытие:** 14892/15578 (95%, 102→104 стран после r80) → **+51 записей = 14943/15629 (95%)**, 104 стран, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=104 entries=15629 errors=0` (en-поля: nominal=15257 **+51**, series=8405 **+33** = все 33 памятные с темой, metal=14403 **+51**), exit=0. Дельты точны по расчёту. Corruption-скан croatia.json: CJK/Bengali/U+00C0/U+00BF = NONE; остаточные «×»/«€»/«'» — легитимные нотации.

### App-валидация / Crawler
- `_coverage.py`: **14943/15629 = 95%**, integrity issues: 0 (все 104 JSON парсятся; numista отсутствует). Croatia 59/59 записей с catalog_numbers у новых 51; существующие 8 euro-записей без KM# (document-only, не тронуты).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CUBA** (интро L61610): следующий кандидат в порядке страниц SCOWC. Проверить существование cuba.json до билда (урок r61/r79) — new-file build или gap-fill.
- **SHAWNEE TRIBAL NATION** (L174394, printed p1234, оглавление L665): вторая племенная секция SCOWC — захватить в своём раунде по политике r80.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 80)

### ✅ Round 80: COSTA RICA + POARCH CREEK INDIANS (2 новых файла, +26 записей) → **14892/15578 (95%)**, 104 стран, integrity 0

**Открытие:** следующая в порядке страниц SCOWC после Cook Islands — COSTA RICA (интро «The Republic of Costa Rica» L60629). costa_rica.json НЕ существует (Test-Path + git ls-files *costa*/*rica* до билда, урок r61) → новая страна. Но между Costa Rica и Croatia (интро L60895) находится **племенная секция «POARCH CREEK INDIANS / SOVEREIGN NATION»** (L60777–L60894, printed pages ~449–450): 13 монет с легендой «CREEK NATION OF INDIANS», собственная нумерация KM# (не каталог США).

**Решение по племенной секции:** capture как отдельный файл. Обоснование: (а) прецеденты не-страновых сущностей в справочнике — abbasid_caliphate.json, almoravid_dynasty.json (исторические державы), abkhazia.json (де-факто), alderney.json, niue.json, sahara.json; (б) оглавление SCOWC (L665) подтверждает системность: «Shawnee Tribal Nation ... 1234» — вторая племенная секция есть в каталоге (L174394 «SHAWNEE TRIBAL NATION / SOVEREIGN NATION», printed p1234 — бэклог своего раунда); (в) директива «разбери каждую страницу каждого каталога» — пропуск стр. 449–450 оставил бы страницы неразобранными.

**COSTA RICA** (`costa_rica.json`, новая страна): секция L60629–L60776 (printed ~447–448), под-секция REFORM COINAGE («1920, 100 Centimos = 1 Colon» — monetary-system строка). **13 оборотных монет** KM# (5/10/25/50/100/500 COLONES, годы 2001–2016), все базовые металлы (латунь ×3, алюминий ×2, медно-алюминиево-никелевый сплав ×4, латунированная сталь ×4), без Subject/Series → circulating=13, commemorative=0. Issuer «Коста-Рика»/«Costa Rica».

**POARCH CREEK INDIANS** (`poarch_creek_indians.json`, суверенное племенное образование): секция L60777–L60894 (printed ~449–450), заголовки «POARCH CREEK INDIANS / SOVEREIGN NATION / MILLIED COINAGE». **13 памятных монет** — ВСЕ precious: DOLLAR ×7 (серебро 0.999, 2004–2007), 5 DOLLARS ×4 (золото 0.999), 10 DOLLARS ×1 (палладий 0.9995), 100 DOLLARS ×1 (золото 0.999) → circulating=0, commemorative=13. Темы (Subject → series, конвенция r77): Peace (KM#1, KM#4), 20th Anniversary of Recognition (KM#2, KM#5), Treaty for Autonomy, 20th Anniversary (KM#6) — 5 тематических. Issuer «Индейцы Поарч-Крик»/«Poarch Creek Indians» (транслитерация; устоявшегося русского эквивалента нет).

**Ключевые находки раунда:**
- **KM regex fix (r80):** паттерн r78 `[A-Z]?\d+(?:\.\d+)?[a-z]?` терял refs с буквой ПЕРЕД десятичной точкой («227a.2», «231.1a», «239.1a»). Исправленный паттерн `[A-Z]?\d+[a-z]?(\.\d+[a-z]?)?` перехватывает все 13 Costa Rica refs (зонд региона Costa Rica→Croatia: старый regex — 25 чанков, новый — 26; для секции Costa Rica критично: KM#227a.2 был бы потерян старым паттерном).
- **Племенные секции = часть каталога:** оглавление SCOWC перечисляет Shawnee Tribal Nation (стр. 1234); Poarch Creek (стр. 449) — обе с собственными KM#. Политика: отдельный файл на сущность (прецеденты исторических держав/де-факто образований уже в справочнике).
- **Garbled running-headers:** «CREEK NATION 449POARCH CREEK INDIANS» (L60694, внутри секции Costa Rica на printed p449) и «450 CREEK NATION POARCH CREEK INDIANS» (L60802) — bleed заголовков соседних секций при PDF-экстракции; отфильтрованы как noise (NOISE_RE r80). Контент страниц при этом явно Costa Rica / Poarch Creek.
- **Маркеры монетных дворов:** блок KEY TO MINT IDENTIFICATION (L60635–60665) маппит буквы на дворы; в date-lines Costa Rica встречается только «(a)» = Armant Metalurgica, Santiago, Chile. Захвачен в mints форматом «имя (буква)» по прецеденту usa.json («Филадельфия (P)»). Монеты с (a): KM#227a.2 (2001), KM#228.2 (2002), KM#229a (2001), KM#239.1 (2003).
- **DATE_LINE_RE r80:** расширен маркером монетного двора между годом и тиражом: `год [(буква)] тираж`. Проверял на edge-кейсах: «2007 ————35.0040.00» (склейка → прочерк), proof-строки «2004  10,000    PF63 45.00» (тираж захватывается), «Note: Fine letters» (без цифр — безопасно).

**Конвенции (новые правила r80):**
- **COLONES:** «N COLONES»→«N колонов»/«N colones». Tiebreaker ru.wikipedia «Коста-риканский колон» (не Numista): «монеты номиналом в 5, 10, 20, 25, 50, 100 и 500 колонов», «2000 колонов» → родительный падеж множественного числа «колонов» после числительных. Сингуляр «1 колон»/«1 colon» (в секции не встречается).
- **DOLLAR (bare):** Poarch Creek KM#1/2/7/8/10/11/13 имеют номинал «DOLLAR» без цифры в источнике → захвачено честно как «доллар»/«dollar» (прецедент r77 bare-FRANC → «франк»; не добавляем «1» — интерпретация, хотя очевидна). «N DOLLARS»→«N долларов»/«N dollars» (прецедент usa.json/cookislands: «5 долларов»).
- **Copper-Aluminum-Nickel:** ru «медно-алюминиево-никелевый сплав» — адъективная цепочка по прецеденту r77 copper-nickel-zinc → «медно-никель-цинковый сплав»; en сохраняет «Copper-Aluminum-Nickel». Базовый ru_metal r77 ошибся бы («алюминий» — первое совпадение слова) → правило добавлено ДО базовой функции.
- **metal_en сохраняет чистоту** (конвенция cookislands/r77/r78): «0.999 Silver», «0.999 Gold», «0.9995 Palladium»; ru strips → «серебро»/«золото»/«палладий».
- **notes (тираж):** конвенция mintage_note r77 — только одиночная строка даты с числом. Costa Rica: KM#227a.2 «Тираж 35 000 000 шт.», KM#228.2 «Тираж 15 000 000 шт.», KM#229b «Тираж 30 000 000 шт.», KM#231.1a «Тираж 15 000 000 шт.», **KM#239.2 «Тираж 100 шт.»** (аномально низкий тираж в источнике — faithful, отмечено в unstructured_notes). Poarch Creek: KM#9/12/14 «Тираж 2 500 шт.», KM#5/6 «Тираж 250 шт.»; proof-строки и прочерки → notes=''.
- **years:** format_years r77 — «2005, 2008, 2012» (список), «2006—2007» (непрерывный диапазон, KM#239.1a).
- **Варианты/перекрёстные ссылки не извлекаются в поля:** KM#228b «Note: Fine letters» (2005) / «Note: Bold letters» (2008); KM#229b «Note: Prev.#229a.1» — описаны в unstructured_notes (notes зарезервирован под тираж по конвенции).

**Manual validation:** зонды (_r80_probe.py/_r80_probe2.py: границы региона, сегментация Costa Rica/tribal, фикс regex 25→26 чанков в регионе), чтение сырого текста L60660–L60899 (все 26 монет визуально сверены), precedent-скан (_r80_precedent.py: issuer-naming не-страновых сущностей, dollar-конвенция usa.json), tiebreaker ru.wikipedia для «колонов». Билдер (_r80_build.py): asserts на counts (13+13), refs (точные множества CR_REFS/PC_REFS incl. 227a.2/231.1a/239.1a), denom/metal Counter (EXP_CR_DEN/EXP_CR_MET/EXP_PC_DEN/EXP_PC_MET), subjects (5 тем Poarch, 0 у Costa Rica), классификация (precious|Subject|Series→comm: CR circ=13/comm=0, PC circ=0/comm=13), spot-checks номиналов/mints/notes/металлов/key-order, no dupes, ligature leaks (U+00C0/U+00BF)=0, empty required fields=0, file-absence guard (r61 урок) → write только после всех asserts; re-parse обоих файлов.

**Файлы:** `costa_rica.json` (13 записей: 13 оборотных + 0 памятных), `poarch_creek_indians.json` (13 записей: 0 оборотных + 13 памятных). Копии в bin-справочники обновлены (по 104 файлов в xaml-smoke bin и app win-x64 bin); при реальной сборке копируются автоматически.

**Покрытие:** 14866/15552 (95%, 102 стран) → **+26 записей = 14892/15578 (95%), 104 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=104 entries=15578 errors=0` (en-поля: nominal=15206 **+26**, series=8372 **+5** = 5 тематических Poarch Creek монет, metal=14352 **+26**), exit=0. Дельты точны по расчёту (+2 страны). Corruption-скан обоих файлов: CJK/Bengali/U+00C0/U+00BF = NONE; остаточные «×» и смешанные токены — легитимные двуязычные нотации в unstructured_notes.

### App-валидация / Crawler
- `_coverage.py`: **14892/15578 = 95%**, integrity issues: 0 (все 104 JSON парсятся; numista отсутствует). Costa Rica 13/13, Poarch Creek 13/13 — все с catalog_numbers.
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CROATIA** (интро L60895): следующий кандидат в порядке страниц SCOWC. croatia.json УЖЕ существует (в references/) → **gap-fill анализ** (урок r79: сравнить SCOWC refs vs JSON refs, additive-fill при gap), НЕ new-file build.
- **SHAWNEE TRIBAL NATION** (L174394, printed p1234, оглавление L665): вторая племенная секция SCOWC — захватить в своём раунде по политике r80 (отдельный файл; имя issuer_ru — транслитерация «Шауни»/«племя Шауни», уточнить при билде).
- **KM#239.2 тираж 100**: аномалия источника (низкий тираж оборотной монеты) — захвачен faithful; при внешнем верифицированном источнике уточнить.
- **Блок KEY TO MINT IDENTIFICATION не извлекается в записи** — только маппинг букв, встречающихся в date-lines (сейчас лишь «(a)»).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 79)

### ✅ Round 79: COOK ISLANDS additive-fill (+6 в cookislands.json) → **14866/15552 (95%)**, 102 стран, integrity 0 — заполнение gap существующего файла (НЕ новый страна)

**Открытие (урок r61 сработал):** следующая в порядке страниц SCOWC после CONGO REPUBLIC (r78) — COOK ISLANDS. Но cookislands.json УЖЕ существует (SCOWC-schema, KM#, sources «стр. 395–448», построен в раннем раунде, уже учтён в 101 странах до r78). Проверил существование ДО билда: Test-Path cook_islands/cook/islands/cook_island = False (неверные имена), но git ls-files *cook*/*island* показал **cookislands.json** (без подчёркивания) → это НЕ new-file build, а заполнение gap существующего файла.

**Размер секции Cook Islands:** огромная — printed pages **395–448** (L54575 интро → L60629 интро Costa Rica), ~6000 строк, 54 running-headers. Под-секции: DECIMAL COINAGE (центы/доллары), BULLION COINAGE (L60548), MAUNDY MONEY (L60594), PROOF SETS (L60624, инертная). cookislands.json покрывает «стр. 395–448» — вся секция.

**Gap-анализ (сравнение refs):** SCOWC-секция = **946 KM# чанков** (уникальные refs, без дублей); cookislands.json = **940 записей** (circ=0, comm=940). Разница = точный gap из **6 монет**: MISSING=['449','450','451','452','729','730'], EXTRA=[]. Пропущены: (а) KM#449-452 = MAUNDY MONEY под-секция (PENNY, 2/3/4 PENCE, Subject: Maundy,ceremonial sterling pence); (б) KM#729/730 = 5 DOLLARS silver (Rev: Martin Luther King / Barack Obama, пара «Note: Fits together with KM#730/729»). Соседи KM#726-728/731-732 в JSON есть — пропущены именно 729/730 (специфический gap, не систематический).

**⚠️ Additive-fill (НЕ alter существующих данных):**
- Добавил 6 записей в commemorative (940→946). Существующие 940 записей НЕ изменены.
- **Round-trip guard:** пере-дамп json.dumps(data, indent=2, ensure_ascii=False)+'\n' побайтово совпадает с оригиналом (True) → форматирование существующих записей сохранено. Guard aborts без записи при mismatch.
- **Assert «existing 940 unchanged»:** после вставки каждая исходная запись сверена по dict-equality (по catalog_numbers) — все идентичны, changed=[].
- **git diff:** 68 insertions(+), **0 deletions** — чисто additive.
- **Re-investigate:** missing=0, extra=0 → секция Cook Islands полностью разобрана (946/946).

**Вставка (source-order сохранён):** cookislands.json в source-order (не сортировка; 66 inversions). KM#729/730 вставлены после KM#728 (перед KM#731, assert i731==i728+1); KM#449-452 (Maundy) добавлены в конец (MAUNDY MONEY следует за BULLION COINAGE в источнике — bullion-записи были последними в JSON).

**Конвенции (6 новых записей):**
- **PENNY/PENCE** (нет в cookislands.json; прецедент guernsey.json): «1 пенни»/«1 penny» (KM#449), «2 пенса»/«2 pence» (KM#450), «3 пенса»/«3 pence» (KM#451), «4 пенса»/«4 pence» (KM#452).
- **DOLLARS** (cookislands конвенция): KM#729/730 «5 долларов»/«5 dollars».
- **metal_en сохраняет чистоту** (конвенция cookislands.json: «0.999 Silver» ×509 и т.д.; ru strips → «серебро») — совпадает с r77/r78. Все 6 монет: metal=«серебро», metal_en=«0.999 Silver».
- **series:** Maundy KM#449-452 имеют Subject: Maundy → series=«Maundy»/«Maundy» (конвенция cookislands захвата Subject в series, аналог KM#389 Moby Dick / KM#726 Imperial Eggs). KM#729/730 БЕЗ Subject/Series (Rev MLK/Obama + Note) → без series (аналог KM#732 Holy Trinity icon).
- **notes (тираж):** Maundy KM#449-452 — чистый тираж 5,000 → «Тираж 5 000 шт.» (date_lines=[('2002','5,000')]). KM#729/730 — date_line «2010 Antique finish 2,500» («Antique finish» прерывает парс года→тиража) → date_lines=[] → notes='' (консистентно с r78 Congo-Rep KM#73/74 «Antique patina» precedent; conservative skip uncertain mintage).
- **key order** совпадает с cookislands.json: nominal/nominal_en/[series/series_en]/years/mints/metal/metal_en/catalog_numbers/notes (assert на ключах новых записей).

**Manual validation:** зонд-сравнение (_r79_investigate.py: 946 SCOWC vs 940 JSON, missing/extra), анализ конвенций (_r79_analyze.py: ordering=source-order, denom/metal Counter, sample entries), conv-check (_r79_conv.py: metal_en purity ×509 «0.999 Silver», соседние записи KM#726-732/389/548, series/notes прецеденты), grep penny/pence (guernsey.json прецедент). Fill-скрипт (_r79_fill.py): round-trip guard + asserts (existing 940 unchanged по dict-equality, no dupes, spot-checks номиналов/series/notes/metal/key-order) → write только после всех asserts. Re-investigate: missing=0/extra=0.

**`cookislands.json`** (946 записей: 0 оборотных + 946 памятных; +6 к раунду 79). Issuer «Острова Кука»/«Cook Islands» (без изменений).

**Покрытие:** 14860/15546 (95%, 102 стран) → **+6 записей = 14866/15552 (95%), 102 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%. Cook Islands теперь 946/946 SCOWC = полностью покрыт.

**xaml-smoke:** `ReferenceWindow OK countries=102 entries=15552 errors=0` (en-поля: nominal=15180 **+6**, series=8367 **+4** = 4 Maundy монеты, metal=14326 **+6**), exit=0. Дельты точны по расчёту (+4 series_en = Maundy; +6 nominal/metal = все новые записи; страны без изменений — cookislands уже учтён). cookislands.json скопирован в bin-копии справочников (по 102 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14866/15552 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). cookislands 946 записей, все с catalog_numbers.
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **COSTA RICA** (интро L60629): следующий кандидат в порядке страниц SCOWC после Cook Islands. Проверить существование costa_rica.json до билда (урок r61) — возможное имя costa_rica.json/costarica.json.
- **Gap-fill политика (r79):** additive-fill пропущенных монет в существующие SCOWC-schema файлы допустим (round-trip guard + existing-unchanged asserts + git diff 0 deletions). Применять к другим странам при обнаружении gap (проверять через сравнение SCOWC refs vs JSON refs).
- **KM#729/730 notes=''**: тираж 2,500 присутствует в источнике (параллельно соседям KM#726-728 «Тираж 2 500 шт.»), но «Antique finish» прерывает чистый парс → не захвачен (conservative). При внешнем верифицированном источнике — уточнить.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». Пересмотреть при внешнем источнике.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 78)

### ✅ Round 78: CONGO REPUBLIC из SCOWC 2001-Date (text-layer, НЕ OCR) → **14860/15546 (95%)**, 102 стран, integrity 0 — новый файл congo_republic.json, 26 записи (0 оборотных + 26 памятных) — секция только памятных

**Выбор кандидата:** CONGO REPUBLIC — следующая секция каталога после CONGO, DEMOCRATIC REPUBLIC (раунд 77). Секция небольшая (26 монет), все precious commemorate.

**Новый файл (урок r61):** congo_republic.json НЕ существовал (проверено Test-Path для congo_republic/republic_of_congo/congo/congo_brazzaville: все отсутствуют; git ls-files *congo* = только dr_congo.json; git status `??` untracked) → чистый new-file build. Имя congo_republic.json отличает от dr_congo.json (ДРК).

**Границы:**
- **START** = интро «The Republic of the Congo (formerly the Peoples Republic» (L54395, уникальный startswith).
- **END** = интро Cook Islands «Cook Islands, a self-governing dependency of New» (L54575). Важно: внутри секции есть лживый running-header «COOK ISLANDS 395» (L54522) — заголовок NEXT-секции на странице Congo-Rep; границы ищутся по интро-фразе, НЕ по headers (headers unreliable подтверждено).
- NOISE_RE: indd-удвоенные строки + маркеры «===== PAGE N =====» (НОВЫЙ тип шума в r78) + running-header «CONGO REPUBLIC» в обе ориентации. Отфильтровано 5 noise-строк (2 indd + 2 PAGE-маркера + 1 header).
- Итог: **26 KM# чанков** (все unique refs), годы 2001–2012.

**Схема ссылок:** KM# (стандартная схема SCOWC). Дробные/суффиксные ref в этой секции отсутствуют (целые номера 47–120).

**⚠️ Классификация: circ=0, comm=26 (секция только памятных):**
- Все 26 монет precious (0.999 Silver ×15, Silver ×8, 0.999 Gold ×3) → все comm по правилу r47 (precious OR Subject OR Series). Оборотных (base-metal без темы) НЕТ.
- **Достоверно:** у Республики Конго нет оборотных монет в SCOWC 2001-Date — NOTE источника: «For earlier and related coinage see French Equatorial Africa and the Equatorial African States. For later coinage see Central African States». Оборотные COMMONS монет под отдельной записью Central African States (не эта секция). Пустой массив `circulating: []` — корректен и достоверен.

**⚠️ Фикс годов (r78) — line-start извлечение:**
- **Проблема:** KM#67 строка тиража «2002  Est. 2001» — region-wide YEAR_RE находил оба года → years=[2001,2002] (загрязнение). Реальный год выпуска = 2002 (Date-колонка); «2001» — часть пометки тиража «Est.».
- **Расследование конвенции «Est.»:** grep по каталогу — «Est. NNNN» = оценочный тираж (Est. 20000, Est. 2000 — числа тиража). Previous раунды (r1–r77) были safe случайно: «Est. 20000» (5 цифр) не матчится YEAR_RE ((?![0-9]) блокирует), «Est. 2000» фильтруется диапазоном [2001–2018]. Только KM#67 «Est. 2001» — год В диапазоне → единственное загрязнение.
- **Фикс:** LINE_START_YEAR_RE `^[ \t]*((?:19|20)\d{2})(?![0-9])` (MULTILINE) — год = первый токен строки тиража (Date-колонка), встраенные года в пометках тиража не матчатся. Тест на всех 26 чанках: идентичный результат для 25, исправлен KM#67 → [2002]. Единственный DIFF.
- KM#67 notes='' («Est.» = оценочный тираж, конвенция Колумбии KM#301 «Est. 20000» → notes='').

**⚠️ Захват тем (конвенция r77 применена в r78):**
- SCOWC помечает темы как «Subject:» (4 монеты: History of aviation KM#110, Thomas W. Lawson KM#112, African Wildlife KM#68, Konrad Duden KM#111) или «Series:» (1 монета: Endangered Wildlife KM#50).
- **Решение:** series = Subject или Series (приоритет Subject) — конвенция r77. Всего 5 тематических монет получают поле series. Контраст с r76 (comoros, 1 Series-монета пропущена ради консистентности): здесь применена ПОСЛЕДНЯЯ конвенция r77 (capture Subject-or-Series); KM#50 «Endangered Wildlife» — явная тема (аналог DRC Wild Life Protection), захват бесспорен.
- Остальные 21 монета без явных Subject/Series (описания в Obv/Rev, не извлекаются в series) → series отсутствует.

**Номиналы / металлы (конвенции — все покрыты, новых нет):**
- «N FRANCS» → ru «N франков» / en «N francs» (500/1000/1500; конвенция benin.json, франк-семья). Singular не встретился.
- Металлы: Silver→«серебро»; 0.999 Silver→«серебро» (чистота удаляется в ru, сохраняется в metal_en «0.999 Silver»); 0.999 Gold→«золото» (metal_en «0.999 Gold»). Все уже покрыты (r77 conv), новых переводов не потребовалось.
- Тиражи: только KM#75 имеет числовой тираж (2,000 → «Тираж 2 000 шт.»); остальные — dash/Est./пусто → notes=''.

**Лигатура-артефакты источника:** в Obv/Rev описаниях слова «Eiffel» (KM#67) и «Flying» (KM#116) искажены PDF-лигатурой (U+00C0). НЕ извлекаются в поля; leaks-check (U+00C0/U+00BF) чист. Сырые артефакты НЕ встраивались ни в JSON, ни в STATUS (описаны вербально) — committed-данные чисты от лигатур.

**Manual validation:** зонд (_r78_probe_congorep.py) + расследование (_r78_investigate.py: KM#67 repr, Est. конвенция grep, line-start тест на 26 чанках). Структурные asserts билдера: denom/metal Counters совпадают с зондом (3 denom / 3 metal типов); manual-якоря (KM#67 years=[2002] фикс + date_lines=[], KM#110 Silver+History of aviation, KM#50 Endangered Wildlife Series, KM#68/112/111 Subjects, KM#69 0.999 Gold+1500 FRANCS, KM#72 0.999 Silver без weight/mm); no empty metal/years; Subject=4/Series=1; circ=0/comm=26; themed=5; mintage-note (KM#75 «Тираж 2 000 шт.», KM#67/KM#110 ''); metal/denom spot-checks. U+00C0/U+00BF leaks=0; bad-empty=0; JSON re-parse OK.

**`congo_republic.json`** (26 записи: **0 оборотных + 26 памятных**). Тираж KM#75 в notes; mints=[]. issuer_ru «Республика Конго» / issuer_en «Republic of the Congo».

**Покрытие:** 14834/15520 (95%, 101 стран) → **+26 записи = 14860/15546 (95%), 102 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=102 entries=15546 errors=0` (en-поля: nominal=15174 **+26**, series=8363 **+5** = 5 тематических, metal=14320 **+26**), exit=0. Дельты точны по расчёту (+5 series_en = 5 тем; +26 nominal/metal = все записи; +1 страна). congo_republic.json скопирован в bin-копии справочников (по 102 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14860/15546 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). congo_republic 26/26 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **COOK ISLANDS** (интро L54575): следующий кандидат. Проверить существование cook_islands.json до билда (урок r61). Секция начинается сразу после KM#71 Congo-Rep.
- **line-start год-извлечение (r78):** более корректный подход против «Est. YYYY» загрязнения. Применён в r78; при необходимости ретроспективно проверяем раунды с Est. в диапазоне [2001–2018] (по grep — единичные случаи, например L3592 «2002 Est. 2002» в другой секции).
- **circ=0 допустим:** пустой массив circulating достоверен для секций без оборотных монет (Congo-Rep → Central African States). Smoke gate подтверждает errors=0.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». Пересмотреть при внешнем источнике.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 77)

### ✅ Round 77: CONGO (DR) из SCOWC 2001-Date (text-layer, НЕ OCR) → **14834/15520 (95%)**, 101 стран, integrity 0 — новый файл dr_congo.json, 162 записи (18 оборотных + 144 памятных) — КРУПНАЯ секция

**Выбор кандидата:** CONGO, DEMOCRATIC REPUBLIC (pdf p383–394, печатная 382–393) — следующая секция каталога после COMOROS (раунд 76). Крупнейшая секция с начала раундов (162 монет).

**Новый файл (урок r61):** dr_congo.json НЕ существовал (проверено git ls-files + Test-Path для dr_congo/congo/democratic_congo: все отсутствуют; git status `??` untracked) → чистый new-file build.

**Границы:**
- **START** = интро «The Democratic Republic of the Congo» (L53337, уникальный startswith).
- **END** = первый start-of-line «MINT SETS» (L54392) — отрезает инертные MINT/PROOF SETS таблицы (сводка MS2) И защищает годы KM#181b: строка «MS2 2004 (4)» содержит «2004», что при END=Congo-Rep интро загрязнило бы years KM#181b ([2005]→[2004,2005]). Урок r74. Проверено: KM#181b years=[2005] ✓.
- Congo-Rep интро «The Republic of the Congo (formerly» — на L54395 (жёсткая верхняя граница; END=MINT SETS внутри неё).
- NOISE_RE: indd-удвоенные строки + running-header «CONGO, DEMOCRATIC REPUBLIC» в обе ориентации («CONGO, DEMOCRATIC REPUBLIC 383» и «384 CONGO, DEMOCRATIC REPUBLIC»). Отфильтровано 21 noise-строк.
- Итог: **162 KM# чанков** (все unique refs), годы 2001–2017.

**Схема ссылок:** KM# (стандартная схема SCOWC); дробные/суффиксные ref сохранены: KM# 99.1, 99.2, 174a, 179a/b, 180a/b, 181a/b (STRICT_RE `[A-Z]?\d+(?:\.\d+)?[a-z]?`).

**⚠️ Классификация — РАСШИРЕННОЕ правило (задокументированное отклонение от r47):**
- **r47 (strict):** precious OR Subject → comm. Дало бы circ=44, comm=118.
- **EXTENDED (применено):** comm если precious ИЛИ Subject ИЛИ Series ИЛИ нестандартный материал (Acrylic/Wood/Iron novelty-медали). Дало circ=18, comm=144.
- **Обоснование:** разница = 26 монет: (а) 16 base-metal Series-only (Wild Life/Wildlife Protection KM#56-58/179-181 медно-никелевые 5 FRANCS; Automobiles KM#187-196 медно-никелевые 10 FRANCS) — тематические серии, не everyday coinage; (б) 10 unusual-material novelty (Acrylic медали ×8, Wood Maple KM#166, Iron KM#128 spoon) — точно не оборотные. STRICT поместил бы их в «circulating» (семантически неверно); EXTENDED корректен.
- **circ=18 верифицированы** (все everyday coinage реформы 1998 + простые франки): алюминиевые 25/50 CENTIMES (KM#75-78/79/80/83), нержавеющая сталь 50см (KM#123), латунные франки (KM#81/82), медно-никелевые франки (KM#174, 5-франковые KM#146/147/148/165/170/182/198).
- Решение additive/reversible для нового файла; задокументировано в unstructured_notes.

**⚠️ Захват Series (расширение конвенции series=Subject):**
- SCOWC помечает темы двумя способами: «Subject:» (37 монет — одиночные темы) и «Series:» (42 монеты — многосерийные темы: Airplanes ×14, Automobiles ×10, Wild Life Protection ×11, Wildlife Protection ×9).
- **Решение:** series = Subject или Series (приоритет Subject). Поле series получает 79 тематических значений.
- **Контраст с r76 (comoros):** там была 1 Series-монета (F.A.O.) → пропущена ради консистентности. Здесь 42 Series-монеты (26% секции) → захват оправдан (maximize-fill + faithful enrichment). Консистентность внутри файла; расширение задокументировано.
- Итого comm=144 = 65 без темы (precious только) + 79 тематических (Subject/Series).

**⚠️ Фиксы экстракции металлов (расследование аномалий):**
- **Проблема:** 10 монет имели EMPTY metal до фикса. Расследование: это НЕ garbage, а нестандартные материалы, отсутствовавшие в metal-regex: Iron (KM#128), Wood Maple (KM#166), Acrylic ×8 (KM#155/163/171/213/217/218/219/222).
- **Также:** KM#178 «Silver Plated Bronze» обрезался до bare «Silver» (regex не имел альтернативы Silver Plated Bronze); «Nickel Clad Steel» (KM#156-159) захватывался через Nickel[^,\n]*.
- **Фикс:** metal-regex добавлены `Iron`, `Acrylic[^,\n]*`, `Wood[^,\n]*`, `Silver\s+Plated\s+Bronze` (перед bare Silver). После фикса: EMPTY metal = NONE (все 162 непустые).
- **Переводы новых материалов** (прецеденты/конвенции): Iron→«железо» (bulgaria.json прецедент); Acrylic→«акрил»; Acrylic Clear→«прозрачный акрил»; Wood Maple→«клён (дерево)»; Nickel Clad Steel→«никелированная сталь» (консистентно с «Nickel Plated Steel», seychelles.json прецедент — china.json использует «сталь, покрытая никелем», но внутренняя консистентность приоритетна); Silver Plated Bronze→«бронза, плакированная серебром» (аналогия «медь, плакированная серебром» central_african_republic/cameroon/benin).
- metal_en сохраняет источник как есть («0.925 Silver», «Silver Plated Bronze», «Nickel Clad Steel», «Acrylic Clear», «Wood Maple», «Iron»); ru metal переводит (чистота удаляется: «0.925 Silver»→«серебро»).

**Номиналы (конвенции):**
- «N FRANCS» → ru «N франков» / en «N francs» (benin.json, франк-семья). Singular «1 франк»/«1 franc» в коде на будущее.
- «N CENTIMES» → ru «N сантимов» / en «N centimes» — **новая конвенция** (нет прецедента в refs; «сантим» — стандартный русский термин для центима франка). Задокументировано, пересматривемо при внешнем источнике.
- **bare «FRANC» (8 монет KM#81/82/156-159/174/174a):** в text-layer номинал буквально «FRANC» без числа (возможное усечение дама; OCR запрещён для верификации). Сохранено достоверно: ru «франк» / en «franc». Задокументировано в unstructured_notes. catalog_numbers при этом валидны (KM# присутствуют).

**⚠️ Опечатки источника (сохранены достоверно, не editorial-fix):**
- «Big cats - Chetah» (KM#225) — опечатка SCOWC («Chetah» вместо «Cheetah»). Сохранено.
- «Wild Life protection» (KM#214, строчная «p») vs «Wild Life Protection» (KM#215/216) vs «Wildlife Protection» (слитно, KM#179-181/179a/b…) — регистр/слитность расходятся в источнике. Сохранено как есть.

**Manual validation:** зонд (_r77_probe_drcongo.py) + расследования (_r77_investigate.py, _r77_investigate2.py) + анализ (_r77_analysis.py) — полный дамп 162 чанков, аномалии расследованы до фикса. Структурные asserts билдера: denom/metal Counters совпадают с анализом (10 denom / 18 metal типов); manual-якоря (KM#178 Silver Plated Bronze, KM#128 Iron+тираж, KM#166 Wood Maple, KM#155 Acrylic Clear, KM#213 Acrylic, KM#156 FRANC+Nickel Clad Steel+Pope Subject, KM#81 FRANC+Brass, KM#181b years=[2005] не загрязнён + Wildlife Protection series); no empty metal/years; circ=18/comm=144; classification-rule consistency (каждая comm имеет reason, каждая circ — без); mintage-note spot-checks (KM#128 «Тираж 5 000 шт.», KM#181b «Тираж 25 шт.», KM#178 ''); metal spot-checks (KM#128/166/155/156/178/96/38). U+00C0/U+00BF leaks=0; bad-empty=0; JSON re-parse OK.

**`dr_congo.json`** (162 записи: **18 оборотных + 144 памятных**). Тиражи в notes («Тираж N шт.»); mints=[].

**Покрытие:** 14672/15358 (95%, 100 стран) → **+162 записи = 14834/15520 (95%), 101 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=101 entries=15520 errors=0` (en-поля: nominal=15148 **+162**, series=8358 **+79** = тематические comm с Subject/Series, metal=14294 **+162**), exit=0. Дельты точны по расчёту (+79 series_en = 79 тем; +162 nominal/metal = все записи; +1 страна). dr_congo.json скопирован в bin-копии справочников (по 101 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14834/15520 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). dr_congo 162/162 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CONGO REPUBLIC** (интро L54395, печатная 394+): следующий кандидат. Проверить существование файла до билда (урок r61) — возможное имя congo_republic.json или republic_of_congo.json (в refs-dir нет cong* файлов кроме dr_congo). Секция начинается после MINT SETS ДРК.
- **EXTENDED классификация + Series capture**: задокументированные решения этого раунда (расширение r47-правила и конвенции series). Reversible при возражении; additive для нового файла.
- **«сантим» (CENTIMES)**: новая конвенция без прецедента. При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **bare «FRANC»** (8 монет): номинал без числа в text-layer. Если появится верифицированный источник (не OCR, не Numista) — уточнить числа.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». Пересмотреть при внешнем источнике.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 76)

### ✅ Round 76: COMOROS из SCOWC 2001-Date (text-layer, НЕ OCR) → **14672/15358 (95%)**, 100 стран, integrity 0 — новый файл comoros.json, 7 запись (5 оборотных + 2 памятных)

**Выбор кандидата:** COMOROS (pdf p383, печатная 382) — следующая секция каталога после COLOMBIA (раунд 75).

**Новый файл (урок r61):** comoros.json НЕ существовал (проверено git ls-files + Test-Path + log: отсутствует и в git, и на FS, без истории) → чистый new-file build.

**Границы:**
- **START** = интро «The Federal Islamic Republic of the Comoros» (L53258, уникальный startswith).
- **END** = DRC-интро «The Democratic Republic of the Congo» (L53337, уникальный startswith).
- Вся секция на одной странице pdf p383 (печатная 382); 79 raw-строк, **0 noise-строк** отфильтровано (короткая секция, без running-header/indd внутри).
- Итог: **7 KM# чанков** (все unique refs), годы 2001–2013.

**Схема ссылок:** KM# (стандартная схема SCOWC); ref с суффиксом сохранён: KM# 14a, KM# 16a, KM# 18a (STRICT_RE `[A-Z]?\d+(?:\.\d+)?[a-z]?`).

**Классификация (правило r47):**
- **circ=5**: KM#19 (10 FRANCS, Steel), KM#14a (25 FRANCS, Nickel Plated Steel), KM#16 (50 FRANCS, Nickel), KM#16a (50 FRANCS, Nickel Plated Steel), KM#18a (100 FRANCS, Copper-Nickel) — base-metal без Subject.
- **comm=2**: KM#20 (1000 FRANCS, 0.900 Silver, «Mosque of the Sultans», 2002, тираж 500), KM#21 (250 FRANCS, Bi-Metallic, Subject «Central Bank, 30th Anniversary», 2013).

**Конвенции — сверены с прецедентами:**
- Номиналы (FRANCS): ru «N франков» / en «N francs» — конвенция benin.json (КФА-франк, та же семья; «100/500/1000 франков»). Singular «1 франк»/«1 franc» в коде на будущее (в секции нет 1-франковых монет).
- Plated-steel ветки из r75: Nickel Plated Steel → «никелированная сталь» (KM#14a/16a); metal_en сохраняет источник («Nickel Plated Steel»).
- KM#20 silver: ru metal без чистоты («серебро»), metal_en с чистотой («0.900 Silver») — конвенция china.json.
- KM#21 «Bi-Metallic» (без center/ring-деталей в источнике) → ru «биметалл» (constituents не указаны), en «Bi-Metallic».
- Годы: сингл → «YYYY»; пробел → comma-list (KM#14a/16a «2001, 2013», KM#18a «2003, 2013»).
- Тиражи: единственная строка дат с числовым тиражом → «Тираж N шт.» (только KM#20 «500»); dash/нет → ''.

**⚠️ Решение по series (KM#14a «F.A.O.»):**
- KM#14a (25 франков) в источнике помечен «Series: F.A.O.» (продовольственная организация ООН), а НЕ «Subject:».
- Конвенция 75 раундов (china/chile/taiwan/colombia): series = Subject verbatim, ключ отсутствует без Subject. → поле series для KM#14a НЕ заполняется.
- Серия «F.A.O.» задокументирована в unstructured_notes (информация не потеряна). Консистентность важнее обогащения 1 монеты из 7; при желании — отдельное schema-решение (как Armenia/Belgium spillover).

**⚠️ Факты источника (проверены по raw-тексту L53258–53336):**
- **MINT MARKS-блок** (L53283–53285): «(a)» = Paris privy marks only, «A» = Paris. Метки монетных дворов в строках дат («2001 (a) …») — погодовые метки не извлекались (mints=[]); конвенция всех раундов.
- **KM#19/16**: строка дат «2001  (a) …» — маркер «(a)» после года блокирует mintage-regex (требует — или digits сразу после года) → date_lines=[] → notes='' корректно (тираж и так dash).
- **KM#20**: «2002  500    PF63 100    PF65 120» → тираж 500 (единственный точный в секции) → «Тираж 500 шт.».
- **KM#18a**: «Rev: Boat and ¿ sh Edge:» — лигатура-артефакт ¿ (U+00BF) в описании Rev, НЕ извлекается в поля; leaks-check подтверждает отсутствие U+00BF/U+00C0 в записанных данных.

**Manual validation:** зонд (_r76_probe_comoros.py) — полный дамп всех 7 чанков сверен с raw-текстом L53258–53344 (прочитан при определении границ Колумбии). Структурные asserts билдера: denom/metal Counters совпадают с зондом; manual-якоря (KM#19/16 years+date_lines, KM#14a/16a/18a years, KM#20 years+mintage+silver, KM#21 subject+years); no empty metal/years; circ=5/comm=2 rule-check; mintage-note + metal spot-checks (KM#19/14a/16/20/21). U+00C0/U+00BF leaks=0; bad-empty=0; JSON re-parse OK.

**`comoros.json`** (7 запись: **5 оборотных + 2 памятных**). Тираж в notes («Тираж 500 шт.» у KM#20); mints=[].

**Покрытие:** 14665/15351 (95%, 99 стран) → **+7 запись = 14672/15358 (95%), 100 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=100 entries=15358 errors=0` (en-поля: nominal=14986 +7, series=8279 **+1** = KM#21 с Subject, metal=14132 +7), exit=0. Дельты согласованы: +1 series_en = KM#21 (единственная comm с Subject); +1 страна (новый файл). comoros.json скопирован в bin-копии справочников (по 100 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14672/15358 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). comoros 7/7 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CONGO (DR)** (интро L53337, печатная 382+): следующий кандидат. Проверить существование файла до билда (урок r61) — возможное имя dr_congo.json или congo.json; сверить с существующими файлами (в refs-dir нет cong* файлов).
- **KM#14a «F.A.O.» series**: задокументировано в unstructured_notes (конвенция series=Subject). При желании — отдельное schema-решение по захвату Series-полей.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 75)

### ✅ Round 75: COLOMBIA из SCOWC 2001-Date (text-layer, НЕ OCR) → **14665/15351 (95%)**, 99 стран, integrity 0 — новый файл colombia.json, 14 запись (12 оборотных + 2 памятных)

**Выбор кандидата:** COLOMBIA (pdf p382–383, печатная 381–382) — следующая секция каталога после TAIWAN (раунд 74).

**Новый файл (урок r61):** colombia.json НЕ существовал (проверено git ls-files + Test-Path: отсутствует и в git, и на FS) → чистый new-file build.

**Границы:**
- **START** = интро «The Republic of Colombia» (L53058, уникальный startswith).
- **END** = интро Коморос «The Federal Islamic Republic of the Comoros» (L53258, уникальный startswith).
- **⚠️ Ловушка границы:** caps-блок «FEDERAL ISLAMIC / REPUBLIC» (L53288–53289) + «BANQUE CENTRAL COINAGE» (L53290) — это заголовок секции **КОМОРОС** (имя страны разбито на строки в дампе), а НЕ продолжение Колумбии. Колумбия заканчивается на KM#301 (L53249–53257).
- Ложный running-header «382 COLOMBIA» (L53248) + удвоенная indd-строка (L53246 «0345-0394_R7731.indd…») отфильтрованы NOISE_RE (паттерны r67/r70/r72/l72 + COLOMBIA в обе ориентации).
- Итог: **14 KM# чанков** (все unique refs), годы 2002–2017.

**Схема ссылок:** KM# (стандартная схема SCOWC); дробные ref сохранены как есть: KM# 282.2, KM# 283.2, KM# 283.2a (STRICT_RE `[A-Z]?\d+(?:\.\d+)?[a-z]?`).

**Классификация (правило r47):**
- **circ=12**: KM#282.2/294 (20 PESOS), 283.2/283.2a/295 (50 PESOS), 285.2/296 (100 PESOS), 287/297 (200 PESOS), 286/298 (500 PESOS), 299 (1000 PESOS) — base-metal без Subject.
- **comm=2**: KM#300 (5000 PESOS, Subject «Santa Madre Laura Montoya Upegui», Copper-Nickel, 2015, тираж 500 000), KM#301 (5000 PESOS, Subject «200th Anniversary of the Independence of Cundinamarca», Copper-Nickel, 2017).

**Конвенции — сверены с прецедентами того же источника (chile.json, r72):**
- Номиналы: ru «N песо» (ПЕСО-инвариант, не склоняется); en «1 peso» (ед.) / «N pesos» (мн.). Все колумбийские номиналы ≥20 → en всегда множественное.
- Биметалл (идентичные структуры в chile.json KM#235/236): «биметалл: X в центре, Y в кольце»; Copper-Nickel-Zinc → «медно-никель-цинковый сплав» (bulgaria.json прецедент); Aluminum-Bronze → «алюминиевая бронза».
- **KM#286 кольцо «Copper-Zinc-Nickel»** — иной порядок слов, чем у KM#298/299 («Copper-Nickel-Zinc»). Нет прямого прецедента → добавлен явный ключ «медно-цинк-никелевый сплав» (достоверно по источнику, без editorial-унификации). KM#298/299 — стандартный «медно-никель-цинковый сплав».
- **Plated-steel ветки** (новые, по прецедентам): Nickel Plated Steel → «никелированная сталь» (bosnia_herzegovina/barbados); Brass Plated Steel → «латунированная сталь» (azerbaijan); Copper Plated Steel → «сталь, плакированная медью» (общий прецедент). Без этих веток generic-перевод дал бы ошибку «никель»/«латунь» — исправлено до записи.
- metal_en сохраняет источник как есть («Nickel Plated Steel», «Bi-Metallic … ring»); ru metal — перевод.
- Годы: непрерывный span → «A—B» (конвенция r73/r74); пробелы → comma-list. KM#298: «2012, 2014, 2015, 2016, 2017» (пробел 2013).
- Тиражи: единственная строка дат с числовым тиражом → «Тираж N шт.» (KM#282.2 «15 900 000», KM#300 «500 000»); multi-year/dash/Est. → ''.

**⚠️ Факты источника (не артефакты экстракции, проверены по raw-тексту):**
- **KM#298 (500 PESOS) не имеет выпуска 2013**: raw L53205 «2012 …» → L53206 «2014 …» (прямой переход). Years=[2012,2014,2015,2016,2017] — достоверно.
- **KM#301 тираж «Est. 20000»** (L53257) — оценка, не точный тираж → regex тиражей не матчит (требует — или digits) → notes='' корректно.
- **Сплиты тиражей Ibague/Kremnica**: строки «Note: N minted in Ibague (Colombia) and M minted in Kremnica (Czech Republic)» внутри таблиц дат (KM#295/296/297/298/299). Погодовые сплиты не извлекались (mints=[]); задокументировано в unstructured_notes. Note-строки не содержат 4-значных годов → не загрязняют years/mintage.
- **KM#283.2a**: повторный заголовок «Date Mintage» внутри чанка (L53102, перенос страницы) — region берётся от первого «Date Mintage» до конца чанка → годы 2007–2012 захвачены полностью (6 лет).

**Manual validation:** зонд (_r75_probe_colombia2.py) — полный дамп всех 14 чанков сверен с raw-текстом L53058–53257 (прочитаны L53058–53117, L53118–53239, L53230–53257). Структурные asserts билдера: denom/metal Counters совпадают с зондом; manual-якоря (KM#282.2 years+mintage, KM#294/283.2a years, KM#298 gap-2013, KM#300/301 subject+date_lines); no empty metal/years; circ=12/comm=2 rule-check; mintage-note spot-checks (KM#282.2/300/301/294). U+00C0/U+00BF leaks=0; bad-empty=0; JSON re-parse OK.

**`colombia.json`** (14 запись: **12 оборотных + 2 памятных**). Тиражи в notes («Тираж N шт.»); mints=[].

**Покрытие:** 14651/15337 (95%, 98 стран) → **+14 запись = 14665/15351 (95%), 99 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=99 entries=15351 errors=0` (en-поля: nominal=14979 +14, series=8278 **+2** = обе comm с Subject, metal=14125 +14), exit=0. Дельты согласованы: +2 series_en = 2 comm с Subject; +1 страна (новый файл). colombia.json скопирован в bin-копии справочников (по 99 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14665/15351 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). colombia 14/14 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **COMOROS** (интро L53258, печатная 382+): следующий кандидат. Проверить существование comoros.json до билда (урок r61). Секция начинается сразу после KM#301 Колумбии.
- **KM#286 «медно-цинк-никелевый сплав»**: новый ключ (порядок слов источника). При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 74)

### ✅ Round 74: TAIWAN из SCOWC 2001-Date (text-layer, НЕ OCR) → **14651/15337 (95%)**, 98 стран, integrity 0 — новый файл taiwan.json, 31 запись (6 оборотных + 25 памятных)

**Выбор кандидата:** TAIWAN (pdf p380–382, печатная 379–381) — следующая секция каталога после China (раунд 73).

**Новый файл (урок r61):** taiwan.json НЕ существовал (проверено git ls-files/status: untracked, без истории; в каталоге секций был china/colombia, но не taiwan) → чистый new-file build.

**Границы:**
- **START** = «TAIWAN»-заголовок (L52788, единственный bare-TAIWAN в диапазоне).
- **END** = «MINT SETS»-заголовок (L53039) — отрезает инертные MINT/PROOF SETS таблицы (сводки наборов MS9/PS10/PS12, не монеты) И чинит загрязнение годов Y#593: его собственная строка дат «2012 —», а хвостовые таблицы ссылаются на 2001/2003 (давали бы ложный диапазон). Итог Y#593 years={2012} ✓.
- Ложный running-header «COLOMBIA 381» (L53027) ВНУТРИ секции над Y#586 — безвреден (3 цифры, не совпадает ни с year-, ни с Y#-паттерном; паттерн r67/r70/r72/l72).
- Итог: **31 Y# чанков** (все unique refs), годы 2001–2013.

**Схема ссылок:** монеты каталогизированы под номерами **Yeoman (Y#)**, а не KM# — отдельная схема для этой секции. catalog_numbers = «Y# N».

**Классификация (правило r47):**
- **circ=6**: Y#550 (1/2 YUAN, Bronze), Y#551 (YUAN, Aluminum-Bronze), Y#552 (5 YUAN, Copper-Nickel), Y#553 (10 YUAN, Copper-Nickel), Y#574 (10 YUAN, Copper-Nickel), Y#568 (50 YUAN, Aluminum-Bronze) — base-metal без Subject.
- **comm=25**: precious (серебро/золото) или с Subject — зодиакальные Lunar Year серии, Taipei stamp exhibitions, Taiwan High Speed Rail, 90th/100th Anniversary of the Republic, Mona Rudao/Chiang Ching-kuo/Chiang Wei-shui портреты.

**⚠️ Ключевая особенность — 6 ПРК-тематических монет в хвосте секции:**
- Y#576/585 (200 YUAN silver) + Y#592 (200 YUAN 0.925 silver) + Y#577/586/593 (2000 YUAN 0.9999 gold): Subject «Inauguration/Election of the President … People's Republic of China» — тематически принадлежат КНР (президентские инаугурации/выборы).
- SCOWC физически размещает их в конце секции TAIWAN **без подзаголовка** (Y#591 → Y#576 напрямую, после PAGE 382 под ложным «COLOMBIA 381»).
- **Решение:** сохранены достоверно в taiwan.json по разметке каталога (faithful extraction), с пояснительной заметкой в unstructured_notes. В china.json их НЕТ (проверено: нет ПРК-президентских тем) → дубликатов нет (требование). Additive + reversible.
- issuer naming: «taiwan»/«Тайвань»/«Taiwan» — нейтрально, точно по заголовку секции SCOWC «TAIWAN»; unstructured_notes поясняет, что это монета Китайской Республики (ROC), + ПРК-хвост.

**⚠️ Ключевой фикс раунда — ROC-формат дат и тиражи:**
- Таблицы дат ROC-монет используют формат «NN(YYYY)» (год Республики Китай + год по НЭ в скобках): «90(2001)», «94 (2005)», а также «NN-YYYY» через дефис: «90-2001», «93-2004». Серебряно-золотые монеты (Y#578+) используют стандартный «YYYY mintage».
- **Годы** извлечены верно сразу: YEAR_RE находит AD-год в скобках/после дефиса (ROC-года 2–3 цифры никогда не путаются с 4-значными AD).
- **Тиражи** — первичный regex (line-start-anchored на AD-год) пропускал ROC-формат (ndates=0 для Y#550–571). **Фикс:** универсальный regex (AD-год bare или в скобках + следующий токен тираж/dash) покрывает все 3 формата. Верифицировано по raw-тексту всех 31 монет.
- 4 монеты получили корректные тиражи (ранее пропущены): Y#567 «Тираж 30 000 000 шт.» (raw «90 (2001) 30,000,000»), Y#569 «230 000» («90(2001) 230,000»), Y#570 «130 000» («90(2001) 130,000»), Y#571 «20 000» («93-2004 20,000»).
- Правило notes (конвенция china.json): единственная строка дат с числовым тиражом → «Тираж N шт.»; multi-line/dash → ''. Проверено по raw-тексту всех 31.

**Номиналы/металлы (конвенции как в china.json):**
- bare YUAN → «1 юань»/«1 yuan» (Y#551); «1/2 YUAN» → «0,5 юань»/«0.5 yuan» (Y#550, дробный); «N YUAN» → «N юань»/«N yuan».
- metal_en сохраняет чистоту («0.999 Silver», «0.925 Silver», «0.9999 Gold»); ru metal без чистоты («серебро»/«золото»). Copper-Nickel → «медно-никелевый сплав (мельхиор)»; Aluminum-Bronze → «алюминиевая бронза»; Bronze → «бронза».
- Y#565 Bi-Metallic → «биметалл: медно-никелевый сплав (мельхиор) в центре, алюминиевая бронза в кольце».

**Manual validation:** зонд (_r74_probe_taiwan.py) — полный дамп всех 31 чанков сверен с raw-текстом. Структурные asserts билдера: denom/metal Counters совпадают с зондом; Y#593 years={2012}; no empty metal/years; 6 ПРК refs содержат «People» в subject; circ=6/comm=25 rule-check. Tиражи верифицированы отдельным скриптом (_r74_mintagecheck.py) по raw date lines всех 31. U+00C0/U+00BF leaks=0; bad-empty=0; JSON re-parse OK.

**Замечание:** Y#584 subject «2008 Asian International Stamp Exposition, Taipai» — опечатка источника (SCOWC «Taipai» вместо «Taipei»), сохранена достоверно (не editorial fix).

**`taiwan.json`** (31 запись: **6 оборотных + 25 памятных**). Тиражи в notes («Тираж N шт.»); mints=[].

**Покрытие:** 14620/15306 (95%, 97 стран) → **+31 запись = 14651/15337 (95%), 98 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=98 entries=15337 errors=0` (en-поля: nominal=14965 +31, series=8276 **+25**, metal=14111 +31), exit=0. Дельты согласованы: +25 series_en = все 25 comm с Subject; +1 страна (новый файл). taiwan.json скопирован в bin-копии справочников (по 98 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14651/15337 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). taiwan 31/31 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **COLOMBIA** (интро L53058, печатная 381+): следующий кандидат. Проверить существование colombia.json до билда (урок r61). Секция начинается после MINT/PROOF SETS tables Китая/Тайваня.
- **ПРК-хвост в taiwan.json** (Y#576/585/592/577/586/593): решение задокументировано (faithful to SCOWC layout + explanatory note); reversible при возражении пользователя. Альтернатива (перенос в china.json) отклонена: ломает схему Y#/KM# в одном файле + отклонение от разметки каталога.
- **Y#584 «Taipai»** — опечатка источника, сохранена.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 73)

### ✅ Round 73: CHINA, PEOPLES REPUBLIC merge из SCOWC 2001-Date (text-layer, НЕ OCR) → **14620/15306 (95%)**, 97 стран, integrity 0 — merge существующего china.json, +15 памятных записей

**Выбор кандидата:** CHINA, PEOPLES REPUBLIC (pdf p352–380, печатная 351–379) — следующая секция каталога после Chile (раунд 72).

**Урок r61 применён:** china.json СУЩЕСТВОВАЛ (717 записей: circ=16, comm=701, все filled) → MERGE-политика: сохранить existing + добавить только fresh без коллизий. Поле sources подтвердило происхождение: «Standard Catalog of World Coins 2001-Date… scowc_2001_p.txt, стр. 351–378» — ТОТ ЖЕ источник, но покрыты только печатные страницы 351–378.

**Границы:**
- **START** = China-интро «The Peoples Republic of China, located in eastern Asia…» (L48471).
- **END** = TAIWAN-заголовок «TAIWAN» (L52788) — 31 Y# монет (Yeoman refs) принадлежат секции TAIWAN, НЕ Китаю; ОТЛОЖЕНЫ до отдельного раунда.
- Ложный/сдвинутый running-header «CHINA, REPUBLIC OF TAIWAN 379» (L52699, pdf p380) — над китайским контентом KM#1961; паттерн r67/r70/r72. Отфильтрован NOISE_RE (добавлен шаблон «CHINA, REPUBLIC OF TAIWAN», обе ориентации).
- Итог: **732 чанков** (все KM#, unique refs), dropped=0 — ровно 717 existing + 15 fresh.

**Верификация (_r73_verify_china.py, rock-solid):**
- COLLIDE=**717**, FRESH=**15**.
- Field-mismatches=**0** с range-aware парсингом годов: первичные 4 «mismatches» (KM#1/1210/1210b/1411) — артефакты endpoint-only парсинга против range-нотации существующего файла («2005—2011» = полный диапазон); raw-текст подтвердил полное совпадение (KM#1: строки дат 2005–2011; KM#1210: 2001/2002/2003; KM#1210b: 2005–2015; KM#1411: 2002–2013).
- Все 15 FRESH на pdf p380 (печатная 379, L52700–52787): china.json пропустил последнюю страницу секции.

**Manual validation 15 fresh (вшита в EXPECTED-asserts билдера):**
- **9 золотых зодиакальных** (0.999 Gold): KM#1961 (10000 YUAN, Year of the Rabbit, 2011, тираж 118), KM#2010 (10000 YUAN, Dragon, 2012), KM#1728 (100000 YUAN, Pig, 2007, 18), KM#1842 (100000 YUAN, без Subject, 2008, 18), KM#1886 (100000 YUAN, Ox, 2009, 118), KM#1887 (100000 YUAN, Ox, 2009), KM#1911 (100000 YUAN, Tiger, 2010, 18), KM#1960 (100000 YUAN, Rabbit, 2011, 18), KM#2009 (100000 YUAN, Dragon, 2012).
- **2 палладиевых Panda** (0.999 Palladium): KM#A1531 (100 YUAN, 2004, тираж 8000), KM#1590 (100 YUAN, 2005, 8000).
- **4 платиновых Panda**: KM#1470 (50 YUAN, 0.9995 Platinum, 2003, 50000), KM#1532 (50 YUAN, 0.9995 Platinum, 2004, 50000), KM#1415 (100 YUAN, 0.9995 Platinum, «Panda Coinage 20th Anniversary», 2002, 20000), KM#1591 (100 YUAN, 0.999 Platinum, 2005, 30000).
- Все precious → **comm** по правилу r47. Тиражи извлечены из Date Mintage region → notes «Тираж N шт.» (формат существующего файла: пробелы-разрядники 0x20, проверено на 557 существующих записях).

**Конвенции merge (совпадение с existing china.json проверено):**
- metal_en сохраняет чистоту («0.999 Gold»/«0.9995 Platinum»/«0.999 Palladium» — как 659 существующих записей); ru metal без чистоты («золото»/«платина»/«палладий»).
- nominal «N юань» (юань несклоняемо) / en «N yuan» (lowercase).
- series/series_en = Subject дословно; ключ отсутствует если Subject нет (как KM#1534/1573 в existing).
- Key order идентичен существующим записям; indent=2.

**Merge-валидация (_r73_merge_china.py):** chunks=732 (assert); fresh=15 (assert); EXPECTED subject/metal/mintage/years для всех 15 (asserts); existing 717 сохранены (circ == orig_circ, comm[:701] == orig_comm asserts); refs=732 unique (no-dupes assert); leaks=0; bad-empty=0; JSON re-parse OK. **git diff: 169 insertions(+), 1 deletion(-)** — только строка sources («стр. 351–378» → «стр. 351–379», exact dash char сохранён через regex-capture) + 15 новых записей в конце comm-списка (после KM#1912). Никакого переформатирования.

**Итог china.json:** circ=16, comm=716, **total=732** (+15). Все filled.

**Покрытие:** 14605/15291 (95%, 97 стран) → **+15 записей = 14620/15306 (95%), 97 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%, canada 96%.

**xaml-smoke:** `ReferenceWindow OK countries=97 entries=15306 errors=0` (en-поля: nominal=14934 +15, series=8251 **+9**, metal=14080 +15), exit=0. Дельты согласованы: +9 series_en = 8 зодиакальных золотых с Subject + KM#1415 «Panda Coinage 20th Anniversary»; countries не изменился (merge, не новый файл). china.json скопирован в bin-копии справочников (по 97 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14620/15306 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). china 732/732 = 100% filled (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **TAIWAN (L52788–53057, pdf p380–382, печатная 379–381)**: следующий кандидат — 31 Y# монет (Yeoman refs): ROC/Taiwan issues (Chiang Kai-shek/Sun Yat-sen, Y#550–553 и др.) + **Y#586/593** (2000 YUAN gold, Subject «Inauguration/Election of the President… People's Republic of China» — ПРК-тематика под Y# refs, физически в хвосте секции после PAGE 382) + MINT/PROOF SETS tables (L53039–53057, инертные). Требует отдельного расследования: схема Y# vs KM#, политические соображения, возможный спилл Y#586/593 в china.json.
- **COLOMBIA** (интро L53058, печатная 381+): кандидат после TAIWAN. Проверить существование colombia.json до билда (урок r61).
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 72)

### ✅ Round 72: CHILE из SCOWC 2001-Date (text-layer, НЕ OCR) → **14605/15291 (95%)**, 97 стран, integrity 0 — новый файл, 7 записей (5 оборотных + 2 памятных)

**Выбор кандидата:** CHILE (pdf p351–352, печатная 350–351) — следующая секция каталога после Chad (NO-OP верификация раунда 71).

**Урок r61 применён:** chile.json проверен через `git ls-files`/Test-Path до билда — файл НЕ существует → чистый new-file build (merge не нужен).
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы:**
- **START** = Chile-интро «The Republic of Chile, a ribbon-like country on the Pacifi c coast…» (L48326) + MINT MARK (So – Santiago, (ml) – RCM)/REFORM COINAGE («100 Centavos = 1 Peso; 1000 Old Escudos = 1 Peso»).
- **END** = China-интро «The Peoples Republic of China, located in eastern Asia…» (L48471). NOISE_RE фильтрует CHINA/CHILE running-headers (обе ориентации) + indd.
- **Ложный header «CHINA, PEOPLES REPUBLIC 351»** (L48361) — ВНУТРИ секции, над чилийским контентом KM#232 PESO после PAGE 352 маркера; паттерн r67/r70. Отфильтрован NOISE_RE.
- Итог: **7 чанков** (KM#231/232/228.2/219.2/219.3/236/235), годы 2001–2015, dropped=0.

**Классификация (правило r47):**
- **circ=5**: KM#231 PESO (Aluminum), KM#232/228.2/219.2/219.3 PESOS (Aluminum-Bronze) — base-metal без Subject.
- **comm=2**: KM#236 100 PESOS Bi-Metallic Copper-Nickel-Zinc center in Aluminum-Bronze ring «Native people» (Mapuche girl) + KM#235 500 PESOS Bi-Metallic Aluminum-Bronze center in Copper-Nickel-Zinc ring «Cardinal Raul Silva Henriquez» — base-metal bi-metallic с genuine Subject → comm.

**⚠️ Ключевой фикс раунда — дефисные переносы в би-металлах:**
- Raw-текст содержит переносы строк с дефисом: «Aluminum-\nBronze» (KM#236), «Copper-Nickel-\nZinc» (KM#235). После `\s+`→' ' нормализации получаются «Aluminum- Bronze» / «Copper-Nickel- Zinc» (лишний пробел после дефиса).
- **Без фикса** ru-перевод терял компонент: translate_metal_ru('aluminum- bronze') → ключ 'bronze' → «бронза» (терялось «алюминиевая»); 'copper-nickel- zinc' → ключ 'copper-nickel' → «мельхиор» (терялось «цинковый»).
- **Фикс**: `metal = re.sub(r'-\s+', '-', metal)` после извлечения (применяется к en и ru) → «Aluminum-Bronze» / «Copper-Nickel-Zinc». Верифицировано: KM#236 → «биметалл: медно-никель-цинковый сплав в центре, алюминиевая бронза в кольце»; KM#235 → «биметалл: алюминиевая бронза в центре, медно-никель-цинковый сплав в кольце».

**Ключевые решения раунда:**
1. **Номиналы PESO** — bare PESO → явная «1 песо»/«1 peso» (конвенция r66); «песо» несклоняемое заимствование (как экудо): «5 песо», «10 песо», «50 песо», «100 песо», «500 песо». en: «1 peso»/«N pesos».
2. **KM#235 2002 ×2** (4.1mm/5.2mm date varieties) → годы дедуплицированы в {2002}. KM#219.3 — «Error spelling CHIIE» note- variety (Note-поле не извлекается).
3. **KM#231/232 «Narrow date»/«Wide date»** varieties — в Date-Mintage region, годаы извлечены корректно (2001–2013 с пропусками 2007/2010 у KM#231).

**Manual validation:** probe (_r72_probe_chile.py): полный дамп всех 7 чанков сверен с raw-текстом (L48326–48470). EMPTY metal=0, NO years=0. U+00C0/U+00BF leaks=0. bad-empty=0. БЕЗ Rev-enrichment (r41).

**`chile.json`** (7 записей: **5 оборотных + 2 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r72_build_chile.py`):** chunks=7; refs=7 unique; dropped=0 (assert); circ=5/comm=2 (MATCH с probe); rule-check разделён (comm/circ); leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 14598/15284 (95%, 96 стран) → **+7 записей = 14605/15291 (95%), 97 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=97 entries=15291 errors=0` (en-поля: nominal=14919, series=8242, metal=14065), exit=0. Дельты согласованы: +7 entries/nominal_en/metal_en, **+2 series_en** (= KM#236/235 с Subject), +1 страна. Файл скопирован в bin-копии справочников (по 97 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14605/15291 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). chile 7/7 = 100% (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CHINA, PEOPLES REPUBLIC (печатная 351+, интро L48471)**: следующий кандидат. china.json СУЩЕСТВУЕТ → планировать MERGE (урок r61): сохранить existing + добавить fresh SCOWC-записи без коллизий. Секция крупная (KM#1 FEN, KM#1210/1210a/1210b JIAO, KM#336/1411 5 JIAO, KM#1212 YUAN и далее — страницы 352–369+). Номиналы: FEN/JIAO/YUAN → ru «фань»/«цзяо»/«юань» (проверить прецеденты в china.json).
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 71)

### ✅ Round 71: CHAD верификация из SCOWC 2001-Date (text-layer, НЕ OCR) → **14598/15284 (95%)**, 96 стран, integrity 0 — NO-OP (данные не изменены)

**Выбор кандидата:** CHAD (pdf p350–351, печатная 349–350) — следующая секция каталога после Central African States.

**Результат: NO-OP.** chad.json уже существовал (15 памятных записей, все с catalog_numbers) и был построен из ТОГО ЖЕ SCOWC-источника (sources: «scowc_2001_p.txt, стр. 349–350») в предыдущем раунде.

**Верификация (_r71_verify_chad.py, rock-solid):**
- Границы: START = Chad-интро «The Republic of Chad, a landlocked country…» (L48214); END = Chile-интро «The Republic of Chile, a ribbon-like country…» (L48326). NOISE_RE фильтрует «350 CHAD» header (L48252) + indd.
- Экстракция: **15 чанков** (KM#30/20/21/29/35/22/23/31–34/36/38/39/40), dropped=0, годы 2001–2016.
- Collision-analysis: **15/15 COLLIDE** с existing filled refs; **FRESH=0**; field-mismatches=**0** (nominal + years существующих записей точно совпадают с SCOWC-экстракцией, включая «FRANCS CFA» суффикс KM#39/40 и темы African Fauna/Animals in Peril/Egyptian Relics).
- Вывод: добавлять нечего — дубликаты запрещены (требование). chad.json остаётся без изменений.

**Контекст:** оборотные монеты Чада в SCOWC покрыты секцией «Central African States» (раунд 70, common coinage BEAC) — собственная секция Chad содержит только 15 серебряных памятных монет.

**Покрытие НЕ изменилось:** 14598/15284 (95%), 96 стран, integrity 0 (`_coverage.py` пересчёт не требовался — данные не менялись). unfilled 686 (document-only, const).

### App-валидация / Crawler
- chad.json: 15/15 = 100% filled (не в списке gap-стран). Integrity 0.
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CHILE (печатная 350+, интро L48326)**: следующий кандидат. Проверить существование chile.json до билда (урок r61). Секция начинается с KM#231 PESO (Aluminum, «Narrow date»/«Wide date» varieties); header «CHINA, PEOPLES REPUBLIC 351» (L48361) — ложный/сдвинутый (контент под ним — чилийские PESO KM#232), паттерн r67/r70; граница END определять по интро следующей страны, не по header.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 70)

### ✅ Round 70: CENTRAL AFRICAN STATES из SCOWC 2001-Date (text-layer, НЕ OCR) → **14598/15284 (95%)**, 96 стран, integrity 0 — новый файл, 16 записей (14 оборотных + 2 памятных)

**Выбор кандидата:** CENTRAL AFRICAN STATES (pdf p349–350, печатная 348–349) — следующая секция каталога после Central African Republic.

**⚠️ Ключевая особенность раунда — секция МОНЕТАРНОГО СОЮЗА:** «Central African States» — НЕ одна страна, а общая чеканка государств-участников Banque des États de l'Afrique Centrale (Камерун, Центрально-Африканская Республика, Чад, Конго, Габон, Экваториальная Гвинея). Создан отдельный файл central_african_states.json с пояснением в unstructured_notes (прецедент использования unstructured_notes: 35 файлов).

**Урок r61 применён:** central_african_states.json проверен через `git ls-files`/Test-Path до билда — файл НЕ существует → чистый new-file build (merge не нужен).
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы:**
- **START** = CAS-интро «The Central African States, a monetary union comprised of Equatorial Guinea…» (L48083) + MONETARY UNION/STANDARD COINAGE.
- **END** = Chad-интро «The Republic of Chad, a landlocked country of central Africa…» (L48214).
- **Ложный header «CHAD 349»** (L48134) — ВНУТРИ секции, над CAS-монетами KM#18–24 после PAGE 350 маркера; тот же паттерн что «CAPE VERDE 345» в r67. Отфильтрован NOISE_RE (CHAD-заголовки обеих ориентаций). Контент под ним — CAS standard coinage (гигантский эланд, легенды BANQUE DES ETATS DE L'AFRIQUE CENTRALE), НЕ Chad.
- Итог: **16 чанков** (KM#7–24), годы 2002–2006, dropped=0.

**Классификация (правило r47):**
- **circ=14**: KM#8/16 (Aluminum/Stainless Steel, bare FRANC), KM#7/9/10 (Aluminum-Bronze), KM#18/19/20 (Brass), KM#11/13 (Nickel), KM#17/21 (Stainless Steel), KM#15 (Bi-Metallic Stainless Steel center in Brass ring — base-metal, без Subject → circ по механическому правилу), KM#22 (Copper-Nickel).
- **comm=2**: KM#23 1000 FRANCS 0.900 Silver «FIFA World Cup, England, 2004» (2004) + KM#24 1000 FRANCS 0.900 Silver «Francs in Euro era» (2002).

**Ключевые решения раунда:**
1. **Номиналы БЕЗ суффикса CFA** — SCOWC CAS-секция пишет bare «FRANC»/«FRANCS» (verbatim), в отличие от CAR-секции «FRANCS CFA». ru: bare FRANC → явная «1 франк» (конвенция r66); ru_plural: 2 франка, 5/10/25/50/100/500/1000 франков. en: «1 franc», «N francs».
2. **KM#15 Bi-Metallic** — tm-regex + ring-re-bind: «Bi-Metallic Stainless Steel center in Brass ring» → ru «биметалл: нержавеющая сталь в центре, латунь в кольце». Base-metal (не precious) без Subject → circ.
3. **KM#11 Note-поле** («Starting in 1996 an extra À ora item…») — mojibake в Note, не извлекается; metal «Nickel» извлечён корректно (mm-regex левое совпадение).
4. **KM#24 Obv. Legend/Rev. Legend** («BANQUE DES ETATS…», «CAMEROUN.CENTRAFRIQUE…») — в Legend-полях, не извлекаются; Subject «Francs in Euro era» чист.

**Manual validation:** probe (_r70_probe_cas.py): полный дамп всех 16 чанков сверен с raw-текстом (L48083–48213, включая разрыв на PAGE 350). EMPTY metal=0, NO years=0. U+00C0/U+00BF leaks=0. bad-empty=0. БЕЗ Rev-enrichment (r41).

**`central_african_states.json`** (16 записей: **14 оборотных + 2 памятных**). Тиражи не хранятся → notes=''; mints=[]. unstructured_notes — пояснение о монетарном союзе.

**Валидация (`_r70_build_cas.py`):** chunks=16; refs=16 unique; dropped=0 (assert); circ=14/comm=2 (MATCH с probe); rule-check разделён (comm/circ); leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 14582/15268 (95%, 95 стран) → **+16 записей = 14598/15284 (95%), 96 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=96 entries=15284 errors=0` (en-поля: nominal=14912, series=8240, metal=14058), exit=0. Дельты согласованы: +16 entries/nominal_en/metal_en, **+2 series_en** (= KM#23/24 с Subject), +1 страна. Файл скопирован в bin-копии справочников (по 96 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14598/15284 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). central_african_states 16/16 = 100% (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CHAD (L48214+)**: следующий кандидат. chad.json СУЩЕСТВУЕТ → планировать MERGE (урок r61): сохранить existing + добавить fresh SCOWC-записи без коллизий. Chad-секция начинается с KM#30/20/21 (Silver 500/1000 FRANCS) — проверить пересечение ref-номенклатуры с existing chad.json.
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 69)

### ✅ Round 69: CENTRAL AFRICAN REPUBLIC из SCOWC 2001-Date (text-layer, НЕ OCR) → **14582/15268 (95%)**, 95 стран, integrity 0 — новый файл, 8 записей (0 оборотных + 8 памятных)

**Выбор кандидата:** CENTRAL AFRICAN REPUBLIC (pdf p349, печатная 348) — следующий по порядку страниц после Cayman Islands.

**Урок r61 применён:** central_african_republic.json проверен через `git ls-files`/Test-Path до билда — файл НЕ существует → чистый new-file build (merge не нужен).
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы (ВАЖНО — структура секции):**
- **START** = CAR-интро «The Central African Republic, a landlocked country in Central Africa…» (p349) + MINT MARK «(a) - Paris, privy marks only»/MONETARY SYSTEM «100 Centimes = 1 Franc»/SECOND REPUBLIC/DECIMAL COINAGE.
- **END** = Central African States-интро «The Central African States, a monetary union comprised of Equatorial Guinea…» (p349). Секция CAR МАЛЕНЬКАЯ: только 8 памятных монет (KM#14–21), затем начинается ОТДЕЛЬНАЯ секция каталога «Central African States» (монетарный союз, L48083–48213) — она будет отдельным кандидатом следующего раунда.
- **Ложный header «CHAD 349»** (L48134, над Central African States-контентом KM#18–24) — тот же паттерн что «CAPE VERDE 345» в r67; за границей END anyway, на CAR-экстракцию не влияет.
- Итог: **8 чанков** (KM#14–21), годы 2013–2015, dropped=0.

**Классификация (правило r47):**
- **circ=0**: у CAR в этой секции нет оборотных монет — все 8 либо precious (0.925 Silver ×2), либо Silver Plated Copper с genuine Subject (WWF ×6).
- **comm=8**: KM#16–21 100 FRANCS CFA Silver Plated Copper «World Wildlife Federation» (Panda/Baobob/Barrier Reef/Blue Whale/Polar Bear/Raffia Flower, 2015) + KM#14 1000 FRANCS CFA 0.925 Silver «Wildlife Protection» (2013) + KM#15 1000 FRANCS CFA 0.925 Silver «Butterflies of the World» (2014).

**Ключевые решения раунда:**
1. **Номиналы «N FRANCS CFA» → ru «N франков CFA», en «N francs CFA»** (латиница CFA). Прецеденты смешанные: КФА ×12 (benin/burkina_faso) vs CFA ×22 (chad/gabon) — выбрана доминирующая латиница + SCOWC verbatim «FRANCS CFA». ru_plural: 100/1000 → «франков».
2. **Mojibake фикс KM#15 Subject**: «ButterÀ ies of the World» → «Butterflies of the World» через существующий `\u00c0\s*`→'fl'. Rev-поля с mojibake («angel¿ sh», «RafÀ esia», «ButterÀ y») не извлекаются (r41: NO Rev-enrichment).
3. **DENOM_KEEP_RE = `(?:FRANCS?|CENTIMES?)`** — все 8 записей FRANCS CFA; CENTIMES ветка defensive (в секции нет центайм-монет, monetary system «100 Centimes = 1 Franc»).

**Manual validation:** probe (_r69_probe_car.py): полный дамп всех 8 чанков сверен с raw-текстом (L48031–48082). EMPTY metal=0, NO years=0. U+00C0/U+00BF leaks=0. bad-empty=0. БЕЗ Rev-enrichment (r41).

**`central_african_republic.json`** (8 записей: **0 оборотных + 8 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r69_build_car.py`):** chunks=8; refs=8 unique; dropped=0 (assert); circ=0/comm=8 (MATCH с probe); rule-check разделён (comm/circ); leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 14574/15260 (95%, 94 стран) → **+8 записей = 14582/15268 (95%), 95 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=95 entries=15268 errors=0` (en-поля: nominal=14896, series=8238, metal=14042), exit=0. Дельты согласованы: +8 entries/nominal_en/metal_en, **+8 series_en** (= все 8 чанков с Subject), +1 страна. Файл скопирован в bin-копии справочников (по 95 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14582/15268 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). central_african_republic 8/8 = 100% (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CENTRAL AFRICAN STATES (L48083–48213)**: следующий кандидат — ОТДЕЛЬНАЯ секция каталога (монетарный союз: Equatorial Guinea/Congo/Gabon/CAR/Chad/Cameroon common coinage). Standard coinage KM#7–24 (Aluminum/Stainless Steel/Aluminum-Bronze/Nickel/Bi-Metallic/Copper-Nickel + 0.900 Silver FIFA World Cup/KM#24 Francs in Euro era). Проверить существование central_african_states.json до билда (урок r61). Затем CHAD (L48214+, chad.json СУЩЕСТВУЕТ → merge, урок r61).
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 68)

### ✅ Round 68: CAYMAN ISLANDS из SCOWC 2001-Date (text-layer, НЕ OCR) → **14574/15260 (95%)**, 94 стран, integrity 0 — новый файл, 30 записей (4 оборотных + 26 памятных)

**Выбор кандидата:** CAYMAN ISLANDS (pdf p347–349, печатная 346–348) — следующий по порядку страниц после Cape Verde.

**Урок r61 применён:** cayman_islands.json проверен через `git ls-files`/Test-Path до билда — файл НЕ существует → чистый new-file build (merge не нужен).
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы:**
- **START** = Cayman-интро «The Cayman Islands are a British Crown Colony situated…» (p347) + RULER/MINT (Markschi-Valcambi)/MONETARY SYSTEM («100 Cents = 1 Dollar»)/BRITISH COLONY/DECIMAL COINAGE.
- **END** = Central African Republic-интро «The Central African Republic, a landlocked country…» (p349). NOISE_RE фильтрует CAYMAN ISLANDS running-headers (обе ориентации; единственный header «348 CAYMAN ISLANDS» L48002) + indd-строки.
- Итог: **30 чанков** (KM#131–162, без 143/144 — не листуются в издании), годы 2002–2015, dropped=0.

**Классификация (правило r47):**
- **circ=4**: KM#131 CENT (Copper Plated Steel), KM#132–134 5/10/25 CENTS (Nickel Plated Steel) — base-metal без Subject.
- **comm=26**: 0.925 Silver ×24 + 0.9167 Gold ×2 (KM#140/142 — реальная экзотическая проба, AGW-математика сходится). KM#136/149/154/159 precious без Subject → comm по precious-правилу.

**Ключевые решения раунда:**
1. **Номиналы bare CENT → явная «1 цент»/«1 cent»** (конвенция r66: canada KM#289). ru_plural: 5/10/25 центов, 2 доллара, 5/10/50 долларов.
2. **KM#136 «Obv: Gold plated Queen Elizabeth II»** — «Gold plated» в Obv-поле, НЕ металл; metal извлечён корректно как «0.925 Silver» (mm-regex находит левое совпадение до Obv).
3. **KM#148 Rev «¿ eld»** mojibake — в Rev-поле, не извлекается (r41: NO Rev-enrichment).
4. **Порядок записей в тексте**: KM#136 печатается перед KM#135 — чанкер обрабатывает по порядку встречи, ref-уникальность сохраняется.

**Фикс rule-check (r68):** mechanical-проверка разделена: comm → precious/Subject; circ → base-metal w/o theme. Первоначальный вариант требовал precious/Subject для ВСЕХ чанков → ложный AssertionError на KM#131 (circ). Исправлено до записи файла.

**Темы (22 чанка с Subject):** 500th Anniversary Christopher Columbus (KM#135), Royal Horticulture Society (KM#138), Elizabeth II 80th Birthday (KM#137/145), CIMA 10th Anniversary (KM#139/140), Constitutional Government 50th (KM#141/142), Royal Yacht Britannia 60th (KM#150), Heroes Day 10th (KM#151), Princess to Monarch (KM#160/161), Cayman Islands National Museum 25th (KM#162), Royal Family/Royal Yacht Britannia (KM#152/153), End of World War I 90th ×7 (KM#146–148/155–158).

**Manual validation:** probe (_r68_probe_cayman.py): полный дамп всех 30 чанков сверен с raw-текстом (L47787–48015). EMPTY metal=0, NO years=0. U+00C0/U+00BF leaks=0. bad-empty=0. БЕЗ Rev-enrichment (r41).

**`cayman_islands.json`** (30 записей: **4 оборотных + 26 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r68_build_cayman.py`):** chunks=30; refs=30 unique; dropped=0 (assert); circ=4/comm=26 (MATCH с probe); rule-check разделён (comm/circ); leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 14544/15230 (95%, 93 стран) → **+30 записей = 14574/15260 (95%), 94 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=94 entries=15260 errors=0` (en-поля: nominal=14888, series=8230, metal=14034), exit=0. Дельты согласованы: +30 entries/nominal_en/metal_en, **+22 series_en** (= 22 чанка с Subject; KM#136/149/154/159 precious без theme), +1 страна. Файл скопирован в bin-копии справочников (по 94 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14574/15260 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). cayman_islands 30/30 = 100% (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CENTRAL AFRICAN REPUBLIC (печатная 348+, интро L48016)**: следующий кандидат. Проверить существование central_african_republic.json до билда (урок r61). Секция затем Chad (chad.json СУЩЕСТВУЕТ → merge, урок r61).
- **«экудо» vs «эскудо»** (r67): выбрано «экудо». При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 67)

### ✅ Round 67: CAPE VERDE из SCOWC 2001-Date (text-layer, НЕ OCR) → **14544/15230 (95%)**, 93 стран, integrity 0 — новый файл, 14 записей (0 оборотных + 14 памятных)

**Выбор кандидата:** CAPE VERDE (pdf p346–349, печатная 345–347) — следующий по порядку страниц после Canada.

**Урок r61 применён:** cape_verde.json проверен через `git ls-files`/Test-Path до билда — файл НЕ существует → чистый new-file build (merge не нужен).
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы:**
- **START** = Cape Verde-интро «The Republic of Cape Verde, Africa's smallest republic…» (p346) + RULER/MONETARY SYSTEM («100 Centavos = 1 Escudo»)/REPUBLIC/DECIMAL COINAGE.
- **END** = Cayman-интро «The Cayman Islands are a British Crown Colony…» (p347). NOISE_RE фильтрует CAPE VERDE/CAYMAN ISLANDS running-headers (обе ориентации) + indd-строки. Ложный header «CAPE VERDE 345» над Canada-контентом отсекается.
- Итог: **14 чанков** (KM#45–56 + a-суффиксы), годы 2005–2015, dropped=0.

**Классификация (правило r47):**
- **circ=0**: у Cape Verde в этой секции нет оборотных монет без Subject — все 14 либо precious (silver/gold), либо имеют genuine Subject.
- **comm=14**: precious silver ×9 (0.925/0.999) + gold ×1 (0.999) + Copper-Nickel с Subject ×3 (KM#45/54/51) + Bi-Metallic с Subject ×1 (KM#55). EXPECTED: circ=0/comm=14 assert ✓.

**Ключевые решения раунда:**
1. **Номиналы ESCUDOS → ru «экудо»** (неизменяемое заимствование, мужской род): «25 экудо», «50 экудо», «200 экудо», «250 экудо». en verbatim «N escudos». Прецедента «экудо/эскудо» в существующих refs нет — выбрано «экудо» как стандартная форма для валюты Cape Verde (CVE); web-search tiebreaker недоступен (403).
2. **translate_metal_ru фикс «copper nickel» (пробел)** → «медно-никелевый сплав (мельхиор)»: KM#55 «Bi-Metallic Copper nickel center with brass ring» → ru «биметалл: медно-никелевый сплав (мельхиор) в центре, латунь в кольце». Без фикса пробельный вариант попадал в ключ «nickel» → неверно «никель в центре».
3. **DENOM_KEEP_RE = `(?:ESCUDOS?|CENTAVOS?)`** — все 14 записей ESCUDOS; CENTAVOS ветка defensive (в секции нет центаво-монет, monetary system «100 Centavos = 1 Escudo»).

**Темы (9 чанков с Subject):** 500th Anniversary Death of Christopher Columbus (KM#48), Appearance in Grotto/Lourdes (KM#49), 30th Anniversary of Independence (KM#45/45a), Cape Verde in World Trade (KM#54/54a), Independence 35th Anniversary (KM#51), 40th Anniversary of Development 1975-2015 (KM#55/56).

**Годы:** 2005–2015. U+00C0/U+00BF leaks = 0. bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r67_probe_cape_verde.py): полный дамп всех 14 чанков сверен с raw-дампом (L47693–47786). EMPTY metal=0, NO years=0. БЕЗ Rev-enrichment (r41).

**`cape_verde.json`** (14 записей: **0 оборотных + 14 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r67_build_cape_verde.py`):** chunks=14; refs=14 unique; dropped=0 (assert); circ=0/comm=14 (MATCH с probe); rule-check (все comm precious/Subject); leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 14530/15216 (95%, 92 стран) → **+14 записей = 14544/15230 (95%), 93 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=93 entries=15230 errors=0` (en-поля: nominal=14858, series=8208, metal=14004), exit=0. Дельты согласованы: +14 entries/nominal_en/metal_en, **+9 series_en** (= 9 чанков с Subject; KM#46/47/50/52/53 precious без theme), +1 страна. Файл скопирован в bin-копии справочников (по 93 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14544/15230 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). cape_verde 14/14 = 100% (не в списке gap-стран).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CAYMAN ISLANDS (печатная 346+, интро L47787)**: следующий кандидат. Проверить существование cayman_islands.json до билда (урок r61). Секция small (~L47787–48015), затем Central African Republic (интро L48016).
- **«экудо» vs «эскудо»**: выбрано «экудо» (web-search tiebreaker недоступен, 403). При появлении внешнего неверифицированного источника — пересмотреть (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only.


## Completed This Round (round 66)

### ✅ Round 66: CANADA MERGE из SCOWC 2001-Date (text-layer, НЕ OCR) → **14530/15216 (95%)**, 92 стран, integrity 0 — +1877 записей (крупнейший раунд)

**Выбор кандидата:** CANADA (pdf p245–346, печатная 244–345) — следующий по порядку страниц после Cameroon. Крупнейшая секция каталога (~100 печатных страниц).

**Урок r61 применён (MERGE, НЕ перезапись):** canada.json СУЩЕСТВОВАЛ (108 RCM-записей: 9 circulating + 99 commemorative, лишь 36 с refs). Проверен через `git ls-files`/read до билда. Итог: existing сохранён + 1877 свежих SCOWC-записей добавлены → **1985 записей** (205 circ + 1780 comm).

**Границы:**
- **START** = Canada-интро «Canada is located to the north of the United States…» (p245) + RULER/MONETARY SYSTEM/CONFEDERATION/CIRCULATION COINAGE.
- **END** = Cape Verde-интро «The Republic of Cape Verde, Africa's smallest republic…» (p346). NOISE_RE фильтрует CANADA/CAPE VERDE running-headers (обе ориентации) + indd-строки. Ложный header «CAPE VERDE 345» над Canada-контентом отсекается.
- **TRUNCATE** при первой MINT/PROOF/SPECIMEN SETS-таблице (L47604) — set-listings инертны для STRICT_RE (`KM#444-449` без пробела, диапазоны), реальные монеты не теряются (последняя монета KM#1938 до cut).
- Итог: **1980 чанков** (KM#289–2102 + A-префиксы), годы 2001–2016.

**⚠️ Ключевые решения раунда:**
1. **DEDUPE KM#1434** — единственная монета, встреченная ×2 в секции («5 DOLLARS», идентичные записи; каталог кросс-листует в standard + silver-bullion секциях). Сохранён первый.
2. **SKIP KM#1516 «0.999 (No Composition)»** — плейсхолдер Краузе, металл не верифицируем из text-layer (консервативно; тот же policy что Cameroon KM#59 в r65).
3. **101 COLLIDE с existing canada.json** — SCOWC-refs уже представлены RCM-записями (напр. KM#186, KM#270/270a-c, KM#490a, KM#1342–1345). Пропущены (без дублей). Collision-фильтр: точное совпадение после split multi-ref строк по ';'.
4. **Итог: 1978 unique → 101 collide → 1877 FRESH новых записей** (circ=196, comm=1681).

**Классификация (правило r47):** precious-metal OR genuine Subject → commemorative. circ=196 (base-metal w/o Subject: Copper Plated Steel/Zinc, Nickel Plated Steel, Copper-Nickel, Bronze Plated Nickel, Nickel, Copper); comm=1681 (silver/gold/platinum/palladium + Silver Plated Copper + bi-metallic + все с Subject/Series).

**Фиксы extraction (верифицированы на записанном файле):**
- **mm-regex «(Gilt )?Aureate[\s-]?Bronze»** ДО bare `Bronze` — ловит «Aureate-Bronze Plated Nickel» (×27, лооновые доллары KM#495 и др.), «Gilt Aureate-Bronze Plated Nickel» (KM#186a), И пробельный «Aureate Bronze gilt» (KM#1017a). `[-\s]?` покрывает дефис И пробел (первоначальный `-?` терял пробельный вариант → KM#1017a попадал в generic gilt-ветку с неверной базой).
- **bi-metal oz-split для без-ring случаев** — KM#496a «0.925 Bi-Metallic 0.3224 oz. gold plated center» → metal_en='0.925 Bi-Metallic' (oz убрался), ru='биметалл'. r64 ring-re-bind сохранён для «center in … ring» (KM#496/1257/1263).
- **bare-unit → явная «1»** — SCOWC пишет bare «CENT»/«DOLLAR» (=1); номинал «1 цент»/«1 доллар» (согласие с existing canada.json «1 цент»). Склонение через ru_plural: 5 центов, 2 доллара, 100000 долларов.
- **годы — loose finditer** по Date-Mintage region: ловит юбилейные диапазоны дат «1952-2002»→2002, «1953-2003»→2003 (line-start YEAR_RE терял конечный год → 51 чанков без годов). Mintages/prices с запятыми или <1000 → ложных 4-значных годов в [2001,2018] нет (probe-validated clean 2001–2016). no_years=0.

**Переводы металлов (выборка, верифицировано):** «Aureate-Bronze Plated Nickel»→«никель, плакированный позолоченной бронзой»; «Bronze Plated Nickel»→«никель, плакированный бронзой»; «Aureate Bronze gilt»→«позолоченная бронза»; «Copper Plated Silver gold plated»→«медь, плакированная серебром и позолоченная» (KM#1172); bare «Bi-Metallic»→«биметалл» (KM#1638, источник буквально так говорит); реальные пробы золота 0.4166/0.9176/0.583/0.900 — verbatim (AGW-математика сходится).

**Номиналы «DOLLAR (Louis)»** ×3 (KM#652/756/834, золотые «Gold Louis»): ru «1 доллар (Луи)», en «1 dollar (louis)» — label через LABEL_RU={'louis':'Луи'}.

**Manual validation:** probe (_r66_probe_canada.py) — полный распределительный анализ (denom/metals/years) + spot-check аномалий (KM#1516 No-Composition, KM#1434 дубль, DOLLAR Louis, 100000/1000000 DOLLARS = реальные 10кг/100кг золотые монеты, Aureate-Bronze family). Пост-write валидация (_r66_validate.py): dup refs=0, металлы переведены верно, годаы новых записей 2001–2016. БЕЗ Rev-enrichment (r41).

**`canada.json`** (MERGE: 1985 = 108 existing RCM + 1877 SCOWC fresh). Existing поля (obverse_url/reverse_url/series/notes) сохранены; sources += SCOWC строка. Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r66_build_canada.py`):** chunks=1979 (+1 dropped KM#1516); unique=1978; collide=101; fresh=1877; circ=196/comm=1681 (MATCH с probe); no_years=0; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12653/13339 (94%, 91 стран) → **+1877 записей = 14530/15216 (95%), 92 стран**, integrity 0 (`_coverage.py`). canada: 36/108 (33%) → **1913/1985 (96%)**. unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=92 entries=15216 errors=0` (en-поля: nominal=14844, series=8199, metal=13990), exit=0. Дельты согласованы: +1877 entries/nominal_en/metal_en, **+982 series_en** (= 1877 чанков с Subject/Series; остальные — precious без theme или base-metal circ), +0 стран (canada уже была). Файл скопирован в bin-копии справочников (по 92 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **14530/15216 = 95%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CAPE VERDE (печатная 345+, PDF p346+)**: следующий кандидат. Проверить существование cape_verde.json до билда (урок r61 — merge если существует).
- **«(No Composition)» бэклог**: L40997 (Canada KM#1516 — SKIPнут), L69891, L88390 — внешние tiebreaker-проверки при обработке соответствующих стран (не Numista).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / USA 12 circulating / Germany 15 / Poland 10 («ZàOTY» mojibake) gaps — document-only. Canada gaps закрыты этим раундом (72 → 0 новых; existing RCM ref-less записи remain).


## Completed This Round (round 65)

### ✅ Round 65: CAMEROON из SCOWC 2001-Date (text-layer, НЕ OCR) → **12653/13339 (94%)**, 92 стран, integrity 0 — 32 записи (3 оборотных + 29 памятных)

**Выбор кандидата:** CAMEROON (pdf p243–245, печатная 242–244) — следующий по порядку страниц после Cambodia.

**Урок r61 применён:** cameroon.json проверен через `git ls-files`/Test-Path перед билдом — файл НЕ существует → чистый new-file build.
**Урок r64 применён:** STRICT_RE = `^[ \t]*KM#` (MULTILINE) — mid-line фантомы отсекаются.

**Границы:**
- **START** = Cameroon-интро «The Republic of Cameroon, located in west-central Africa…» (p243) + MINT MARKS ((a)=Paris privy, SA=Pretoria 1943) + «100 Centimes = 1 Franc» + «REPUBLIC»/«STANDARD COINAGE».
- **END** = Canada-интро «Canada is located to the north of the United States…» (p245). NOISE_RE фильтрует CAMEROON/CANADA running-headers (обе ориентации) + indd-строки.
- Итог: **32 чанков** (KM#24–65), dropped=1 (плановый skip KM#59), годы 2010–2015.

**⚠️ КЛЮЧЕВОЕ решение раунда — SKIP KM#59 «0.999 (No Composition)»:**
-KM#59 1000 FRANCS «Jesus of Nazareth in color»: металл в text-layer = плейсхолдер Краузе «(No Composition)» — реальный сплав НЕ верифицируем из источника.
- Консервативная политика («не включать неверифицируемые данные») → плановый SKIP с явным documented-аргументом в билдере (assert len(dropped)==1 и ref=='59').
- «(No Composition)» встречается в каталоге 4 раза (L34423 Cameroon; L40997, L69891, L88390 — другие страны, бэклог для внешних tiebreaker-проверок).

**Классификация (правило r47):**
- **circ=3**: KM#24 0.925 Copper-Nickel (Papillons D'Amour butterflies), KM#49/50 Copper-Nickel (swans hologram / Monarch butterfly 3-D) — w/o Subject.
- **comm=29**: silver-precious ×26 + Silver Plated Copper с Subject ×3 (KM#56/57 Soccer, KM#60 Mother Teresa). EXPECTED_CIRC = {24, 49, 50} assert ✓.

**Ключевые решения раунда:**
1. **mm-regex «Silver Plated Copper»** — новая альтернатива ДО bare `Silver` (KM#56/57/60): иначе regex останавливался на «Silver» и терял плакировку. ru_metal: «медь, плакированная серебром» (новый branch 'copper' в silver-plated логике r50).
2. **Номиналы FRANCS**: 100/500/1000/1500 → ru «франков» (masc regular declension). Cameroon SCOWC-текст говорит просто «FRANCS» — БЕЗ «CFA» (в отличие от Benin «CFA FRANCS» и Burkina «FRANCS CFA») → verbatim без суффикса КФА. Проверено: в benin.json «КФА» происходит из исходного текста SCOWC («100 CFA FRANCS», L28203).
3. **Zodiac-серия KM#25–36 ×12** — все 12 знаков Зодиака (Aries…Pisces), 0.925 Silver ×11 + 0.999 Silver (Scorpius).

**Темы (21 чанков с Subject):** Soccer Championships/Championship ×2, Mother Teresa beatification ×2 (ligature «beati¿ cation»→«beatification» восстановлен), Zodiac ×12, Ange de l'amour (French verbatim), Year of the Dragon ×2, Lunar Calendar - Year of the Goat, Rare Wildlife - Black Rhino.

**Годы:** 2010–2015. U+00C0/U+00BF leaks = 0 («ProoÀ ike»/«Antique patina» в mintage-колонке — не извлекаются). bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r65_probe_cameroon.py): полный дамп всех 32 чанков сверен с raw-дампом (L34270–34458). БЕЗ Rev-enrichment (r41).

**`cameroon.json`** (32 записи: **3 оборотных + 29 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r65_build_cameroon.py`):** circ=3/comm=29 (MATCH с probe); chunks=32; refs=32 unique; dropped=[KM#59 No-Composition] assert; rule-check; ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12621/13307 (94%, 91 стран) → **+32 записи = 12653/13339 (94%), 92 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=92 entries=13339 errors=0` (en-поля: nominal=12967, series=7217, metal=12113), exit=0. Дельты согласованы: +32 entries/nominal_en/metal_en, **+21 series_en** (= 21 чанков с Subject), +1 страна. Файл скопирован в bin-копии справочников (по 92 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12653/13339 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CANADA (печатная 244+, PDF p245+)**: следующий кандидат. canada.json **СУЩЕСТВУЕТ** (36/108, Commons-схема) → планировать MERGE по уроку r61, НЕ перезапись. Canada-секция крупная (стандартная + Gold/Silver/Platinum Bullion под-секции p333–344).
- **«(No Composition)» бэклог**: L40997/L69891/L88390 — три других вхождения в каталоге; при обработке соответствующих стран рассмотреть внешние tiebreaker-проверки (не Numista).
- **Проверка существующих файлов перед билдом** (урок r61): cape_verde/cayman_islands/central_african_republic проверить заново.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 64)

### ✅ Round 64: CAMBODIA из SCOWC 2001-Date (text-layer, НЕ OCR) → **12621/13307 (94%)**, 91 стран, integrity 0 — 57 записей (0 оборотных + 57 памятных)

**Выбор кандидата:** CAMBODIA (pdf p240–243, печатная 239–242) — следующий по порядку страниц после Burundi. Крупная секция.

**Урок r61 применён:** cambodia.json проверен через `git ls-files`/Test-Path перед билдом — файл НЕ существует → чистый new-file build.

**⚠️ КЛЮЧЕВОЙ урок раунда — фантомные mid-line KM#-ссылки:**
- В Note-тексте KM#142/143/144 («Four curved coins interlock… see image KM# 141») STRICT_RE ловил «KM# 141» в середине строки → фантомные чанки обрезали реальные чанки KM#142–144 и их годы (первый прогон: NO years для 142–144 + 3 dropped с пустым denom).
- **Фикс**: STRICT_RE = `^[ \t]*KM#\s+…` с re.M — реальные записи начинаются с KM# в начале строки; mid-line-ссылки отсекаются. `[ \t]*` (НЕ `\s*`) — `\s*` поглощал переносы и ловил пустые строки между записями (промежуточный баг: 26 dropped).
- Итог: **57 чанков** (KM#98–150 + A124/A129/A130–F130), dropped=0, годы 2001–2015, KM#141–144 = [2014] ✓.

**Границы:**
- **START** = Cambodia-интро «The Kingdom of Cambodia, formerly Democratic Kampuchea…» (p240) + RULERS (Norodom Sihanouk 1991-1993, King 1993-2012) + «KINGDOM»/«DECIMAL COINAGE».
- **END** = Cameroon-интро «The Republic of Cameroon, located in west-central Africa…» (p243). NOISE_RE фильтрует CAMBODIA/CAMEROON running-headers (обе ориентации) + indd-строки.

**Классификация (правило r47):**
- **circ=0**: все 57 чанков precious ИЛИ с genuine Subject. Единственный не-precious — KM#98 500 RIELS Brass, но Subject «Angkor Wat» → comm.
- **comm=57**: 43× 0.999 Silver + 2× bare Silver (KM#127/130) + 2× 0.925 Silver + 7× 0.999 Gold + 1× 0.9999 Gold + 1× Bi-Metallic (KM#102) + 1 Brass с Subject.

**Ключевые решения раунда:**
1. **Bi-Metallic oz-split фикс (KM#102)** — «0.999 Bi-Metallic 0.999 oz. Gold center in silver ring»: oz-split обрезал бы описание кольца; для биметалликов полная фраза перепривязывается из pre с удалением oz-weight → ru «биметалл: золото в центре, серебро в кольце», en «0.999 Bi-Metallic Gold center in silver ring». Баг первого прогона: rm-regex без re.I («Bi-Metallic» с заглавной не матчился) — исправлено.
2. **Номиналы RIELS**: 500/3000/9000/10000 → ru «500/3000/9000/10000 риелей» (риель masc, gen.pl для всех кратных 500); en verbatim lowercased («riels»).
3. **A/B/C/D/E/F-префиксы genuine** (KM#A124 Great Wall of China; A130–F130 Treasures of the Pharaohs ×6 — Nefertiti/Ankh/Horus/Isis/Uraeus/Anubis; A129 Zodiac 9000 RIELS) — прецедент r59 BVI.

**Темы (36 чанков с Subject):** Angkor Wat ×3 (KM#98/99/102), Buddha, Apsara Dance, 2006 FIFA World Cup - Germany, Year of the Dog ×8, Treasures of the Pharaohs ×6, Year of the Pig ×5, Statue torso (KM#121), History of Seafaring, XIX World Soccer Championship 2010 - South Africa, Japan - Cambodian friendship, Discovery of Nature - Native Birds of Singapore ×4, Zodiac, Zheng He 600th Anniversary ×2. Опечатки verbatim в Rev (не Subject): «Mynamar», «Jayayarman VII».

**Годы:** 2001–2015. U+00C0/U+00BF leaks = 0 («ProoÀ ike»/«¿ gure» — в mintage/Rev-тексте, не в извлекаемых полях). bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r64_probe_cambodia.py) + полный дамп всех 57 чанков сверен с raw-дампом (L33890–34252, включая A130–F130, KM#121 «Statue torso», KM#141–144 crab/star/seahorse/angelfish). БЕЗ Rev-enrichment (r41).

**`cambodia.json`** (57 записей: **0 оборотных + 57 памятных**). Тиражи не хранятся → notes=''; mints=[].

**Валидация (`_r64_build_cambodia.py`):** circ=0/comm=57 (MATCH с probe); chunks=57; refs=57 unique; dropped=[] assert; rule-check; ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12564/13250 (94%, 90 стран) → **+57 записей = 12621/13307 (94%), 91 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=91 entries=13307 errors=0` (en-поля: nominal=12935, series=7196, metal=12081), exit=0. Дельты согласованы: +57 entries/nominal_en/metal_en, **+36 series_en** (= 36 чанков с Subject), +1 страна. Файл скопирован в bin-копии справочников (по 91 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12621/13307 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CAMEROON (печатная 242+, PDF p243+)**: следующий кандидат. Интро «The Republic of Cameroon…» (Yaounde, Commonwealth); FRANCS CFA номиналы. END = Canada-секция.
- **Урок r64 для будущих раундов**: STRICT_RE `^[ \t]*KM#` (MULTILINE) теперь стандарт — mid-line фантомные ссылки («see image KM# …») отсекаются. Применять во всех последующих зондах/билдерах.
- **Проверка существующих файлов перед билдом** (урок r61): canada.json существует (36/108) — для Canada-секции планировать merge; Cape Verde/Cayman/Central African Republic проверить заново.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 63)

### ✅ Round 63: BURUNDI из SCOWC 2001-Date (text-layer, НЕ OCR) → **12564/13250 (94%)**, 90 стран, integrity 0 — 11 записей (9 оборотных + 2 памятных)

**Выбор кандидата:** BURUNDI (pdf p240–241, печатная 239) — следующий по порядку страниц после Burkina Faso. Малая секция.

**Урок r61 применён:** burundi.json проверен через `git ls-files`/Test-Path перед билдом — файл НЕ существует → чистый new-file build.

**Границы:**
- **START** = Burundi-интро «The Republic of Burundi, a landlocked country in central Africa…» (p240) + MINT MARKS (PM=Pobjoy Mint, (b)=Privy Marks Brussels) + «100 Centimes = 1 Franc» + «REPUBLIC»/«STANDARD COINAGE».
- **END** = Cambodia-интро «The Kingdom of Cambodia, formerly Democratic Kampuchea…» (p240). Running-header «CAMBODIA 239» на p240 — ложный (контент = Burundi); NOISE_RE фильтрует BURUNDI/CAMBODIA-альтернативы.
- Итог: **11 чанков** (KM#19–30), dropped=0, ambiguous=0.

**Классификация (правило r47):**
- **circ=9**: KM#19 FRANC Aluminum + KM#25–30 5 FRANCS Aluminum ×6 (birds series: Stephanoaetus coronatus/Sarothrura elegans/Mycteria ibis/Bycanistes bucinator/Bucorvus leadbeateri/Balaeniceps rex — научные названия в Rev, но БЕЗ Subject → circ) + KM#21 10 / KM#22 50 FRANCS Nickel Plated Steel. EXPECTED_CIRC — точное множество из 9 refs.
- **comm=2**: KM#23/24 5000 FRANCS 0.999 Silver (lion head facing / baby leopard) → precious.

**Ключевые решения раунда:**
1. **Номиналы**: FRANC/FRANCS → ru «франк/5 франков/10 франков/50 франков/5000 франков» (мasc-склонение regular); бурундийский франк — НЕ КФА (без суффикса, в отличие от Burkina/Benin). en verbatim lowercased.
2. **MINT MARKS PM/(b)** не извлекаются (конвенция: mints=[] у всех); «Antique patina» в mintage-колонке KM#23/24 — не извлекается.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r63_probe_burundi.py): полный дамп всех 11 чанков сверен с raw-дампом (KM#19–30). БЕЗ Rev-enrichment (r41).

**`burundi.json`** (11 записей: **9 оборотных + 2 памятных**). series/series_en пустые (нет Subject) → series_en delta +0.

**Валидация (`_r63_build_burundi.py`):** circ=9/comm=2 (MATCH с probe); EXPECTED_CIRC — 9 refs точное множество; chunks=11; dropped=[] assert; rule-check; ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12553/13239 (94%, 89 стран) → **+11 записей = 12564/13250 (94%), 90 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=90 entries=13250 errors=0` (en-поля: nominal=12878, series=7160, metal=12024), exit=0. Дельты согласованы: +11 entries/nominal_en/metal_en, **+0 series_en** (нет Subject), +1 страна. Файл скопирован в bin-копии справочников (по 90 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12564/13250 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **CAMBODIA (печатная 239+, PDF p240+)**: следующий кандидат. Интро «The Kingdom of Cambodia…» + RULERS (Norodom Sihanouk 1991-1993, King 1993-2012) + «KINGDOM»/«DECIMAL COINAGE»; KM#98+ 500/3000 RIELS (Brass/Gold/Silver, Angkor Wat/Buddha/Apsara Dance subjects); A-префикс KM#A124. END = Cameroon-интро.
- **Проверка существующих файлов перед билдом** (урок r61): cambodia/cameroon проверены ранее — не существуют; canada.json существует (36/108) — для Canada-секции планировать merge.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 62)

### ✅ Round 62: BURKINA FASO из SCOWC 2001-Date (text-layer, НЕ OCR) → **12553/13239 (94%)**, 89 стран, integrity 0 — 10 записей (0 оборотных + 10 памятных)

**Выбор кандидата:** BURKINA FASO (pdf p239–240, печатная 238) — следующий по порядку страниц после Bulgaria. Малая секция (Sabre-tooth tiger silver series).

**Урок r61 применён:** burkina_faso.json проверен через `git ls-files`/Test-Path перед билдом — файл НЕ существует → чистый new-file build, merge не нужен.

**Границы:**
- **START** = Burkina heading-block «REPUBLIC»/«DECIMAL COINAGE» (p239). У Burkina **НЕТ интро** в порядке экстракции (heading-block-паттерн как BAT/BIOT/Burkina).
- **END** = Burundi-интро «The Republic of Burundi, a landlocked country in central Africa…» (p240). Running-header «CAMBODIA 239» на p240 — ложный (контент = Burundi); NOISE_RE фильтрует CAMBODIA/BURKINA FASO-альтернативы.
- Итог: **10 чанков** (KM#6–15), dropped=0, ambiguous=0.

**Классификация (правило r47):**
- **circ=0**: нет не-precious чанков без Subject.
- **comm=10**: все 0.999 Silver (Sabre-tooth tiger series: mother and cubs / cub staring / snarling variants; KM#14 = 1000.00 g килограммовая монета, 32.1186 oz ASW, 100 mm). EXPECTED_CIRC = ∅ assert ✓.

**Ключевые решения раунда:**
1. **Номиналы CFA**: «1000/5000 FRANCS CFA» → ru «1000/5000 франков КФА» (франк masc-склонение + суффикс КФА, прецедент benin.json «100 франков КФА»); en verbatim lowercased («1000 francs cfa»).
2. **Antique patina** в mintage-колонке — не извлекается (years=[2013] у всех); тиражи не хранятся → notes=''.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r62_probe_burkina.py): полный дамп всех 10 чанков сверен с raw-дампом (KM#6–15, sabre-tooth tiger Rev-описания). БЕЗ Rev-enrichment (r41).

**`burkina_faso.json`** (10 записей: **0 оборотных + 10 памятных**). series/series_en пустые (нет Subject) → series_en delta +0.

**Валидация (`_r62_build_burkina.py`):** circ=0/comm=10 (MATCH с probe); chunks=10; dropped=[] assert; rule-check (все precious); ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12543/13229 (94%, 88 стран) → **+10 записей = 12553/13239 (94%), 89 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=89 entries=13239 errors=0` (en-поля: nominal=12867, series=7160, metal=12013), exit=0. Дельты согласованы: +10 entries/nominal_en/metal_en, **+0 series_en** (нет Subject), +1 страна. Файл скопирован в bin-копии справочников (по 89 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12553/13239 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BURUNDI (печатная 239, PDF p240+)**: следующий кандидат. Интро «The Republic of Burundi…» (Bujumbura, Mwami); MINT MARKS PM=Pobjoy Mint, (b)=Privy Marks Brussels; 100 Centimes = 1 Franc; STANDARD COINAGE KM#19 FRANC Aluminum + KM#25–27 5 FRANCS Aluminum (birds series). END = Cambodia-интро.
- **Проверка существующих файлов перед билдом** (урок r61): burkina_faso проверен — новый. Для Burundi/Cambodia/Cameroon проверить заново; canada.json существует (36/108) — для Canada-секции планировать merge.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 61)

### ✅ Round 61: BULGARIA из SCOWC 2001-Date (text-layer, НЕ OCR) → **12543/13229 (94%)**, 88 стран, integrity 0 — +99 записей (merge с существующим файлом)

**Выбор кандидата:** BULGARIA (pdf p235–239, печатная 234–238) — следующий по порядку страниц после Brunei.

**⚠️ КЛЮЧЕВОЕ решение раунда — MERGE с существующим bulgaria.json:**
- Файл **уже существовал** в репозитории (раунды 2/6/9): OpenNumismat-схема, 14 исторических записей KM#1–KM#48 (1881–1943), multi-metal строки, mints, provenance-примечание.
- Билдер r61 первоначально **перезаписал** его (coverage дал +85 вместо +99 — обнаружено по расхождению и git status «M» на bulgaria.json).
- Старая версия восстановлена из HEAD (`git show HEAD:...bulgaria.json`) и выполнена корректной слиянием: **14 old + 99 new = 113 записей** (circ=29, comm=84).
- Коллизии catalog_numbers отсутствуют (старые KM#1–48 vs новые KM#237–347 — диапазоны не пересекаются); entry-level dedup проверен assert'ом.
- Sources объединены: ['OpenNumismat bulgaria_coins.db', 'SCOWC 2001-Date … стр. 234–238']; unstructured_notes расширен (old provenance + SCOWC-добавка).
- Прецедент r9: SCOWC 1801-1900 fills сливались в существующие страновые файлы — merge двух эпоп в одном файле устоявшаяся практика.
- **Урок для будущих раундов**: перед билдом новой страны проверять существование целевого JSON (`git ls-files` / Test-Path) — если файл есть, планировать merge, а не перезапись.

**Границы:**
- **START** = Bulgaria-интро «The Republic of Bulgaria, formerly the Peoples Republic…» (mid-p235) + «MONETARY SYSTEM»/«REFORM COINAGE» heading-block.
- **END** = Burkina Faso heading-block «DECIMAL COINAGE» (p239). У Burkina **НЕТ интро** в порядке экстракции (heading-block-паттерн как BAT/BIOT); running-header «CAMBODIA 239» на p240 — ложный (контент = Burundi), хедеры unreliable.
- PIEDFORT/PROOF SETS таблицы Bulgaria инертны: «KM# Date Mintage» (нет цифры после #), «KM#237-242» (нет пробела после #); dropped=0 ✓.
- Итог: **99 BULGARIA-чанков** (KM#237–347 + a-варианты), years 2001–2017, ambiguous=0.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=15**: stotinki Al-Bronze ×3 + Brass Plated Steel ×3 (KM#237–239a), Cu-Ni-Zinc ×6 (KM#240/241/242 + NATO KM#272, EU KM#282, KM#291 — без Subject по правилу → circ), Bi-Metallic KM#254 LEV (St. Ivan of Rila), Cu-Ni ×2 (KM#310 Zahariy Zograf self-portrait, KM#276 rocking horse). EXPECTED_CIRC — точное множество из 15 refs.
- **comm=84**: precious silver/gold ИЛИ genuine Subject. Rule-check assert ✓. Olympic gold series KM#258–267 ×10 (0.999 Gold, без Subject → precious).

**КЛЮЧЕВЫЕ решения раунда:**
1. **part_ru alloy-aware** — «Copper-Nickel» → «медно-никелевый сплав (мельхиор)» (НЕ «медь и никель»); составные («and»/запятые) → constituents_ru. Результаты: KM#254 «Bi-Metallic Copper-Nickel center in Brass ring» → «биметалл: медно-никелевый сплав (мельхиор) в центре, латунь в кольце»; KM#337 → «биметалл: медно-никель-цинковый сплав в центре, медно-никелевый сплав (мельхиор) в кольце».
2. **Bi-Metallic «center WITH ring»** — новый вариант формулировки (KM#337); bm-regex расширен до `center\s+(?:in|with)\s+`.
3. **«1.95583 LEVA» (KM#281/290)** — точный номинал по золотому паритету (silver 20 g): ru «1,95583 лева» (десятичная запятая + gen.sg); en verbatim «1.95583 leva». Subject: Bulgaria - EU / Bulgaria in the EU.
4. **Склонения**: стотинка fem (стотинка/2 стотинки/5 стотинок), лев masc (лев/2 лева/5 левов); bare STOTINKA → «стотинка», bare LEV → «лев».

**Темы (60 unique):** Olympics gold series ×10 (archer/cyclist/fencing/wrestling/gymnastics/Coubertin/running/swimming/tennis/weightlifting — без Subject, precious), Iconography series (St. George ×2, St. John the Baptist, St. Dimitar, St. Mina, St. Petka, St. Constantine/Helena, Elias, Annunciation, Exarch Anthim), Bulgarian Crafts (winemaking/Carpet Weaving/Pottery), Monasteries (Rila/Bachkovo/Troyan/St. Naum), юбилеи (Unification 125th/130th, Liberation 130th, Independence 100th, Cinema/Aircraft/Railroads 100th/150th, National Bank 125th/130th, National Theater), Khan Krum/Tervel/Simeon/Boris I/Samuel, EU-серия ×2, Artists (Boyadzhiev ×3 варианта, Debelyanov, Slaveikov, Pelin, Karamitev, Gyaurov, Christov), Baba Marta/Palm Sunday/Sourvakari/Kose Bose Tale. Опечатки verbatim: «Turino», «Annviversary», «Bnoyadzhiev», «Artisits».

**Металлы (ru/en):** 0.925 Silver ×30, 0.999 Gold ×24, 0.999 Silver ×11, Cu-Ni-Zinc ×6, Cu-Ni ×6, Copper ×5 + 0.999 Copper ×1, 0.500 Silver ×4, Al-Bronze ×3 («алюминиевая бронза»), Brass Plated Steel ×3 («латунированная сталь»), bare Silver/Gold ×2 каждый, Bi-Metallic ×2. en = source verbatim.

**Годы:** 2001–2017 (новые); старые OpenNumismat-записи сохранены с исходными годами 1881–1943. U+00C0/U+00BF leaks = 0. bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r61_probe_bulgaria.py) + spot-check raw-дампа: KM#254/257/281/290/337, Olympic series KM#258–267, инертность «Note: Prev. KM#275.» (период прилеплен → STRICT_RE не срабатывает). БЕЗ Rev-enrichment (r41).

**`bulgaria.json` после merge: 113 записей (circ=29 = 14 old OpenNumismat + 15 new SCOWC; comm=84).** Тиражи не хранятся → notes='' у новых; mints=[] у новых (у старых сохранены исходные mints).

**Валидация (`_r61_build_bulgaria.py` + `_r61_merge_bulgaria.py`):** circ=15/comm=84 (MATCH с probe); EXPECTED_CIRC — 15 refs точное множество; chunks=99; dropped=[] assert; rule-check; ambiguous={}; leaks=0; bad-empty=0; merge: collision check (old_refs ∩ new_refs = ∅), entry dedup, re-parse OK.

**Покрытие:** 12444/13130 (94%, 88 стран) → **+99 записей = 12543/13229 (94%), 88 стран** (Болгария уже существовала), integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=88 entries=13229 errors=0` (en-поля: nominal=12857, series=7160, metal=12003), exit=0. Дельты согласованы: +99 entries/nominal_en/metal_en, **+62 series_en** (= 84 comm − 22 precious без Subject), число стран не изменилось. Файл скопирован в bin-копии справочников (по 88 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12543/13229 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BURKINA FASO (печатная 238, PDF p239+)**: следующий кандидат. БЕЗ интро — heading-block «REPUBLIC»/«DECIMAL COINAGE»; silver-серия Sabre-tooth tiger KM#6–15 (1000/5000 FRANCS CFA, 0.999 Silver, Antique patina) + стандартные CFA-номиналы. END = Burundi-интро «The Republic of Burundi…».
- **Проверка существующих файлов перед билдом** (урок r61): перед каждым новым раундом сверять целевой JSON с `git ls-files` — merge вместо перезаписи.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 60)

### ✅ Round 60: BRUNEI из SCOWC 2001-Date (text-layer, НЕ OCR) → **12444/13130 (94%)**, 88 стран, integrity 0 — 24 записи (7 оборотных + 17 памятных)

**Выбор кандидата:** BRUNEI (pdf p234–235, печатная 233–234) — следующий по порядку страниц после BVI.

**Границы:**
- **START** = Brunei-интро «Negara Brunei Darussalam (Brunei, Adobe of Peace)…» + heading-block «SULTANATE»/«DECIMAL COINAGE» (100 Sen = 1 Dollar Ringgit). Running-header «234 BRUNEI» — NOISE_RE фильтрует (обе альтернативы).
- **END** = Bulgaria-интро «The Republic of Bulgaria, formerly the Peoples Republic…» (p235).
- **PROOF SETS-таблица Brunei инертна**: «KM#77-78», «KM80-82» — нет пробела после # → STRICT_RE `KM#\s+` не срабатывает; dropped=0 ✓.
- Итог: **24 Brunei-чанков** (KM#34–A88), years 2001–2013, ambiguous=0.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=7**: Copper Clad Steel ×1 (KM#34 SEN → «сталь, плакированная медью», прецедент andorra), Brass ×1 (KM#34b → «латунь»), Cu-Ni ×5 (KM#35/36/37/38 SEN + KM#77 3 DOLLARS w/o Subject). EXPECTED_CIRC — точное множество из 7 refs.
- **comm=17**: precious silver/gold ИЛИ genuine Subject. Rule-check assert: каждый non-circ чанк precious ИЛИ имеет Subject/Series ✓.

**КЛЮЧЕВЫЕ решения раунда:**
1. **«2 1/2 DOLLAR» (KM#93, 0.999 Silver)** — ru_denom: дробь verbatim + gen.singular → «2 1/2 доллара»; en «2 1/2 dollar». Прецедент libya/greatbritain («1/2 динара», «1/2 соверена») — консервативно, без символа ½.
2. **SEN несклоняемо** («5 SEN» → «5 сен», bare «SEN» → «сен») — консервативная конвенция для неопределённых иностранных единиц (cf. центаво/боливиано); прецедента «сен» в закоммиченных данных нет (mexico = «сентаво»).
3. **Доллар masc-склонение regular**: доллар/доллара/долларов («2 доллара», «10 долларов», «1000 долларов»); bare «DOLLAR» → «доллар». en = verbatim lowercased.
4. **A-префикс KM#A88** (1000 DOLLARS, 0.9999 Gold, Sultan 60th Birthday) — genuine SCOWC convention; STRICT_RE `[A-Z]?\d+` захватывает ✓.

**Темы (6 unique):** Sultan Hassanal Bolkiah — 60th Birthday ×4 (KM#86/87/88/A88), 25 Years of Independence ×3 (KM#92/93/94), 20th Anniversary of Independence ×3 (KM#80/81/82), Royal Wedding ×3 (KM#83/84/85), ASEAN 2013 Presidency ×3 (KM#89/90/91), Commonwealth Finance Ministers' Meeting ×1 (KM#78). Все 17 comm имеют темы → series_en delta +17.

**Металлы (ru/en):** Cu-Ni «медно-никелевый сплав (мельхиор)» ×12, silver «серебро» ×6 (0.999), gold «золото» ×5 (0.999/0.9999), Copper Clad Steel ×1 («сталь, плакированная медью»), Brass ×1 («латунь»). en = source verbatim («0.999 Silver», «0.9999 Gold», «Copper Clad Steel», «Brass»).

**Годы:** 2001–2013; оборотные с неразрывными списками (KM#34: '2001, 2002, 2004, 2005, 2006' — format_years comma-list). U+00C0/U+00BF leaks = 0. bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r60_probe_brunei.py): denom/metal-распределения сходятся точно; spot-check raw-дампа KM#77/78/83/91/93/A88 подтверждён. БЕЗ Rev-enrichment (r41).

**`brunei.json`** (24 записи: **7 оборотных + 17 памятных**). Тиражи не хранятся → notes='' у всех; mints=[]; series/series_en = 6 тем.

**Валидация (`_r60_build_brunei.py`):** BRUNEI circ=7/comm=17 (MATCH с probe); EXPECTED_CIRC — 7 refs точное множество; chunks=24; dropped=[] assert; rule-check (non-circ ⇒ precious ИЛИ Subject); ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12420/13106 (94%, 87 стран) → **+24 записи = 12444/13130 (94%), 88 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=88 entries=13130 errors=0` (en-поля: nominal=12758, series=7098, metal=11904), exit=0. Дельты согласованы: +24 entries/nominal_en/metal_en, **+17 series_en** (= все 17 comm с темами), +1 страна. Файл скопирован в bin-копии справочников (по 88 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12444/13130 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BULGARIA (печатная 234, PDF p235+)**: следующий кандидат. Интро «The Republic of Bulgaria…»; lev/stotinka; Sofia Mint. В секции уже видны Subject-темы (Bulgaria in the EU, Bulgarian Artists — Pencho Slaveikov/Elin Pelin, Birth - Apostol Karamitev, Bulgarian Crafts). END = Burkina Faso-интро.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 59)

### ✅ Round 59: BRITISH VIRGIN ISLANDS из SCOWC 2001-Date (text-layer, НЕ OCR) → **12420/13106 (94%)**, 87 стран, integrity 0 — 288 записей (47 оборотных + 241 памятных)

**Выбор кандидата:** BRITISH VIRGIN ISLANDS (pdf p220–234, печатная 219–232) — следующий по порядку страниц после BIOT; самый крупный раунд с r47 (Brazil, 83).

**Границы:**
- **START** = интро «The Colony of the Virgin Islands, a British colony situated in the Caribbean Sea…» + heading-block «BRITISH COLONY»/«STANDARD COINAGE» (mid-p220). Running-header «BRITISH VIRGIN ISLANDS 219» — NOISE_RE фильтрует.
- **END** = Brunei-интро «Negara Brunei Darussalam (Brunei, Adobe of Peace)…» (p234). NOISE_RE дополнен BRUNEI-альтернативой («BRUNEI 233»).
- **MINT/PROOF SETS блок BVI** (KM# 341–344 / 341a–344a, MS12/PS20) — артефакт экстракции: физически после BRUNEI-хедера, но ссылки на BVI-номера. Fake-марки STRICT_RE отбрасываются DENOM_KEEP_RE (denom='- 344 65.00…' без DOLLAR); **real KM#341–344a захвачены** как отдельные чанки (Diamond Wedding Anniversary, p226). assert dropped == {'341','341a'} ✓.
- Итог: **288 BVI-чанков**, denom-dropped=2 (fake), ambiguous=0.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=47**: Cu-Ni ×37 (вкл. KM#A475 — A-префикс), Nickel ×1 (KM#449, Eiffel Tower 80.6×37.4 mm), Bronze ×2 (KM#278/380), Titanium ×4 (KM#284/447/454/475 — титан НЕ precious по regex), Cu-Ni gilt ×1 (KM#405 → «медно-никелевый сплав, позолоченный», конвенция r50), Cu-Ni 10 DOLLARS ×2 (KM#424/425). EXPECTED_CIRC — точное множество из 47 refs (manual validation против probe-дампа).
- **comm=241**: precious silver/gold/bimetallic ИЛИ genuine Subject. Rule-check assert: каждый non-circ чанк precious ИЛИ имеет Subject/Series ✓.

**КЛЮЧЕВЫЕ решения раунда:**
1. **bi/tri-metallic титановые сплавы (5 chunks)** — ru_metal переработан: `constituents_ru` извлекает компоненты в SOURCE order (+ titanium в словаре); bm-regex терпит проба-префикс (`^(?:\d[\d.]*\s+)?bi-?metallic…`). Результаты: KM#340 «0.9999 Bi-Metallic Silver center in Gold ring» → «биметалл: серебро в центре, золото в кольце»; KM#285 «Bi-Metallic .990 Titanium 2g center in .9999 Gold 9g ring» → «биметалл: титан в центре, золото в кольце»; KM#399 «Bi-Metallic Gold and Titanium» → «биметалл: золото и титан»; KM#388/389 «Bi-Metallic Titanium and gold» → «биметалл: титан и золото»; KM#400 «Tri-Metallic Silver, Gold and Titanium» → «триметалл: серебро, золото и титан».
2. **Дробные номиналы** (KM#429 «1.50 DOLLAR», KM#269.1/269.2 «2.50 DOLLARS») — ru_denom: русская запятая + gen.singular → «1,50 доллара»/«2,50 доллара»; en verbatim («1.50 dollar», «2.50 dollars»).
3. **A-префикс refs** (KM#A474 5 DOLLARS silver, KM#A475 DOLLAR Cu-Ni Pink Flamingo) — genuine convention SCOWC; STRICT_RE `[A-Z]?\d+` захватывает ✓.
4. **Доллар — masc-склонение regular**: доллар/доллара/долларов («2 доллара», «5 долларов», «100 долларов»); bare «DOLLAR» → «доллар». en = verbatim lowercased.

**Темы (64 unique):** Sir Francis Drake/Raleigh, Queen's Golden Jubilee ×12, Teddy Bear Centennial, Princess Diana, September 11 2001 ×8, Queen Mother Series ×9, Kennedy Assassination, Olympics/Bejing Olympics/XXVII-XXVIII Olympic Games, Powered Flight Centennial, Concorde ×2 варианта, RMS Titanic Remembered ×3, Jamestown 400th ×7, Columbus 500th, John F. Kennedy ×4, Abraham Lincoln, Mozart, Birth of Prince George ×4, Peanuts ×4, Royal Wedding, Longest Reigning Monarch, H.R.H Princess Charlotte, WWI ×6, Nelson/Trafalgar ×3 варианта, Caesar Augustus, Elgin Marbles, Birth of Venus, Orient Express, Husdon locomotive, Panama Canal, Romanov Dynasty ×3, Valentine's day, Year of the Dragon, tree frog, color photography, Naval Aviation, Act of Union, Diana 10th anniversary ×2 варианта… Без Subject (precious): 68 записей → series_en delta +173.

**Опечатки/варианты источника verbatim:** «Bejing Olympics» (×6), «Royal Husdon Steam Locomotive», «Hans Christian Anderson's» vs «Andersen's» (оба варианта — разные монеты), «Nelson's Victory» vs «Nelson's victory». Ligature-repair: «¿ rst book» → «first book» (KM#399/400 Subject) ✓. Notes='' (convention), mints=[] (PM не извлекается).

**Металлы (ru/en):** Cu-Ni «медно-никелевый сплав (мельхиор)» ×~150, silver «серебро» ×~95 (0.925/0.999/0.9167/bare), gold «золото» ×~77 (0.500/0.750/0.925/0.999/0.9999/bare), titanium «титан» ×9, bronze «бронза» ×4 (incl. patina-варианты verbatim en), nickel «никель» ×1, copper «медь» ×1 (KM#429), gilt ×2, bi/tri ×5. en = source verbatim («0.925 Silver», «0.9999 Gold», «Bronze with antique patina», «Copper-Nickel gilt»).

**Годы:** 2002–2015; KM#371 диапазон «2009—2010» (format_years). U+00C0/U+00BF leaks = 0. bad-empty = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** Probe (_r59_probe_bvi.py) + verify2 (_r59_verify2.py): все edge-cases подтверждены по raw-дампу (KM#449 Nickel, KM#429 Copper, KM#380 Bronze-with-patina без grams, KM#381 bare Silver, KM#470 diamonds+gemstones, Ti-сплавы). БЕЗ Rev-enrichment (r41).

**`british_virgin_islands.json`** (288 записей: **47 оборотных + 241 памятных**). Тиражи не хранятся → notes='' у всех; series/series_en = 64 тем.

**Валидация (`_r59_build_bvi.py`):** BVI circ=47/comm=241 (MATCH с probe); EXPECTED_CIRC — 47 refs точное множество; chunks=288; dropped={'341','341a'} assert; rule-check (non-circ ⇒ precious ИЛИ Subject); ambiguous={}; leaks=0; bad-empty=0; JSON re-parse OK.

**Покрытие:** 12132/12818 (94%, 86 стран) → **+288 записей = 12420/13106 (94%), 87 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only, const). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=87 entries=13106 errors=0` (en-поля: nominal=12734, series=7081, metal=11880), exit=0. Дельты согласованы: +288 entries/nominal_en/metal_en, **+173 series_en** (= 241 comm − 68 precious без Subject), +1 страна. Файл скопирован в bin-копии справочников (по 87 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12420/13106 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BRUNEI (печатная 233, PDF p234+)**: следующий кандидат. Интро «Negara Brunei Darussalam…» + «TITLES»/«RULERS» (Sultan Hassanal Bolkiah, 1967-) + «SULTANATE»/«DECIMAL COINAGE» (100 Sen = 1 Dollar Ringgit). KM#34+ SEN/DOLLARS; Cu Clad Steel/Brass/Cu-Ni circulated + silver/gold commem (Sultan themes: Independence, 60th Birthday, Zodiac…). END = Bulgaria-интро (печатная 234).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 58)

### ✅ Round 58: BRITISH INDIAN OCEAN TERRITORY из SCOWC 2001-Date (text-layer, НЕ OCR) → **12132/12818 (94%)**, 86 стран, integrity 0 — 17 записей (1 оборотная + 16 памятных)

**Выбор кандидата:** BRITISH INDIAN OCEAN TERRITORY (pdf p219–220, печатная 218–219) — следующий по порядку страниц после BRITISH ANTARCTIC TERRITORY.

**Границы (БЕЗ стандартного интро):**
- **START** = «TERRITORY» + «DECIMAL COINAGE» heading-block (p219, строка после BAT KM#3 20 POUNDS gold — r57 tail). Running-header p219 «218 BRITISH ANTARCTIC TERRITORY» — NOISE_RE фильтрует.
- **END** = BVI-интро «The Colony of the Virgin Islands, a British colony situated in the Caribbean Sea…» (mid-p220). Running-header p220 «BRITISH VIRGIN ISLANDS 219» — NOISE_RE дополнен VIRGIN-альтернативой. Печатные страницы 218–219 (PDF − 1).
- Итог: **17 BIOT-чанков** (KM#1/1a на p219 + KM#2–9a на p220), denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=1**: KM#1 (Cu-Ni 2 POUNDS, Arms with supporters, 2009) — базовый металл без Subject.
- **comm=16**: silver 0.925 ×9 (KM#1a/2/3a/4a/5a/6a/7a/8a/9a; KM#2 = silver w/ glass insert sea turtle, no Subject → precious) ИЛИ Cu-Ni с Subject ×7 (KM#3–9).

**КЛЮЧЕВОЕ решение раунда (ligature-repair в Subject):**
- **KM#8 «The Drive, ¿ rst anniversary»** — U+00BF ligature-артефакт В Subject → существующий repair `¿\s*`→'fi' даёт «The Drive, first anniversary» ✓. Проверка: leaks=0.
- **ВАЖНО**: KM# refs BIOT (1/1a/2–9a) КОЛЛИДИРУЮТ с BAT по номеру — разные issuer-файлы (british_antarctic_territory vs british_indian_ocean_territory), коллизий в данных нет.

**ru-номиналы:** «2 фунта» (фунт masc-склонение — наследие r57). en = verbatim lowercased («2 pounds»).

**Темы (15):** First commemorative coin, Engagement ×2, Royal Wedding ×2, Prince Philip 90th Birthday ×2, Life of Queen Elizabeth II ×2, Elizabeth II 60th Anniversary as Queen/of reign, The Drive first anniversary, Wedding 1st Anniversary, Coronation of QE II ×2. Без Subject: KM#2 (silver glass insert) → series_en delta +15.

**Металлы (ru/en):** «серебро» ×9 («0.925 Silver» verbatim en), «медно-никелевый сплав (мельхиор)» ×8 (KM#1 circ + 7 comm Cu-Ni).

**Годы:** plain Gregorian в начале строки (PM mint mark не мешает YEAR_RE: «2009 PM ————12.5017.50»). Диапазон 2009–2013. U+00C0/U+00BF leaks = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатка источника «Dutchess of Cambridge» (KM#8a Rev) — не извлекается (Rev не в fields); notes='' (convention раундов), mints=[] (PM не извлекается).

**`british_indian_ocean_territory.json`** (17 записей: **1 оборотная + 16 памятных**). Тиражи не хранятся → notes='' у всех; series/series_en = 15 тем.

**Валидация (`_r58_build_biot.py`):** BIOT circ=1/comm=16 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC={'1'}, EXPECTED_COMM — 16 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 12115/12801 (94%, 85 стран) → **+17 записей = 12132/12818 (94%), 86 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=86 entries=12818 errors=0` (en-поля: nominal=12446, series=6908, metal=11592), exit=0. Дельты согласованы: +17 entries/nominal_en/metal_en, **+15 series_en** (= 15 тем), +1 страна. Файл скопирован в bin-копии справочников (по 86 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12132/12818 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BRITISH VIRGIN ISLANDS (p220+)**: следующий кандидат. Интро «The Colony of the Virgin Islands…» mid-p220 + «BRITISH COLONY»/«STANDARD COINAGE» + KM#180+ DOLLAR series (Sir Francis Drake 2002…). Секция длинная — recon первой.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 57)

### ✅ Round 57: BRITISH ANTARCTIC TERRITORY из SCOWC 2001-Date (text-layer, НЕ OCR) → **12115/12801 (94%)**, 85 стран, integrity 0 — 27 записей (5 оборотных + 22 памятных)

**Выбор кандидата:** BRITISH ANTARCTIC TERRITORY (pdf p218–219, печатная 217–218) — следующий по порядку страниц после BRAZIL.

**Границы (БЕЗ стандартного интро — territory-секции без интро-абзаца):**
- **START** = «BRITISH TERRITORY» + «DECIMAL COINAGE» heading-block (p218, строка после Brazil KM#670 20 REAIS — r56 tail). Running-header p218 top «BRITISH ANTARCTIC TERRITORY 217» — NOISE_RE фильтрует.
- **END** = «TERRITORY» + «DECIMAL COINAGE» heading-block BIOT (p219, после KM#3 20 POUNDS gold). Running-header p219 «218 BRITISH ANTARCTIC TERRITORY» — NOISE_RE фильтрует. Печатные страницы 217–218 (PDF − 1).
- **ВАЖНО**: heading-block'ы в дампе фрагментированы («BRITISH TERRITORY», «TERRITORY» — слова потеряны при экстракции); порядок определяется их позицией + TOC (BAT=217, BIOT=218, BVI=219 печатные).
- Итог: **27 BAT-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject, механическое применение):**
- **circ=5**: KM#10/11/13/16 (Cu-Ni 2 POUNDS w/o Subject) + **KM#16b Titanium** (титан НЕ precious по regex r47). Примечание: BAT фактически = collector issues без циркуляции, но механическое правило сохранено для консистентности со всеми раундами.
- **comm=22**: silver 0.925 ×10 (KM#1a/5a/10a/11a/12a/13a/14a/15a/16a/17a), gold 0.9999 ×2 (KM#2 4 POUNDS, KM#3 20 POUNDS) ИЛИ genuine Subject ×14 (KM#1 Letters Patent, 5 Antartic treaty, 6 Scott's Terra Nova, 8/8a Diamond Jubilee, 9 Emperor Pengiun, 12/12a Trans-Antlantic Expedition, 14/14a Shackelton, 15/15a Moby Dick, 17/17a QE II 90th Birthday).

**КЛЮЧЕВОЕ решение раунда (titanium):**
- **KM#16b «0.990 Titanium 0.3183 oz. Blue»** — titanium ОТСУТСТВОВал в mm-regex → билдер упал бы на `assert c['metal']`. Добавлено: альтернатива `Titanium` в mm-regex + `('titanium', 'титан')` в translate_metal_ru (перед generic nickel/copper). oz-split (строка 74) обрезает «0.3183 oz. Blue» → metal='0.990 Titanium' → ru «титан», en verbatim.
- **KM#8a «0.925 Copper-Nickel»** — странная проба у Cu-Ni (источник); core-стрип префикса → «медно-никелевый сплав (мельхиор)», en verbatim «0.925 Copper-Nickel».

**ru-номиналы:** **фунт — masc-склонение regular**: «2 фунта», «4 фунта», «20 фунтов» (фунт/фунта/фунтов через ru_plural). en = verbatim lowercased («2 pounds», «4 pounds», «20 pounds»).

**Темы (14):** Letters Patent, Antartic treaty [sic], Scott's Terra Nova Expedition, Diamond Jubilee - Queen Elizabeth Land ×2, Emperor Pengiun [sic], Centennary of the Imperial Trans-Antlantic Expedition ×2 [sic], Shackelton's Imperial Trans-Antarctic Expedition ×2 [sic], 165th Anniversary - Moby Dick ×2, 90th Birthday - QE II ×2. Без Subject: KM#1a/5a/10a/11a/13a/16a (серебро), KM#2/3 (золото) → series_en delta +14.

**Металлы (ru/en):** «медно-никелевый сплав (мельхиор)» ×14 (вкл. KM#8a), «серебро» ×10, «золото» ×2, «титан» ×1. en = source verbatim («0.925 Silver», «0.9999 Gold», «0.990 Titanium», «0.925 Copper-Nickel»).

**Годы:** plain Gregorian в начале строки (KM#1 «2008 Est. 50000» — Est. prefix не мешает YEAR_RE). Диапазон 2008–2016. U+00C0/U+00BF leaks = 0 («ice À ow» KM#6 Rev — не извлекается).

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатки/артефакты источника verbatim: «Antartic treaty», «Emperor Pengiun», «Centennary», «Trans-Antlantic», «Shackelton», «boundries» (в темах не встречается), hyphenation-артефакт KM#14a «Trans- Antarctic» (перенос строки в Subject). Notes='' (convention раундов), mints=[] (PM mint mark не извлекается).

**`british_antarctic_territory.json`** (27 записей: **5 оборотных + 22 памятных**). Тиражи не хранятся → notes='' у всех; series/series_en = 14 тем.

**Валидация (`_r57_build_bat.py`):** BAT circ=5/comm=22 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 5 refs, EXPECTED_COMM — 22 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 12088/12774 (94%, 84 стран) → **+27 записей = 12115/12801 (94%), 85 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=85 entries=12801 errors=0` (en-поля: nominal=12429, series=6893, metal=11575), exit=0. Дельты согласованы: +27 entries/nominal_en/metal_en, **+14 series_en** (= 14 тем), +1 страна. Файл скопирован в bin-копии справочников (по 85 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12115/12801 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BRITISH INDIAN OCEAN TERRITORY (p219–220)**: следующий кандидат. Heading-block «TERRITORY»/«DECIMAL COINAGE» (p219, L30871); KM#1/1a (p219) + KM#2–9a 2 POUNDS (p220, до BVI-интро). END = BVI-интро «The Colony of the Virgin Islands…» (mid-p220). **ВАЖНО**: KM# refs BIOT (1/1a/2–9a) КОЛЛИДИРУЮТ с BAT по номеру — разные issuer-файлы, коллизий нет.
- **BRITISH VIRGIN ISLANDS (p220+)**: интро «The Colony of the Virgin Islands…» + «BRITISH COLONY»/«STANDARD COINAGE» + KM#180+ DOLLAR series (Sir Francis Drake…).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 56)

### ✅ Round 56: BRAZIL из SCOWC 2001-Date (text-layer, НЕ OCR) → **12088/12774 (94%)**, 84 стран, integrity 0 — 83 записи (8 оборотных + 75 памятных)

**Выбор кандидата:** BRAZIL (pdf p215–218, печатная 214–217) — следующий по порядку страниц после BOTSWANA. Самый крупный раунд с r47 (83 чанка).

**Границы (четырёхстраничный диапазон p215–218):**
- p215 сверху = «214 BOTSWANA» header + **BOTSWANA tail** (KM#30/37 — сделан в r55). Brazil-интро mid-p215 «The Federative Republic of Brazil, which comprises half the continent of South America…».
- **END** = «BRITISH TERRITORY» heading-block (p218, строка после KM#670 20 REAIS) + «DECIMAL COINAGE»; BAT-контент (KM#1/1a/5 2 POUNDS Elizabeth II, KM#5 Antartic treaty) исключён. У BAT НЕТ стандартного интро — граница определяется heading-block'ом.
- **КРИТИЧНО**: p218 top = «BRITISH ANTARCTIC TERRITORY 217» running-header, но содержимое p218 = Brazil (KM#700–670) до END-маркера — header ВНУТРИ сегмента; NOISE_RE дополнен отдельной альтернативой `BRITISH\s+ANTARCTIC\s+TERRITORY\s+\d{2,4}`. Печатные страницы 214–217 (PDF − 1).
- Итог: **83 Brazil-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=8**: KM#647/648 (Copper Plated Steel), 649.2/650 (Bronze Plated Steel), 651 (Cu-Ni), 651a/683 (Stainless; 683 = mule w/o Subject — «Note: Mule with the reverse for the 5 centavos coin on the 50 centavos planchet» не извлекается, convention notes=''), 652a (Bi-Metallic base) — все без Subject.
- **comm=75**: silver 0.925/0.999 ×37 («серебро»), gold 0.900 ×10 («золото»), Cu-Ni с Subject ×8 (KM#672/675/691–696 — FIFA/Pan-American темы), Bi-Metallic base с Subject ×20 (KM#656/668/679/687–690 Bronze-ring, KM#704–711/723–727 Brass-ring).
- Numeric mintages (сотни миллионов у центаво) — НЕ сигнал классификации (r47).

**КЛЮЧЕВОЕ решение раунда (DENOM_KEEP_RE):**
- **Явная альтернатива `CENTAVO|REAL|REAIS`**: «REAIS» НЕ содержит подстроку «REAL» (R-E-A-**I**-S vs R-E-A-L) — первая попытка `(?:CENTAVO|REAL)` отфильтровала 55 REAIS-чанков, вторая `(?:CENTAVO|REAI)` отфильтровала 21 bare-REAL. Исправлено явной альтернативой.
- **ru-номиналы**: центаво — несклоняемое заимствование на -о (прецедент Bolivia r53): «центаво», «5/10/25/50 центаво». реал — masc-склонение regular: «реал» (bare=1), «2 реала», «5/10/20 реалов». en = verbatim lowercased.

**Темы (72):** FIFA Centennial, 2014 FIFA World Cup (Brazil/Brasil — verbatim разнобой источника), Olympics and Paralympics - 2016 Brazil, 2016 Summer Olympics - Brazil, UNESCO World Heritage Sites (Brasilia/Ouro Preto/Goiás/Diamantina/São Luís/Olinda/Salvador), Centennial серии (Drummond/Kubitschek/Portinari/Ary Barroso), Pan-American Games XV, Olympic Flag Delivery и др. Без Subject: KM#663 (серебро, piano player), KM#659/660 (золото, портреты) → series_en delta +72.

**Металлы (ru/en):** circ — «сталь, плакированная медью» ×2, «сталь, плакированная бронзой» ×2, «медно-никелевый сплав (мельхиор)» ×1, «нержавеющая сталь» ×2, bm Bronze-ring ×1; comm — «серебро» ×37, «золото» ×10, «мельхиор» ×8, bm Bronze-ring ×7, bm Brass-ring ×13 («латунированная сталь в кольце» — конвенция azerbaijan/rwanda/seychelles). Пробы «0.925 Silver»/«0.999 Silver»/«0.900 Gold» → core-стрип цифр → «серебро»/«золото»; en = source verbatim.

**Годы:** plain Gregorian + **ND(2002)/ND(2003) скобочные годы** (YEAR_RE `\(\s*` альтернатива — KM#657/660/665). Диапазон 2001–2017. KM#651a — пропуск 2004 → comma-list (не consecutive range). U+00C0/U+00BF leaks = 0 («À ag»/«¿ ghting»/«ButterÀ y» — только в Obv/Rev, не извлекаются; ¿-лигатура в KM#711 «Judokas ¿ ghting» — в Obv).

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатки/артефакты источника verbatim: «50 th Anniversary of Central Bank» (KM#723), «Foundling of the Pilar Vila Rica» (KM#678 — Founding), «Pan- American Games XV» (KM#673 — hyphenation-артефакт переноса строки), «Cándido Con Portinari» (KM#665), «Brasil»/«Brazil» разнобой в темах FIFA. Notes источника (mule KM#683, Edge Lettering «BRASIL ORDEM E PROGRESSO») — не извлекаются (convention: notes='').

**`brazil.json`** (83 записи: **8 оборотных + 75 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] ((a) Paris privy, B Bahia — не извлекаются). series/series_en = 72 темы.

**Валидация (`_r56_build_brazil.py`):** brazil circ=8/comm=75 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 8 refs, EXPECTED_COMM — 75 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 12005/12691 (94%, 83 стран) → **+83 записи = 12088/12774 (94%), 84 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=84 entries=12774 errors=0` (en-поля: nominal=12402, series=6879, metal=11548), exit=0. Дельты согласованы: +83 entries/nominal_en/metal_en, **+72 series_en** (= 72 темы), +1 страна. Файл скопирован в bin-копии справочников (по 84 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12088/12774 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BRITISH ANTARCTIC TERRITORY (p218+)**: следующий кандидат. БЕЗ стандартного интро — граница по «BRITISH TERRITORY»/«DECIMAL COINAGE» heading-block; KM#1/1a (2 POUNDS, Elizabeth II), KM#5 (2 POUNDS, Subject «Antartic treaty» — опечатка источника). Далее British Indian Ocean Territory (p218+), British Virgin Islands (p219+)…
- **ВАЖНО**: running-headers в дампе ненадёжны — порядок стран определяется интро-текстом/heading-block'ами, не заголовками.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 55)

### ✅ Round 55: BOTSWANA из SCOWC 2001-Date (text-layer, НЕ OCR) → **12005/12691 (94%)**, 83 стран, integrity 0 — 14 записей (13 оборотных + 1 памятная)

**Выбор кандидата:** BOTSWANA (pdf p214–215, печатная 213–214) — следующий по порядку страниц после BOSNIA AND HERZEGOVINA.

**Границы (двухстраничный диапазон p214–215):**
- p214 сверху = «BOTSWANA 213» header + **BOSNIA tail** (KM#117–120 FENINGA/KONVERTIBLE MARKA — сделан в r54). Botswana-интро mid-p214 «The Republic of Botswana (formerly Bechuanaland), located in south central Africa between Namibia and Zimbabwe…».
- **END** = Brazil-интро «The Federative Republic of Brazil, which comprises half the continent of South America…» (p215). Хедер «214 BOTSWANA» (p215 top) — внутри сегмента; NOISE_RE фильтрует. Печатные страницы 213–214 (PDF − 1).
- Итог: **14 Botswana-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **ВСЕ металлы Botswana базовые** (Copper Plated Steel, Nickel Plated Steel, Brass Plated Steel, Nickel-Brass, Bi-Metallic) — precious НЕТ (нет gold/silver/platinum/palladium).
- **circ=13**: KM#26/31 (5 THEBE), 27/32 (10 THEBE), 28/33 (25 THEBE), 29/34 (50 THEBE), 24/35 (PULA), 36 (2 PULA), 30/37 (5 PULA) — базовый металл без Subject.
- **comm=1**: KM#25a «2 PULA» (Brass Plated Steel, 2004–2005) с genuine Subject «Wildlife» → comm (прецедент Belize KM#136/139, Bermuda KM#124).
- Numeric mintages отсутствуют у всех чанков; bare «Bi-Metallic» (KM#37) — НЕ precious-сигнал.

**КЛЮЧЕВОЕ решение раунда (латунированная сталь):**
- **НЕ добавлялась новая запись** в translate_metal_ru: «brass plated steel» → «латунированная сталь» уже существует в таблице и используется в закоммиченных данных (azerbaijan ×3, barbados ×1, rwanda ×4, seychelles ×2) — конвенция сохранена ради согласованности; альтернатива «сталь, плакированная латунью» отклонена.
- **Bi-Metallic «center in ring»** (KM#36 «Nickel plated steel center in Brass plated steel ring», KM#30 «Copper-Nickel center in Brass ring») — существующая bm-ветка; bare «Bi-Metallic» без состава (KM#37) → «биметалл».

**ru-номиналы:** **тебе — несклоняемое заимствование на -е** («5/10/25/50 тебе», как «метро»); **пула — fem-склонение regular 2nd declension**: «пула» (bare=1), «2 пулы», «5 пул». en = verbatim lowercased («5 thebe», «pula», «2 pula», «5 pula»).

**Темы (1):** KM#25a «Wildlife» (+1 series_en). Остальные 13 без Subject.

**Металлы (ru/en):** «никелированная сталь» ×7, «сталь, плакированная медью» ×1 (KM#26), «латунированная сталь» ×3 (KM#35/25a + KM#36 кольцо), «никелевая латунь» ×1 (KM#24), bm-комбинации ×2 (KM#36/30), «биметалл» ×1 (KM#37). en = source verbatim («Bi-Metallic Nickel plated steel center in Brass plated steel ring» и т.д.).

**Годы:** plain Gregorian в начале строки; KM#36 «(2013)» — скобочный год захвачен YEAR_RE (`\(\s*` альтернатива). Диапазон 2001–2013. U+00C0/U+00BF leaks = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатка источника «Gernnbok» (KM#32 Rev — вероятно Gerenuk/Gemsbok) — verbatim в описании; notes='' (convention раундов), mints=[] (B - Berne mint mark не извлекается).

**`botswana.json`** (14 записей: **13 оборотных + 1 памятная**). Тиражи не хранятся → notes='' у всех; series/series_en = 1 тема («Wildlife»).

**Валидация (`_r55_build_botswana.py`):** botswana circ=13/comm=1 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 13 refs, EXPECTED_COMM={'25a'}); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11991/12677 (94%, 82 стран) → **+14 записей = 12005/12691 (94%), 83 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=83 entries=12691 errors=0` (en-поля: nominal=12319, series=6807, metal=11465), exit=0. Дельты согласованы: +14 entries/nominal_en/metal_en, **+1 series_en** (= 1 тема «Wildlife»), +1 страна. Файл скопирован в bin-копии справочников (по 83 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **12005/12691 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BRAZIL (p215+)**: следующий кандидат. Интро «The Federative Republic of Brazil…» mid-p215; CENTAVOS + REAL; хедеры «BRAZIL 215»/«215 BRAZIL» фильтровать NOISE_RE. MINT MARKS: (a) Paris privy marks, B Bahia.
- **ВАЖНО**: running-headers в дампе ненадёжны — порядок стран определяется интро-текстом, не заголовками.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 54)

### ✅ Round 54: BOSNIA AND HERZEGOVINA из SCOWC 2001-Date (text-layer, НЕ OCR) → **11991/12677 (94%)**, 82 стран, integrity 0 — 7 записей (7 оборотных + 0 памятных)

**Выбор кандидата:** BOSNIA AND HERZEGOVINA (pdf p213–214, печатная 212–213) — следующий по порядку страниц после BOLIVIA.

**Границы (двухстраничный диапазон p213–214):**
- p213 сверху = «212 BOLIVIA» header + **BOLIVIA tail** (KM#202–219 — сделан в r53). Bosnia-интро mid-p213 «The Republic of Bosnia and Herzegovina borders Croatia to the north and west, Serbia to the east…».
- **КРИТИЧНО**: p214 top = «BOTSWANA 213» header, но его содержимое — Bosnia (KM#117/118/119/120 FENINGA/KONVERTIBLE MARKA), НЕ Botswana — заголовок ВНУТРИ сегмента; NOISE_RE фильтрует. Running-headers ненадёжны: порядок определяется интро-текстом.
- **END** = Botswana-интро «The Republic of Botswana (formerly Bechuanaland)…» (p214). Печатные страницы 212–213 (PDF − 1).
- Итог: **7 Bosnia-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **ВСЕ металлы Bosnia базовые** (Nickel Plated Steel, Copper Plated Steel, Bi-Metallic Cu-Ni/Ni-Brass) — precious НЕТ (нет gold/silver/platinum/palladium), Subject НЕТ.
- **circ=7 / comm=0** — полностью оборотная секция (KM#121/115/116/117 FENINGA, KM#118/119/120 KONVERTIBLE MARKA).
- **Numeric mintages у FENINGA** (20 000 000 / 10 000 000 / 5 000 000 и т.д.) — НЕ сигнал классификации (r47: precious ИЛИ Subject, НЕ mintage).

**КЛЮЧЕВОЕ решение раунда (ru-номиналы):**
- **KONVERTIBLE MARKA → «конвертибельная марка»** с согласованием прилагательного и существительного: 1 → «конвертибельная марка», 2 → «2 конвертибельные марки», 5 → «5 конвертибельных марок» (марка fem: марки/марок через ru_plural).
- **FENINGA → «фенинга» несклоняемо** (форма инвариантна): «5/10/20/50 фенинга». en = verbatim lowercased («5 feninga», «konvertible marka», «2 konvertible marka»).

**Металлы (ru/en):** «никелированная сталь» ×2 (KM#121/118), «сталь, плакированная медью» ×3 (KM#115/116/117 Copper Plated Steel), «биметалл: медно-никелевый сплав (мельхиор) в центре, никелевая латунь в кольце» ×1 (KM#119), «биметалл: никелевая латунь в центре, медно-никелевый сплав (мельхиор) в кольце» ×1 (KM#120). bm-ветка «center in ring» — существующая. en = source verbatim.

**Темы:** нет (comm=0, все без Subject) → series_en delta +0.

**Годы:** plain Gregorian в начале строки. Диапазон 2002–2013. U+00C0/U+00BF leaks = 0 (лигатура «À ight»=«flight» в KM#120 Rev — не извлекается).

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Note источника («Requires con¿ rmation» KM#118) — не извлекается в notes (convention раундов: notes='').

**`bosnia_herzegovina.json`** (7 записей: **7 оборотных + 0 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en отсутствуют.

**Валидация (`_r54_build_bosnia.py`):** bosnia circ=7/comm=0 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 7 refs, EXPECTED_COMM=∅); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11984/12670 (94%, 81 стран) → **+7 записей = 11991/12677 (94%), 82 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=82 entries=12677 errors=0` (en-поля: nominal=12305, series=6806, metal=11451), exit=0. Дельты согласованы: +7 entries/nominal_en/metal_en, **+0 series_en** (нет тем), +1 страна. Файл скопирован в bin-копии справочников (по 82 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11991/12677 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BOTSWANA (p214+)**: следующий кандидат. Интро «The Republic of Botswana (formerly Bechuanaland)…» mid-p214; THEBE (5/10/25/50) + PULA (1/2/5); хедеры «BOTSWANA 213» (p214 top — уже отфильтрован в r54), «214 BOTSWANA» (p215 top). KM#25a «2 PULA» имеет Subject «Wildlife» → comm (правило r47).
- **ВАЖНО**: running-headers в дампе ненадёжны — порядок стран определяется интро-текстом, не заголовками.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 53)

### ✅ Round 53: BOLIVIA из SCOWC 2001-Date (text-layer, НЕ OCR) → **11984/12670 (94%)**, 81 стран, integrity 0 — 15 записей (13 оборотных + 2 памятных)

**Выбор кандидата:** BOLIVIA (pdf p212–213, печатная 211–212) — следующий по порядку страниц после BHUTAN.

**Границы (двухстраничный диапазон p212–213):**
- p212 сверху = «BOLIVIA 211» header + **BHUTAN tail** (KM#218/221/235/237/202/204/… NGULTRUM — сделан в r52). Bolivia-интро mid-p212 «The Plurinational State of Bolivia, a landlocked country in west central South America…».
- **ВАЖНО — порядок каталога**: Bolivia → **Bosnia and Herzegovina** (НЕ Botswana). Running-headers в дампе ненадёжны: «BOTSWANA 213» на p214 top не соответствует содержимому (там FENINGA/KONVERTIBLE MARKA = Bosnia). END = Bosnia-интро «The Republic of Bosnia and Herzegovina borders Croatia…» (mid-p213).
- Хедеры «BOLIVIA 211» (p212 top), «212 BOLIVIA» (p213 top) — внутри сегмента, NOISE_RE фильтрует. Печатные страницы 211–212 (PDF − 1).
- Итог: **15 Bolivia-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **ВСЕ металлы Bolivia базовые** (Stainless Steel, Copper Clad Steel, Copper Plated Steel, Bi-Metallic Bronze Plated Steel) — precious НЕТ (нет gold/silver/platinum/palladium).
- **circ=13**: KM#202/213/214 (10¢), 203/215 (20¢), 204/216 (50¢), 205/217 (боливиано), 206.2/218 (2 боливиано), 212/219 (5 боливиано) — базовый металл без Subject.
- **comm=2**: KM#220 «Colorados de Bolivia» и KM#221 «Genoveva Rios» (2 боливиано, Stainless Steel, 2017) — genuine Subject → comm (прецедент Belize KM#136/139, Bermuda KM#124).

**КЛЮЧЕВОЕ решение раунда (plated/clad-сталь):**
- **translate_metal_ru дополнен**: «copper clad steel» → «сталь, плакированная медью» (KM#213 — иначе обрезалось бы до «сталь»); «bronze plated steel» → «сталь, плакированная бронзой» (KM#212/219 центр). Обе записи вставлены ПЕРЕД generic «steel»/«bronze»/«copper» в таблице.
- **Bi-Metallic «center in ring»** (KM#212/219 «Bronze Plated Steel center in Stainless Steel ring») — ловится существующей bm-ветвью ru_metal → «биметалл: сталь, плакированная бронзой в центре, нержавеющая сталь в кольце».

**Темы (2):** KM#220 «Colorados de Bolivia», KM#221 «Genoveva Rios». Остальные 13 без Subject → series_en delta +2.

**Металлы (ru/en):** «нержавеющая сталь» ×11, «сталь, плакированная медью» ×2 (KM#213 Copper Clad Steel, KM#214 Copper Plated Steel), «биметалл: сталь, плакированная бронзой в центре, нержавеющая сталь в кольце» ×2 (KM#212/219). en = source verbatim («Stainless Steel», «Copper Clad Steel», «Bi-Metallic Bronze Plated Steel center in Stainless Steel ring»).

**ru-номиналы:** **центаво/боливиано — несклоняемые заимствования на -о** (форма инвариантна): «10/20/50 центаво», «боливиано», «2 боливиано», «5 боливиано». en = verbatim lowercased («10 centavos», «boliviano», «2 bolivianos», «5 bolivianos»).

**Годы:** plain Gregorian в начале строки. Диапазон 2001–2017 (KM#220/221 = 2017). U+00C0/U+00BF leaks = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Note-строки источника («Slim and round 0 varieties», «Small and large 50 variety», «Increased size») — не извлекаются в notes (convention раундов: notes='').

**`bolivia.json`** (15 записей: **13 оборотных + 2 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = 2 темы.

**Валидация (`_r53_build_bolivia.py`):** bolivia circ=13/comm=2 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 13 refs, EXPECTED_COMM={'220','221'}); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11969/12655 (94%, 80 стран) → **+15 записей = 11984/12670 (94%), 81 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=81 entries=12670 errors=0` (en-поля: nominal=12298, series=6806, metal=11444), exit=0. Дельты согласованы: +15 entries/nominal_en/metal_en, **+2 series_en** (= 2 темы), +1 страна. Файл скопирован в bin-копии справочников (по 81 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11984/12670 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BOSNIA AND HERZEGOVINA (p213+)**: следующий кандидат. Интро «The Republic of Bosnia and Herzegovina borders Croatia…» mid-p213; FENINGA (5/10/20/50) + KONVERTIBLE MARKA (1/2/5); хедер «BOTSWANA 213» на p214 top — фильтровать (но содержимое p214 = Bosnia, НЕ Botswana).
- **ВАЖНО**: running-headers в дампе ненадёжны — порядок стран определяется интро-текстом, не заголовками. Botswana будет позже (проверить при достижении).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 52)

### ✅ Round 52: BHUTAN из SCOWC 2001-Date (text-layer, НЕ OCR) → **11969/12655 (94%)**, 80 стран, integrity 0 — 75 записей (1 оборотная + 74 памятных)

**Выбор кандидата:** BHUTAN (pdf p210–212, печатная 209–211) — следующий по порядку страниц после BERMUDA.

**Границы (мульти-страничный диапазон p210–212):**
- p210 сверху = «BHUTAN 209» header + **BERMUDA tail** (KM#A174/147/155 Shipwrecks gold + PIEDFORT/MINT SETS — сделан в r51). Bhutan-интро mid-p210 «The Kingdom of Bhutan, a landlocked Himalayan country bordered by Tibet and India…».
- **КРИТИЧНО**: p212 top = «BOLIVIA 211» header, но его содержимое — драгметаллы BHUTAN (KM#218/221/235/237/202/204/167/171/… NGULTRUM) — заголовок ВНУТРИ сегмента; NOISE_RE фильтрует. Хедеры «BHUTAN 209» (p210 top), «210 BHUTAN» (p211 top) тоже внутри.
- **END** = Bolivia-интро «The Plurinational State of Bolivia, a landlocked country in west central South America…» (p212). Печатные страницы 209–211 (PDF − 1).
- Итог: **75 Bhutan-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject):**
- **circ=1**: KM#116 NGULTRUM Nickel Plated Steel без Subject (базовый металл, circulating-грейды VF20/XF40/MS60).
- **comm=74**: все precious (gold 0.999/0.9999/0.925/0.585/0.500, silver 0.999/0.925, bi-metallic) ИЛИ с Subject. Numeric mintages у части — НЕ сигнал классификации.

**КЛЮЧЕВОЕ решение раунда (bi-metallic + plated/gilt-металлы):**
- **Bi-Metallic** (KM#171/200 «…Silver … Gold», KM#201 «…Silver with … Steel»): ru_metal расширен bi-металл-ветвью ПЕРЕД silver/gold-ветками → «биметалл: серебро и золото» / «биметалл: серебро и сталь» (извлечение составных металлов, НЕ solid precious).
- **«partially gilt» на серебре** (KM#202/203): mm-regex обрывается на precious-слове «Silver», gilt НЕ захватывается → metal_en='0.999 Silver', ru='серебро' (finish-деталь отброшена, как Bermuda plating-convention).
- **«24Kt plated/plating» на золоте** (KM#225/229/232): обрывается на «Gold» → metal_en='0.585 Gold'/'0.500 Gold', ru='золото'.

**Темы (67):** Buddhist Monastery / Buddha's of the World / Buddhist World Heritage / Wonders of the World (Taj Mahal, Pyramids, Borobudur, Angkor Wat) / Year of the (Snake/Horse/Goat/Dog) / Royal Wedding / Coronation / Olympics / FIFA World Cup / RSPN и т.д. 7 comm без тем (precious-only, нет Subject/Series) + KM#116 circ → series_en delta +67.

**Металлы (ru/en):** золото/серебро (fineness в metal_en, ru без него); «биметалл: серебро и золото» ×2 (KM#171/200), «биметалл: серебро и сталь» ×1 (KM#201); «никелированная сталь» ×1 (KM#116). en = source verbatim («0.999 Gold», «Bi-Metallic 25g .925 Silver with 8g Steel», «Nickel Plated Steel»).

**ru-номиналы:** **нултром** declines (нултром/нултрама/нултромов): все 100+ → «нултромов»; bare NGULTRUM → «нултром». **сертром** declines (1 Sertum = 100 Ngultrums): «5 сертромов», «10 сертромов». en = verbatim lowercased («100 ngultrums»/«500 ngultrum» — источник непоследователен в sing/plur, сохранено).

**Годы:** plain Gregorian в начале строки. Диапазон 2001–2014. Опечатки источника «0.925 Gold» (KM#213), «SERTRUMS» (KM#225) — verbatim (контентные опечатки не исправляются). U+00C0/U+00BF leaks = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41).

**`bhutan.json`** (75 записей: **1 оборотная + 74 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = 67 тем.

**Валидация (`_r52_build_bhutan.py`):** bhutan circ=1/comm=74 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC={'116'}, EXPECTED_COMM — точное множество из 74 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11894/12580 (94%, 79 стран) → **+75 записей = 11969/12655 (94%), 80 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=80 entries=12655 errors=0` (en-поля: nominal=12283, series=6804, metal=11429), exit=0. Дельты согласованы: +75 entries/nominal_en/metal_en, **+67 series_en** (= 67 тем), +1 страна. Файл скопирован в bin-копии справочников (по 80 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11969/12655 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BOLIVIA (p212+)**: следующий кандидат. Интро «The Plurinational State of Bolivia, a landlocked country in west central South America…» mid-p212; хедеры «BOLIVIA 211» (p212 top — уже отфильтрован в r52), «212 BOLIVIA» (p213 top).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 51)

### ✅ Round 51: BERMUDA из SCOWC 2001-Date (text-layer, НЕ OCR) → **11894/12580 (94%)**, 79 стран, integrity 0 — 110 записей (13 оборотных + 97 памятных)

**Выбор кандидата:** BERMUDA (pdf p206–210, печатная 205–209) — следующий по порядку страниц после BENIN.

**Границы (мульти-страничный диапазон p206–210):**
- p206 сверху = «BERMUDA 205» header + **BENIN tail** (KM#83/85/84 — сделан в r50). Bermuda-интро mid-p206 «The Parliamentary British Colony of Bermuda, situated in the western Atlantic Ocean…».
- **КРИТИЧНО**: p210 top = «BHUTAN 209» header, но его содержимое — драгметаллы BERMUDA (KM#172 «Bermuda Quincentennial», F157/F158/F159 Shipwrecks Series gold) — заголовок ВНУТРИ сегмента; NOISE_RE фильтрует. Хедеры «206 BERMUDA»/«BERMUDA 207»/«208 BERMUDA» тоже внутри.
- **END** = Bhutan-интро «The Kingdom of Bhutan, a landlocked Himalayan country…» (p210). Между KM#155 и интро — PIEDFORT + MINT SETS блоки (инартные STRICT_RE: «KM#107-111» без пробела после #). Печатные страницы 205–209 (PDF − 1).
- Итог: **110 Bermuda-чанков**, denom-dropped=0, ambiguous=none.

**Классификация (правило r47 — precious ИЛИ genuine Subject, НЕ mintage):**
- **circ=13**: базовые металлы без Subject — KM#107 CENT Copper Plated Zinc, 107a CENT Copper Plated Steel, 108/109 5/10 центов Copper-Nickel, 110/189/192/195/200/203/206 25 центов Copper-Nickel, 111 доллар Nickel-Brass, 139 доллар Copper-Nickel.
- **comm=97**: все precious (silver 0.925/0.999, gold 0.916/0.918/0.9999, platinum 0.9995/0.999) + KM#124 Copper-Nickel с «Queen's Golden Jubilee» (прецедент Belize KM#136/139). Numeric mintages у части — НЕ сигнал классификации.

**Темы (80):** 74 Subject («Shipwreck Series», имена кораблей Sea Venture/Mary Celestia/The Constellation/The North Carolina/Pollockshields/Hunter Galley, «Bermuda Quincentennial», «Queen's Golden Jubilee», Cahow и т.д.) + 6 Series-only (KM#164–169). Остальные 30 без тем → series_en delta +80.

**Металлы (ru/en):** золото/серебро/платина (fineness в metal_en, ru без него); «цинк, плакированный медью» ×1, «сталь, плакированная медью» ×1 (r48 таблица), «медно-никелевый сплав (мельхиор)», nickel-brass. en = source verbatim.

**ru-номиналы:** **цент** declines (цент/цента/центов): 5/10/25 → «центов»; bare CENT → «цент». **доллар** declines (доллар/доллара/долларов): 2/3/4 → «доллара», 5+ → «долларов»; bare DOLLAR → «доллар». en = verbatim lowercased.

**Годы:** plain Gregorian в начале строки. Диапазон 2001–2016. Лигатуры «¿ sh»/«À …» только в Rev-описаниях — не извлекаются; leaks assert = 0.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатки источника «Bermunda»/«Chistobal» в темах — verbatim (лигатурный ремонт исправляет только кодировочные артефакты, не контентные опечатки).

**`bermuda.json`** (110 записей: **13 оборотных + 97 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = 80 тем.

**Валидация (`_r51_build_bermuda.py`):** bermuda circ=13/comm=97 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC — точное множество из 13 refs, EXPECTED_COMM — точное множество из 97 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11784/12470 (94%, 78 стран) → **+110 записей = 11894/12580 (94%), 79 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=79 entries=12580 errors=0` (en-поля: nominal=12208, series=6737, metal=11354), exit=0. Дельты согласованы: +110 entries/nominal_en/metal_en, **+80 series_en** (= 80 тем), +1 страна. Файл скопирован в bin-копии справочников (по 79 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11894/12580 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BHUTAN (p210+)**: следующий кандидат. Интро «The Kingdom of Bhutan, a landlocked Himalayan country…» mid-p210; хедеры «BHUTAN 209» (p210 top — уже отфильтрован в r51), «210 BHUTAN» (p211 top).
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 50)

### ✅ Round 50: BENIN из SCOWC 2001-Date (text-layer, НЕ OCR) → **11784/12470 (94%)**, 78 стран, integrity 0 — 33 записи (0 оборотных + 33 памятных)

**Выбор кандидата:** BENIN (pdf p204–206, печатная 203–205) — следующий по порядку страниц после BELIZE.

**Границы (мульти-страничный диапазон p204–206):**
- p204 сверху = «BENIN 203» header + **BELIZE tail** (KM#138/137 Maya Heartland — сделан в r49). Benin-интро mid-p204 «The Republic of Benin (formerly the Republic of Dahomey), located on the south side of the African bulge…» + PEOPLES REPUBLIC / STANDARD COINAGE.
- **КРИТИЧНО**: p205 top = «204 BENIN» header и p206 top = «BERMUDA 205» header — оба ВНУТРИ сегмента (p206: между KM#82 и KM#83) — NOISE_RE фильтрует. Хвост Benin KM#83/85/84 (1000 FRANCS silver, «ProoÀ ike», 2015–2016) на p206.
- **END** = Bermuda-интро «The Parliamentary British Colony of Bermuda, situated in the western Atlantic Ocean…» (p206). Печатные страницы 203–205 (PDF − 1).
- Итог: **33 Benin-чанков**, denom-dropped=0, ambiguous=none.

**Классификация:** ВСЯ секция = коллекционные выпуски (PF63/PF65-грейды, numeric mintages у части: KM#53/53a=2 500, KM#75=2 500, KM#80/82/83/84/85=5 000) → **circ=0 / comm=33** (прецедент belarus.json circ=0).

**КЛЮЧЕВОЕ решение раунда (plated/gilt-металлы):**
- **KM#53a «Copper-Nickel gilt»** — НЕ ловится is_precious (нет слов gold/silver; «gilt» ≠ «gold») → без сигнала 'gilt' ложно ушла бы в circulating. Добавлено: `is_commemorative = precious ИЛИ 'gilt' ИЛИ Subject`.
- **KM#53 «Copper-Nickel Silver plated»** и **KM#74/75/76 «Silver Plated Base Metal»** — ловятся is_precious (слово 'silver'), но ru_metal без доработки вернул бы «серебро» (ложь: это не сплошное серебро). Добавлены ветки: 'silver plated' + 'base metal' → «основной металл, плакированный серебром»; 'silver plated' (без base metal) → «медно-никелевый сплав, плакированный серебром»; 'gilt' → «медно-никелевый сплав, позолоченный».
- **mm-regex расширен**: альтернатива `Silver\s+Plated\s+Base\s+Metal` добавлена ПЕРЕД bare `Silver` — иначе KM#74/75/76 metal обрезался бы до «Silver» (потеря plating-информации). Теперь полный capture «Silver Plated Base Metal».

**Темы (4 Subject):** KM#74 «Man in space» (Gagarin), KM#72 «W.A. Mozart», KM#60 «Sir Francis Drake and the Golden Hind», KM#73 «Cannabis». Остальные 29 без Subject → series отсутствует (+4 series_en).

**Металлы (ru/en):** серебро ×28 (0.999/0.925/Silver — fineness в metal_en, ru без него); «медно-никелевый сплав, плакированный серебром» ×1 (KM#53); «медно-никелевый сплав, позолоченный» ×1 (KM#53a); «основной металл, плакированный серебром» ×3 (KM#74/75/76). en = source verbatim («0.999 Silver», «Copper-Nickel Silver plated», «Copper-Nickel gilt», «Silver Plated Base Metal»).

**ru-номиналы:** **франк** declines (франк/франка/франков): 100/500/1000 → «франков». **«100 CFA FRANCS» → «100 франков КФА»** (КФА инвариантно). en = verbatim lowercased («100 cfa francs», «100 francs», «500 francs», «1000 francs»).

**Годы:** plain Gregorian в начале строки (без AH). Диапазон 2001–2016. «ProoÀ ike» (=«Proof-like») в date-строках KM#74/80/82/83/84/85 — À-лигатура НЕ извлекается (только год). KM#83/85=2015, KM#84=2016.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Опечатки источника «Naitonal arms» (KM#68/81 Obv) — не извлекаются. U+00C0/U+00BF leaks = 0.

**`benin.json`** (33 записи: **0 оборотных + 33 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = 4 темы.

**Валидация (`_r50_build_benin.py`):** benin circ=0/comm=33 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC=∅, EXPECTED_COMM — точное множество из 33 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: франков КФА ×2, франков ×31 (=33). Metal-census: серебро ×28, плакированные серебром мельхиор/основной металл ×4, позолоченный ×1 (=33).

**Покрытие:** 11751/12437 (94%, 77 стран) → **+33 записи = 11784/12470 (94%), 78 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=78 entries=12470 errors=0` (en-поля: nominal=12098, series=6657, metal=11244), exit=0. Дельты согласованы: +33 entries/nominal_en/metal_en, **+4 series_en** (= 4 темы), +1 страна. Файл скопирован в bin-копии справочников (по 78 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11784/12470 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BERMUDA (p206+)**: следующий кандидат. Интро «The Parliamentary British Colony of Bermuda…» mid-p206; KM#107 CENT Copper Plated Zinc с NUMERIC mintages (1 600 000 и т.д.) → правило r47 (precious ИЛИ Subject), НЕ mintage (как в Bangladesh). Хедеры «BERMUDA 205/206/207» — фильтровать.
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема. Спилл отложен по политике Armenia/Latvia.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 49)

### ✅ Round 49: BELIZE из SCOWC 2001-Date (text-layer, НЕ OCR) → **11751/12437 (94%)**, 77 стран, integrity 0 — 11 записей (6 оборотных + 5 памятных)

**Выбор кандидата:** BELIZE (pdf p203–204, печатная 202–203). Recon открыл новую секцию: бэклог говорил «BENIN следующий», но по порядку страниц между Belgium-хвостом и Benin-интро лежит **BELIZE** («Belize, formerly British Honduras…» — Maya-тематики KM#134/137/138 подтверждают).

**Границы (мульти-страничный диапазон p203–204):**
- p203 сверху = «202 BELGIUM» header + **BELGIUM tail** (KM#329/346/356 100 EURO gold + MINT SETS + PROOF SETS блоки — STRICT_RE-инартные: «KM#148.1, 149.1», «KM#224-231» без пробела после #; и до START anyway). Belize-интро mid-p203 «Belize, formerly British Honduras, but now a Constitutional Monarchy within the Commonwealth…» + MONETARY SYSTEM «Commencing 1864 / 100 Cents = 1 Dollar» / Mint Marks (b) / COMMONWEALTH / DECIMAL COINAGE.
- **КРИТИЧНО**: p204 сверху = running-header «BENIN 203» ВНУТРИ сегмента (между KM#139 и KM#138) — NOISE_RE `\d{2,4}\s+BENIN` фильтрует. Хвост Belize KM#138 10 DOLLARS + KM#137 250 DOLLARS на p204.
- **END** = Benin-интро «The Republic of Benin (formerly the Republic of Dahomey), located on the south side of the African bulge…» (p204). Печатные страницы 202–203 (PDF − 1).
- Итог: **11 Belize-чанков**, denom-dropped=0, ambiguous=none.

**Классификация:** правило r47 «precious-metal ИЛИ genuine Subject» — итог **circ=6 / comm=5**.
- **Circulating (6)**: KM#33a CENT + KM#34a/KM#115 5 CENTS (Aluminum), KM#36 25 CENTS + KM#37 50 CENTS (Copper-Nickel), KM#99 DOLLAR (Nickel-Brass, 10-sided). Базовый металл, без Subject.
- **Commemorative (5)**: KM#134 DOLLAR «Mayan King» (0.999 Silver, 2002), KM#136 DOLLAR «Central Bank, 30th Anniversary» (Nickel-Brass, 2012), KM#139 2 DOLLARS «30th Anniversary of Indepedence» [sic] (Copper-Nickel, 2011), KM#138 10 DOLLARS «Maya Heartland» (0.925 Silver, 2012), KM#137 250 DOLLARS «Maya Heartland» (0.916 Gold, 2012).

**КЛЮЧЕВОЕ решение раунда (KM#136/139 — базовый металл с Subject):** в отличие от Bahrain r46 (generic «Kingdom» = design-descriptor → circulating), KM#136/139 несут НАСТОЯЩИЕ юбилейные темы («Central Bank of Belize 30th Anniversary 1982-2012», «30th Anniversary of Independence») — это commemorative-выпуски в базовом металле. Правило r47 (precious ИЛИ genuine Subject) относит их к памятным: comm=5. **Опечатка источника «Indepedence» сохранена verbatim** (принцип: не altering без rock-solid верификации; ligature-repair чинит только encoding-артефакты ¿/À, не контентные опечатки).

**Металлы (ru/en):** все переводы уже в таблице — Aluminum → «алюминий» ×3, Copper-Nickel → «медно-никелевый сплав (мельхиор)» ×3, Nickel-Brass → «никелевая латунь» ×2, 0.999/0.925 Silver → «серебро» ×2, 0.916 Gold → «золото» ×1. Fineness в metal_en («0.999 Silver», «0.925 Silver», «0.916 Gold»), ru без него.

**ru-номиналы:** цент declines (цент/цента/центов): bare CENT → «цент», 5/25/50 CENTS → «5 центов / 25 центов / 50 центов». доллар masculine: bare DOLLAR → «доллар», **2 DOLLARS → «2 доллара»** (ru_plural few), 10/250 DOLLARS → «10 долларов / 250 долларов». en = verbatim lowercased («cent», «5 cents», «dollar», «2 dollars», «250 dollars»).

**Годы:** plain Gregorian в начале строки (без AH). Диапазон 2002–2015. KM#99: 2003, 2007, 2012, 2015 (comma-list); KM#33a: 2002, 2005, 2007, 2010; KM#34a: 2002, 2003, 2005, 2006, 2009. MINT MARKS/intro-строки не чанки.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (r41). Лигатуры «À ight» (KM#136 Rev), «À ag» (KM#139 Rev), «À anked» (KM#138/137 Obv) — только в описаниях, НЕ извлекаются. U+00C0/U+00BF leaks = 0.

**`belize.json`** (11 записей: **6 оборотных + 5 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = темы 5 памятных (Mayan King / Central Bank, 30th Anniversary / 30th Anniversary of Indepedence [sic] / Maya Heartland ×2); circulating без series.

**Валидация (`_r49_build_belize.py`):** belize circ=6/comm=5 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC/EXPECTED_COMM — точные множества из 11 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: цент ×1, центов ×3, доллар ×3, доллара ×1, долларов ×3 (=11). Metal-census: алюминий ×3, мельхиор ×3, никелевая латунь ×2, серебро ×2, золото ×1 (=11).

**Покрытие:** 11740/12426 (94%, 76 стран) → **+11 записей = 11751/12437 (94%), 77 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=77 entries=12437 errors=0` (en-поля: nominal=12065, series=6653, metal=11211), exit=0. Дельты согласованы: +11 entries/nominal_en/metal_en, **+5 series_en** (= 5 памятных тем), +1 страна. Файл скопирован в bin-копии справочников (по 77 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11751/12437 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **Belgium SCOWC-секция (p196–203) ОТЛОЖЕНА**: belgium.json = Commons-схема (ru-wiki «Монеты евро Бельгии» + OpenNumismat DB, circ=8/comm=47). SCOWC-спилл (KM#148.1…356 + MINT/PROOF SETS) не добавлен — та же политика, что Armenia/Latvia (ожидает решения по схеме слияния).
- **BENIN (p204+)**: следующий кандидат по порядку страниц (интро «The Republic of Benin (formerly the Republic of Dahomey)» mid-p204; чанки KM#53/53a/71/74/75/76/63/72/64/65/66/54… — CFA FRANCS, silver/gold/silver-plated). Затем BERMUDA (p206+), BHUTAN…
- **Armenian bullion spillover (p50 top)**: Noah's-Ark series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 48)

### ✅ Round 48: BARBADOS из SCOWC 2001-Date (text-layer, НЕ OCR) → **11740/12426 (94%)**, 76 стран, integrity 0 — 19 записей (11 оборотных + 8 памятных)

**Выбор кандидата:** BARBADOS (pdf p166–167, печатная 165–166) — первая непокрытая секция по порядку страниц после BANGLADESH. Recon: границы найдены в `r47_bd_dump.txt` (L256 START, L449 END) + сверка с `scowc_2001_p.txt` (PAGE-маркеры L22830/L22999).

**Границы (мульти-страничный диапазон p166–167):**
- **КРИТИЧНО**: p166 сверху = running-header «BARBADOS 165» + **хвост BANGLADESH** (KM#26.2…34 + MINT SETS — уже сделан в r47). Barbados-интро mid-p166 «Barbados, a Constitutional Monarchy within the Commonwealth of Nations…» + MONETARY SYSTEM «100 Cents = 1 Dollar» / MINT MARKS (brm/O/v) / COMMONWEALTH / DECIMAL COINAGE.
- **КРИТИЧНО 2**: p167 сверху = running-header «166 BARBADOS» ВНУТРИ сегмента (между KM#12a и KM#13) — NOISE_RE `\d{2,4}\s+BARBADOS` фильтрует. Без фильтра заголовок попал бы в chunk-регион.
- **END** = Belarus-интро «Belarus (Byelorussia, Belorussia, or White Russia-…» (p167) после последнего Barbados-чанка KM#79 50 DOLLARS gold (2007). p168 сверху = «BELARUS 167» — вне диапазона.
- Итог: **19 Barbados-чанков**, denom-dropped=0, ambiguous=none. Печатные страницы 165–166 (PDF − 1).

**Классификация:** правило r47 «precious-metal ИЛИ genuine Subject» сработало **без country-specific оверрайда** — итог **circ=11 / comm=8**.
- **Circulating (11)**: KM#10a CENT (Copper Plated Zinc), KM#10b CENT (Copper Plated Steel), KM#11/11a 5 CENTS (Brass / Brass Plated Steel), KM#12/12a 10 CENTS (Copper-Nickel / Nickel Plated Steel), KM#13/13a 25 CENTS (Copper-Nickel / Nickel Plated Steel), KM#14.2/14.2a/14.2b DOLLAR (Copper-Nickel / Nickel Plated Steel ×2). Базовый металл, без Subject.
- **Commemorative (8)**: silver 0.925 ×5 DOLLARS — KM#69 «UNICEF» (2001), KM#73 «375th Anniversary of the City of Bridgetown» (2003), KM#76 «3 W's (Sirs Clyde Walcott, Everton Weekes and Frank Worrell)» (2007), KM#78 «The Right Excellent Sir Garfield Sobers» (2007); gold 0.9167 ×50 DOLLARS — KM#74 «375th Anniversary of the City of Bridgetown» (2003), KM#75 «350th Anniversary of the Bridgetown Synagogue» (2004), KM#77 «Sirs Clyde Walcott, Everton Weekes and Frank Worrell» (2007), KM#79 «The Right Excellent Sir Garfield Sobers» (2007).

**Ligature-repair (решение раунда):** KM#78/79 Subject = «The Right Excellent Sir Gar¿ eld Sobers» (=«Garfield», знаменитый барбадосский крикер Sir Garfield Sobers). r45-рецепт `.replace('\u00bf','fi')` + коллапс `\bfi\s+([a-z])` **НЕ чинит mid-word** случай (в «Garfi eld» нет word-boundary перед 'f'). Усиленное правило `re.sub(r'\u00bf\s*', 'fi', s)` (+ аналогично `\u00c0\s*`→'fl') ловит И word-initial («¿ ghters»→«fighters»), И mid-word («Gar¿ eld»→«Garfield»). Итог: тема KM#78/79 = «The Right Excellent Sir Garfield Sobers». Прочие лигатуры («Monte¿ ore», «cricket ¿ eld», «Tern À ying») — только в Rev-описаниях, НЕ извлекаются (r41: no Rev-enrichment).

**Металлы (ru/en):** новые переводы — Copper Plated Zinc → «цинк, плакированный медью» (добавлен В ПЕРЕД bare 'copper' в translate_metal_ru, иначе `if k in core` ложно срабатывал на 'copper'→«медь»); Copper Plated Steel → «сталь, плакированная медью», Brass Plated Steel → «латунированная сталь», Nickel Plated Steel → «никелированная сталь», Copper-Nickel → «медно-никелевый сплав (мельхиор)», Brass → «латунь» (прецеденты azerbaijan/bahrain). Precious: 0.925 Silver → «серебро» ×4, 0.9167 Gold → «золото» ×4 (fineness в metal_en, ru без него). en = source verbatim («Copper Plated Zinc», «0.925 Silver», «0.9167 Gold»).

**ru-номиналы:** **цент** — declines (цент/цента/центов): bare CENT → «цент», 5/10/25 CENTS → «5 центов / 10 центов / 25 центов» (ru_plural). **доллар** — masculine: bare DOLLAR → «доллар», 5/50 DOLLARS → «5 долларов / 50 долларов». en = verbatim lowercased («cent», «5 cents», «dollar», «5 dollars»).

**Годы:** все даты plain Gregorian в начале строки (без AH hijri). Диапазон 2001–2016. format_years: непрерывные ряды → «2001—2007» и т.п., разрывы → comma-list (KM#11: 2001, 2002, 2004…2007; KM#11a: …2014, 2016). KM#77/79 = 2007. MINT MARKS-строки intro-региона и «100 Cents = 1 Dollar» не чанки (до первого STRICT_RE).

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41). U+00C0/U+00BF leaks = 0 после repair.

**`barbados.json`** (19 записей: **11 оборотных + 8 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series/series_en = темы 8 памятных (UNICEF / Bridgetown 375th ×2 / Synagogue 350th / 3 W's / Sirs Walcott-Weekes-Worrell ×2 / Garfield Sobers ×2); circulating без series.

**Валидация (`_r48_build_barbados.py`):** barbados circ=11/comm=8 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC/EXPECTED_COMM — точные множества из 19 refs); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: цент ×2, центов ×6, доллар ×3, долларов ×8 (=19). Metal-census: плакированные медью цинк/сталь ×2, латунь/латунированная сталь ×2, мельхиор ×3, никелированная сталь ×4, серебро ×4, золото ×4 (=19).

**Покрытие:** 11721/12407 (94%, 75 стран) → **+19 записей = 11740/12426 (94%), 76 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=76 entries=12426 errors=0` (en-поля: nominal=12054, series=6648, metal=11200), exit=0. Дельты согласованы: +19 entries/nominal_en/metal_en, **+8 series_en** (= 8 памятных тем; circulating без series — в отличие от r47 F.A.O.), +1 страна. Файл скопирован в bin-копии справочников (по 76 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11740/12426 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **Следующие кандидаты по порядку страниц**: BENIN, BERMUDA, BHUTAN (~81 непокрытых секция). Продолжаю.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark silver/gold series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- Latvia 4 commem gaps + Armenia 3 commem gaps: не проставлены. Ukraine 300 / Canada 72 / USA 12 circulating / Germany 15 gaps — document-only.


## Completed This Round (round 47)

### ✅ Round 47: BANGLADESH из SCOWC 2001-Date (text-layer, НЕ OCR) → **11721/12407 (94%)**, 75 стран, integrity 0 — 15 записей (10 оборотных + 5 памятных)

**Выбор кандидата:** BANGLADESH (pdf p165–166, печатная 164–165) — первая непокрытая секция по порядку страниц после BAHRAIN. Recon: `_probe_r47_bd.py` → `r47_bd_dump.txt` (полный raw-дамп p165–167 с CHUNK/INTRO-аннотациями — разрешены границы Bangladesh→Barbados И Barbados→Belarus для следующего раунда).

**Границы (мульти-страничный диапазон p165–166):**
- **КРИТИЧНО**: p165 сверху = **хвост BAHRAIN** (KM#25.1/25.1a/25.2/20/26.1/26.1a/26.2/29/31/22/27/27a — уже сделан в r46). Bangladesh-интро mid-p165 «The Peoples Republic of Bangladesh (formerly East Pakistan), a parliamentary democracy…» + MONETARY SYSTEM «100 Poisha = 1 Taka» / DATING / PEOPLES REPUBLIC / STANDARD COINAGE.
- **END** = Barbados-интро «Barbados, a Constitutional Monarchy within the Commonwealth of Nations…» (p166). Между KM#34 и Barbados — MINT SETS блок: **инартные STRICT_RE** («MS1 2010-2013 (3)»; «— KM#31.1, 32, 33» без пробела после #; строки начинаются с MS1/—, не с года).
- NOISE_RE фильтрует running headers «BANGLADESH … / BARBADOS 165» + indd. Печатные страницы 164–165 (PDF − 1).
- Итог: **15 Bangladesh-чанков**, denom-dropped=0, ambiguous=none.

**КЛЮЧЕВОЕ решение раунда (классификация country-specific):** правило r46 «precious ИЛИ числовой тираж» **ЗДЕСЬ НЕ работает** — у бангладешских circulating steel-монет есть числовые тиражи (KM#32=500 000 в 2010, KM#31.2=500 000 000 в 2013, KM#33=600 000 000 в 2012), и они были бы ложно отнесены к памятным. **Верное правило для BD = `precious-metal ИЛИ genuine Subject`** (правило r44/r45). Итог **circ=10 / comm=5**.
- **Circulating (10)**: KM#24 50 POISHA (Stainless Steel, Series F.A.O.), KM#9c/KM#32 TAKA (Stainless Steel/Steel), KM#25/31.1/31.2 2 TAKA (Stainless Steel), KM#26.1/26.2/26.3 + KM#33 5 TAKA (Steel). Базовый металл, без Subject.
- **Commemorative (5)**: KM#27 «Cricket World Cup» (0.925 silver) + KM#28 «Rabindranath Tagore, 150th Anniversary of Birth» (0.925) + KM#29 «Nationhood, 40th Anniversary» (0.999) + KM#30 «Poem: Bidrohi; 90th Anniversary» (0.999) + KM#34 «100th Anniversary of Bangladesh National Museum (1913-2013)» (0.925). Все PF-proof, тираж пустой.

**F.A.O. Series (решение раунда):** KM#24/9c/25 несут `Series: F.A.O.` (Food and Agriculture Organization — тематическая circulating-программа). Series НЕ триггерит comm (это design-серия на circulating), но **переносится в series/series_en** (faithful extraction, +3 series_en). Отличие от Bahrain «Kingdom» (r46): «Kingdom» = generic country-name descriptor на 5 разных монетах → отброшен; «F.A.O.» = конкретная программа на 3 родственных монетах → перенесён. Остальные 7 circulating без Series/Subject → series отсутствует.

**Годы:** все даты Bangladesh — plain Gregorian в начале строки (без AH hijri, в отличие от Бахрейна). YEAR_RE работает как есть. Диапазон 2001–2014. KM#34 years=[2013] (MINT SETS «2010-2013» НЕ контаминирует — строка «MS1 2010-2013» начинается с MS1, YEAR_RE anchored-at-start её не ловит).

**ru-номиналы (решения раунда, верифицировано ru-wiki «Бангладешская така»):** **така** — numbered-форма инвариантна **«так»** (инфобкс «Монеты | 1, 2, 5 так», банкноты «…1000 так») → «2 так / 5 так / 10 так / 100 так»; bare TAKA (=1) → **«така»** (singular nominative, r45 bare-unit convention). **Пойша** — «50 пойша» (ru-wiki: «25 и 50 пойша отчеканены из стали» — прямо описывает KM#24 Stainless Steel). en = source verbatim lowercased («taka», «2 taka», «50 poisha»).

**Металлы (ru/en):** Stainless Steel → «нержавеющая сталь» ×5 (KM#24/9c/25/31.1/31.2); Steel → «сталь» ×5 (KM#32/26.1/26.2/26.3/33); серебро 0.925/0.999 → «серебро» / «0.925 Silver»×3 + «0.999 Silver»×2 ×5 (KM#27/28/29/30/34). Fineness в metal_en, ru без него.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41). Лигатурный артефакт «¿ ghters» (=«fighters») в KM#29 Rev-описании — НЕ в output-полях (Subject чистый «Nationhood, 40th Anniversary») → U+00C0/U+00BF leaks = 0.

**`bangladesh.json`** (15 записей: **10 оборотных + 5 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). series: KM#24/9c/25 = «F.A.O.»; KM#27/28/29/30/34 = темы; остальные circulating без series.

**Валидация (`_r47_build_bangladesh.py`):** bangladesh circ=10/comm=5 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC/EXPECTED_COMM — точные множества); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: пойша ×1, така ×2, так ×12 (=15). Metal-census: нержавеющая сталь ×5, сталь ×5, серебро ×5 (=15).

**Покрытие:** 11706/12392 (94%, 74 стран) → **+15 записей = 11721/12407 (94%), 75 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=75 entries=12407 errors=0` (en-поля: nominal=12035, series=6640, metal=11181), exit=0. Дельты согласованы: +15 entries/nominal_en/metal_en, **+8 series_en** (= 5 памятных тем + 3 F.A.O. circulating), +1 страна. Файл скопирован в bin-копии справочников (по 75 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11721/12407 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BARBADOS (p166–167)**: границы уточнены этим раундом — START = «Barbados, a Constitutional Monarchy» (p166), END-хвост = BELARUS KOPECK/ROUBLE (KM#561–566/KM#47/50) на p167 после KM#79 50 DOLLARS «Sir Gar¿ eld Sobers» (=«Garfield», ligature-repair нужен). Barbados-чанки: KM#10a/10b CENT, 11/11a 5 CENTS, 12/12a 10 CENTS, 13/13a 25 CENTS, 14.2/14.2a/14.2b DOLLAR (circ) + KM#69/73/76/78 5 DOLLARS silver + KM#74/75/77/79 50 DOLLARS gold (comm). Следующий кандидат.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark silver/gold series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- section-map бэклог: ~82 непокрытых секции (BENIN, BERMUDA, BHUTAN, BOLIVIA, BOTSWANA, BRAZIL, BRUNEI, CAMBODIA, …). Продолжаю по порядку страниц.


## Completed This Round (round 46)

### ✅ Round 46: BAHRAIN из SCOWC 2001-Date (text-layer, НЕ OCR) → **11706/12392 (94%)**, 74 стран, integrity 0 — 21 записей (13 оборотных + 8 памятных)

**Выбор кандидата:** BAHRAIN (pdf p164–165, печатная 163–164) — первая непокрытая секция по порядку страниц из section-map бэклога после AZERBAIJAN. Recon: `_probe_r46_seg.py` → `r46_seg.txt` (intro-positions + segment census BAHRAIN/BANGLADESH/BARBADOS), `_probe_r46_bb.py` → `r46_bb.txt` (chunk details BAHRAIN 21 + BARBADOS+Belarus tail 27), `_probe_r46_bhr_chunks.py` → `r46_bhr_chunks.txt` (полный raw-дамп всех 21 Bahrain-чанков — разрешены все 3 блокера).

**Границы (мульти-страничный диапазон p164–165):**
- **КРИТИЧНО**: p164 сверху = **хвост BAHAMAS** (KM#221–225 — НЕ Бахрейн). Bahrain-интро mid-p164 «The Kingdom of Bahrain, a group of islands in the Persian Gulf…» + MONETARY SYSTEM / RULER.
- **END** = Bangladesh-интро «The Peoples Republic of Bangladesh…» (p165). Между KM#27a и Bangladesh — PROOF SETS блок: **инартные STRICT_RE** («KM#30a, 28a, 24a, 25a, 26a, 27a» без пробела после #; строки начинаются с PS4, не с года).
- NOISE_RE фильтрует running headers «BAHRAIN 163 / 164 BAHRAIN» + indd. Печатные страницы 163–164 (PDF − 1).
- Итог: **21 Bahrain-чанков**, denom-dropped=0, ambiguous=none.

**КЛЮЧЕВОЕ решение раунда (классификация):** правило «precious ИЛИ есть Subject» (r44/r45) дало **ложные positives** — KM#25.1/25.2/26.1/26.2/27 несут generic `Subject: Kingdom`, но это **базово-металлические circulating-монеты с пустым тиражом** (Copper-Nickel / Bi-Metallic, grades VF/XF/MS, годы 2002–2010). «Kingdom» = design-descriptor Krause для стандартной circulating-серии (разные обверсы: sailboats/national arms/monument), НЕ памятная тема. **Правило уточнено: `commemorative = precious-metal ИЛИ числовой тираж`** (SCOWC-конвенция: пустой тираж «—» = regular circulation, числовой = limited/commemorative). Generic «Kingdom» subject отброшен из circulating-записей (series отсутствует, schema-optional). Итог **circ=13 / comm=8**.
- **Circulating (13)**: 5/10 FILS Brass (KM#30.1/30.2/28.1/28.2), 25/50 FILS Copper-Nickel (KM#24.1/24.2/25.1/25.2), 100/500 FILS Bi-Metallic (KM#20/26.1/26.2/22/27). Все blank-mintage.
- **Commemorative (8)**: 6 silver-proof 0.925 «a»-suffix (KM#30.1a/28.1a/24.1a/25.1a/26.1a/27a, тираж 500, PF65/PF67) + KM#29 «1st Bahrain Grand Prix» (тираж 30 000, 2004) + KM#31 «Celebrating 10 Years Bahrain International Circuit 2004-2014 Formula 1 Grand Prix» (тираж 31 000, 2014).

**Годы (AH hijri — решение раунда):** SCOWC использует хиджра-даты «AH1426-2005». YEAR_RE (`^\s*(?:ND…)?((?:19|20)\d{2})`) не ловит их (строка начинается с «AH»). Добавлено извлечение Gregorian-года из паттерна `AH\s*\d+\s*-\s*((?:19|20)\d{2})` + сохранён plain-year-at-line-start. Все 21 чанков получили годы (диапазон 2001–2014). Метод верифицирован на raw-дампе: KM#26.1 → 8 лет, KM#31 → 2014, KM#20/22 → 2001.

**ru-номиналы (решения раунда):** **филс склоняется** как мужской род; все номиналы Бахрейна (5/10/25/50/100/500) дают «филсов» (n%10 ∈ {0,5} → форма many). ru_plural с формами филс/филса/филсов. Прецедента филса в корпусе не было → ru-wiki «Филс (валюта)» / инфобокс «Бахрейнский динар» («5, 10, 25, 50, 100 и 500 филсов») верифицировано этот раунд. en = source verbatim lowercased («5 fils», «10 fils», «25 fils», «50 fils», «100 fils», «500 fils»).

**Металлы (ru/en):** Brass → «латунь» / «Brass» ×4 (KM#30.1/30.2/28.1/28.2); Copper-Nickel → «медно-никелевый сплав (мельхиор)» / «Copper-Nickel» ×4 (KM#24.1/24.2/25.1/25.2); Bi-Metallic CuNi-center/Brass-ring → «биметалл: медно-никелевый сплав (мельхиор) в центре, латунь в кольце» ×5 (KM#20/26.1/26.2 + KM#29/31); Bi-Metallic Brass-center/CuNi-ring → «биметалл: латунь в центре, медно-никелевый сплав (мельхиор) в кольце» ×2 (KM#22/27); серебро 0.925 → «серебро» / «0.925 Silver» ×6 (a-suffix proofs). Fineness в metal_en, ru без него.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41). Лигатурные артефакты «ku¿ c» (=«kufic», U+00BF) присутствуют в raw Obv/Rev-легендах, но НЕ попадают в output-поля (Subject/metal/denom) → U+00C0/U+00BF leaks = 0. KM#29/31 Subject чистые («1st Bahrain Grand Prix», «Celebrating 10 Years…»).

**`bahrain.json`** (21 записей: **13 оборотных + 8 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (convention раундов). circulating без тем → series отсутствует (schema-optional, как в azerbaijan.json); только KM#29/31 получают series/series_en.

**Валидация (`_r46_build_bahrain.py`):** bahrain circ=13/comm=8 (MATCH с raw-дамп); ambiguous={}; bad-empty=0; hard-assertions OK (EXPECTED_CIRC/EXPECTED_COMM — точные множества из raw-дампа); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: филсов ×21 (=21). Metal-census: латунь ×4, мельхиор ×4, биметалл CuNi-центр ×5, биметалл Brass-центр ×2, серебро ×6 (=21).

**Покрытие:** 11685/12371 (94%, 73 стран) → **+21 записей = 11706/12392 (94%), 74 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=74 entries=12392 errors=0` (en-поля: nominal=12020, series=6632, metal=11166), exit=0. Дельты согласованы: +21 entries/nominal_en/metal_en, **+2 series_en** (= KM#29/31 с реальными темами; 6 silver-proof без тем, circulating Kingdom отброшен), +1 страна. Файл скопирован в bin-копии справочников (по 74 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11706/12392 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **BARBADOS (p166–167)**: сегмент найден (27 чанков incl. KM#10a/10b CENT … KM#79 gold 50 DOLLARS), но END-граница не определена — нужен Belarus-intro или жёсткий разделитель на p167 (хвост BELARUS KOPECK/ROUBLE KM#561–566/KM#47/50 должен быть исключён). Отдельный кандидат после resolution границы. В Barbados Subject есть лигатура «¿ eld» (=«Gerald», Sir Garfield Sobers) → потребует ligature-repair.
- **Armenian bullion spillover (p50 top)**: Noah's-Ark silver/gold series KM#196–291 не в armenia.json (Commons-схема). Требует решения по схеме.
- section-map бэклог: ~83 непокрытых секций (BANGLADESH p165, BENIN, BERMUDA, BHUTAN, BOLIVIA, BOTSWANA, BRAZIL, BRUNEI, CAMBODIA, …). Продолжаю по порядку страниц.


## Completed This Round (round 45)

### ✅ Round 45: AZERBAIJAN из SCOWC 2001-Date (text-layer, НЕ OCR) → **11685/12371 (94%)**, 73 стран, integrity 0 — 19 записей (6 оборотных + 13 памятных)

**Выбор кандидата:** AZERBAIJAN (pdf p162–163, печатная 161–162) — первая непокрытая секция по порядку страниц из section-map бэклога после ARUBA. Recon: `_probe_r45_batch.py` → `r45_batch.txt` (intro-scan p161–168 + chunk-census p162–167), `_probe_r45_seg2.py` → `r45_seg2.txt` (точная сегментация по hardcoded intro-строкам), `_probe_r45_azbz.py` → `r45_azbz.txt` (chunk details AZERBAIJAN+BAHAMAS).

**Границы (мульти-страничный диапазон p162–163):**
- **КРИТИЧНО**: p162 сверху = **хвост AUSTRIA** (евро Vienna Philharmonic KM#3093–3123, Mint: Vienna — НЕ Азербайджан). 6 чанков до Azerbaijan-интро отброшены.
- **Azerbaijan START** = интро mid-p162 «The Republic of Azerbaijan (formerly Azerbaijan S.S.R.)» + MONETARY SYSTEM / DECIMAL COINAGE / RULER.
- **END** = Bahamas-интро «The Commonwealth of the Bahamas is an archipelago of…» (p163). Между KM#47 и Bahamas — PATTERNS/MINT SETS: **инартные STRICT_RE** («KM#38.» без пробела после #; строки начинаются с Pn/MS, не с года).
- NOISE_RE фильтрует running headers «AZERBAIJAN 161 / 162 AZERBAIJAN» + indd. Печатные страницы 161–162 (PDF − 1).
- Итог: **19 Azerbaijan-чанков** (census p162–163 минус 6 Austrian euro на p162 top), denom-dropped=0, ambiguous=none.

**Классификация:** `commemorative = precious-metal ИЛИ есть Subject-поле`; `circulating = базовый металл без Subject`. **circ=6 / comm=13** (MATCH с прогнозом).
- **Circulating (6)**: KM#39–44 qapik (Copper/Brass Plated Steel + Bi-Metallic, 2006/2010, без Subject).
- **Commemorative (13)**: 5 манатов silver ×3 (KM#53/55/57) + 50 манатов silver ×2 (KM#37/48) + 100 манатов gold ×6 (KM#46/49–52/54/56) + 500 манатов platinum ×1 (KM#47). Все с Subject-темами. Даты 2004–2012.

**ru-номиналы (решения раунда):** **гяпик склоняется** как мужской род (1 гяпик / 3 гяпика / 5+ гяпиков; ru_plural с формами гяпик/гяпика/гяпиков); bare «QAPIK» (=1) → «гяпик». **манат склоняется** как мужской род (1 манат / 5 манатов / 50 манатов / 100 манатов / 500 манатов; ru_plural с формами манат/маната/манатов); bare «MANAT» (=1) → «манат». en = source verbatim lowercased («qapik», «3 qapik», «manat», «5 manat», «50 manat», «100 manat», «500 manat»). Прецедента гяпика в корпусе не было → ru-wiki «Азербайджанский манат» верифицировано этот раунд («5 гяпиков 2006 года»).

**Металлы (ru/en):** Copper Plated Steel → «сталь, плакированная медью» / «Copper Plated Steel» ×3 (KM#39–41); Brass Plated Steel → «латунированная сталь» / «Brass Plated Steel» ×2 (KM#42–43); Bi-Metallic (KM#44) → «биметалл: латунированная сталь в центре, нержавеющая сталь в кольце» / «Bi-Metallic Brass plated Steel center in Stainless Steel ring»; серебро 0.925/0.9999 → «серебро» ×5; золото 0.9167/0.9999 → «золото» ×7; платина 0.999 → «платина» / «0.999 Platinum» ×1. Fineness в metal_en, ru без него.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41): 13 чанков с Subject получают темы (series/series_en); circulating без Subject → series= (schema-optional). **Лигатурный артефакт «¿ rst» в KM#55 Subject** («135 Anniversary of the publication of the ¿ rst newspaper in Azerbaijan») → исправлен на «first» через replace(\u00bf, fi) + collapse-space regex → U+00C0/U+00BF leaks = 0.

**`azerbaijan.json`** (19 записей: **6 оборотных + 13 памятных**). Тиражи не хранятся → notes= у всех; mints=[] (convention раундов).

**Валидация (`_r45_build_azerbaijan.py`):** azerbaijan circ=6/comm=13 (MATCH с прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — кириллица, nominal_en/series — без кириллицы); hard-assertions OK (KM#39 «гяпик» 2006 Copper Plated Steel; KM#40 «3 гяпика»; KM#41 «5 гяпиков»; KM#44 биметалл; KM#53 «5 манатов» серебро Nakhchivan-тема; KM#55 «first newspaper» (ligature-repaired); KM#47 «500 манатов» платина Heydar Aliyev); circ/comm membership OK (KM#39–44 в circ, KM#53/55/57/37/48/46/49–52/54/56/47 в comm); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: гяпик ×1, гяпика ×1, гяпиков ×4, манатов ×13 (=19). Metal-census: сталь плакированная медью ×3, латунированная сталь ×2, биметалл ×1, серебро ×5, золото ×7, платина ×1 (=19).

**Покрытие:** 11666/12352 (94%, 72 стран) → **+19 записей = 11685/12371 (94%), 73 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=73 entries=12371 errors=0` (en-поля: nominal=11999, series=6630, metal=11145), exit=0. Дельты согласованы: +19 entries/nominal_en/metal_en, **+13 series_en** (= 13 Azerbaijan-чанков с Subject-темами; circulating без тем), +1 страна. Файл скопирован в bin-копии справочников (по 73 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11685/12371 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0; процессы от 06.12 живы). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **Armenian bullion spillover (p50 top)**: Noah's-Ark silver/gold series KM#196–291 не в armenia.json (Commons-схема). Отдельный кандидат — требует решения по схеме.
- section-map бэклог: ~84 непокрытых секций (BAHRAIN p164, BARBADOS p166, BENIN, BERMUDA, BHUTAN, BOLIVIA, BOTSWANA, BRAZIL, BRUNEI, CAMBODIA, …). Продолжаю по порядку страниц.


## Completed This Round (round 44)

### ✅ Round 44: ARUBA из SCOWC 2001-Date (text-layer, НЕ OCR) → **11666/12352 (94%)**, 72 стран, integrity 0 — 45 записей (11 оборотных + 34 памятных), крупнейший раунд-страна

**Выбор кандидата:** ARUBA (pdf p50–53, печатная 49–52) — первая непокрытая секция по порядку страниц из section-map бэклога. Recon: `_probe_r44_aruba.py` → `r44_aruba.txt` (полный дамп p49–54 + intro-scan + chunk-census).

**Границы (мульти-страничный диапазон p50–53):**
- **КРИТИЧНО**: p50 сверху = **хвост ARMENIA** (DRAM KM#248/280/252/118 + Noah's-Ark SILVER/GOLD BULLION KM#196–291, «Dove, Noah's Ark and sun rise over Mt. Ararat») — это НЕ Aruba. Armin bullion в armenia.json отсутствует, но тот файл = Commons-источник другой схемы (obverse_url/reverse_url/wikidata, 18 записей почти без catalog_numbers) → bullion-дыра задокументирована как отдельный кандидат, НЕ задача этого раунда.
- **Aruba START** = интро mid-p50 L352 «The second largest island of the former Netherlands Antilles, Aruba is situated near the Venezuelan coast…» + RULER Dutch / MINT MARKS (u)Utrecht / MONETARY SYSTEM «100 Cents = 1 Florin» / DUTCH STATE Status Aparte / DECIMAL COINAGE.
- **END** = Ascension-интро «An island of volcanic origin, Ascension Island lies in the South Atlantic…» (p53 L802, эксклюзивно). Между последним Aruba-чанком KM#23 и Ascension-интро — блоки PATTERNS + MINT SETS: **инартные STRICT_RE** («KM#38.» без пробела после #; «KM# 1-6» не проходит хвост `\s+\S`; строки начинаются с Pn/MS, не с года).
- NOISE_RE фильтрует running headers «ARUBA 49 / 50 ARUBA / ARUBA 51 / 52 ARUBA» + indd. Печатные страницы 49–52 (PDF − 1).
- Итог: **45 Aruba-чанков** (63 census на p50–53 минус 18 армянских DRAM на p50 top), denom-dropped=0, ambiguous=none.

**Классификация (ключевое решение раунда):** `commemorative = precious-metal ИЛИ есть Subject-поле`; `circulating = базовый металл без Subject`. Первая версия правила «базовый металл → circulating» дала 13/32, но **KM#52 «Abdication of Beatrix»** (Aluminum-Bronze, 2013, тираж 11 000) и **KM#59 «First year of King Willem-Alexander»** (Aluminum-Bronze, 2014, тираж 27 500) — базово-металлические ПАМЯТНЫЕ выпуски с низкими тиражами (сравнение: regular KM#58 5-florin Al-Bronze тираж 825 000, цены только MS). Исправлено → **circ=11 / comm=34**.
- **Circulating (11)**: KM#1–4 cents (Nickel Bonded Steel), KM#5/56 florin (Beatrix/Willem-Alexander), KM#6/57 2-1/2 florin, KM#12 5-florin (NiBS, 4-sided), KM#38/KM#58 5-florin (Aluminum-Bronze).
- **Commemorative (34)**: 5-florin silver ×15 + 5-florin Al-Bronze comm ×2 (KM#52/59) + 10-florin silver ×8 + 10-florin gold ×6 + 25-florin ×2 + 100-florin gold ×1. Даты 2001–2016.

**ru-номиналы (решения раунда):** цент склоняется как мужской род (5/10/25/50 → «центов», m10=0/5); **флорин склоняется** (1 флорин / 2 флорина / 5 флоринов; ru_plural с формами флорин/флорина/флоринов); bare «FLORIN» (=1) → «флорин»; **«2-1/2 FLORIN» → «2½ флорина»** (fraction special-case, ½=U+00BD, genitive sg после 2½). en = source verbatim lowercased («5 cents», «florin», «2-1/2 florin», «5 florin», «100 florin»). Прецедента флорина в корпусе не было → стандартная русская морфология (мужской род, как «гульден/флорин»).

**Металлы (ru/en):** Nickel Bonded Steel → «никелированная сталь» / «Nickel Bonded Steel» ×9 (существующий ключ r39/r41/r42); Aluminum-Bronze → «алюминиевая бронза» ×4; серебро 0.925 → «серебро» / «0.925 Silver» ×24; золото → «золото» / «0.900 Gold» ×4 + «0.999 Gold» ×3 + bare «Gold» ×1 (KM#23). Fineness в metal_en, ru без него. Биметаллов нет.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41): 27 чанков с Subject получают темы (series/series_en); precious-чанки без Subject (KM#46 California lighthouse, KM#47 25-years-Status-Aparte, KM#27 Seashell, KM#28 Rattlesnake, KM#29 Burrowing Owl, KM#30 Tree Frog, KM#31 Fish) → series='' (schema-optional). Лигатурные артефакты («¿ ght men» KM#45 Rev, «À ag/À ower/À ags» flag/flowers, «fi rst», «Identiﬁ cation») находятся только в Obv/Rev/Edge-полях (не извлекаются) → U+00C0/U+00BF leaks = 0.

**`aruba.json`** (45 записей: **11 оборотных + 34 памятных**). Тиражи не хранятся → notes='' у всех; mints=[] (privy-mark «(u)» Utrecht не извлекается в mints — convention раундов).

**Валидация (`_r44_build_aruba.py` + `_r44_check.py`):** aruba circ=11/comm=34 (MATCH с исправленным прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — кириллица + ½, nominal_en/series — без кириллицы); hard-assertions OK (KM#1 «5 центов» 2001—2016 Nickel Bonded Steel; KM#4 «50 центов»; KM#5 «флорин» 2001—2013; KM#6 «2½ флорина»/«2-1/2 florin»; KM#12 «5 флоринов» 2001—2005; KM#38 алюминиевая бронза; KM#52 Abdication-тема comm; KM#59 First-year-тема comm; KM#23 «100 флоринов» золото Gold Independence; KM#33 «10 флоринов» 0.999 Gold Death of Juliana); circ/comm membership OK (KM#52/59 в comm, KM#1/38/58 в circ); U+00C0/U+00BF leaks = 0; JSON re-parse OK. Denom-census: 5 флоринов ×20, 10 флоринов ×14, флорин ×2, 2½ флорина ×2, 25 флоринов ×2, cents ×4, 100 флоринов ×1 (=45). Metal-census: серебро ×24, никелированная сталь ×9, алюминиевая бронза ×4, золото ×8 (=45).

**Покрытие:** 11621/12307 (94%, 71 стран) → **+45 записей = 11666/12352 (94%), 72 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=72 entries=12352 errors=0` (en-поля: nominal=11980, series=6617, metal=11126), exit=0. Дельты согласованы: +45 entries/nominal_en/metal_en, **+27 series_en** (= 27 Aruba-чанков с Subject-темами; circulating без тем), +1 страна. Файл скопирован в bin-копии справочников (по 72 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11666/12352 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0; процессы от 06.12 живы). Второй инстанс не запускался. OCR-данные НЕ использовались.

### Замечания / бэклог
- **Armenian bullion spillover (p50 top)**: Noah's-Ark silver/gold series KM#196–291 не в armenia.json (Commons-схема). Отдельный кандидат — требует решения по схеме (добавление SCOWC-записей в Commons-файл или отдельный подход).
- section-map бэклог: ~85 непокрытых секций (AZERBAIJAN p162, BAHRAIN p164, BARBADOS p166, BENIN, BERMUDA, BHUTAN, BOLIVIA, BOTSWANA, BRAZIL, BRUNEI, CAMBODIA, …). Продолжаю по порядку страниц.

## Completed This Round (round 43)

### ✅ Round 43: SAHARAWI ARAB DEMOCRATIC REPUBLIC (Western Sahara) из SCOWC 2001-Date (text-layer, НЕ OCR) → **11621/12307 (94%)**, 71 стран, integrity 0 — 1 памятная запись, circ=[]

**Выбор кандидата:** SAHARAWI — секция mid-p1215 (печатная 1214), пропущенная header-based section-map (running header на странице = «RWANDA 1214»). Recon: `_probe_r43_sahara.py` → `r43_sahara.txt` (SAHARA-скан по всему тексту + полный дамп p1214–1216). Единственный интро-хит >p20 вне incidental-упоминаний («Sahara lizard» на малавийской монете p886, «Western Sahara» в контексте Нигера p900/979): L175 p1215.

**Границы (p1215, одиночный диапазон):**
- **START**: «The Saharawi Arab Democratic Republic, located in…» (mid-p1215, после хвоста RWANDA).
- **END**: граница страницы p1215 (p1216 = SAINT HELENA & ASCENSION, вне диапазона) → START-only truncation over range(1215,1216).
- NOISE_RE фильтрует running header «RWANDA 1214» + indd-строки. Хвост RWANDA на p1215 (KM#39/44/29/45) проверен как покрытый rwanda.json → страница полностью закрыта, кроме Saharawi.
- Печатная страница 1214 (PDF − 1; TOC «Saharawi Arab Democratic Republic … 1214» подтверждает).

**Классификация:** секция = **ровно 1 чанк** — KM#54 1000 PESETAS: серебро 0.999, Rev: Soccer player and stadium (футбольная тема), PF63/PF65-only цены, тираж «—», 2002 → **comm=1; базово-металлических оборотных чанков нет → circ=[]** (прецедент пустого circulating: alderney/belarus/chad/bvi/cookislands/gabon).

**Статус территории:** Western Sahara / SADR — спорная территория (бывшая испанская колония; каталог Krause выделяет её отдельной страной). Имя по прецеденту abkhazia.json (полное официальное название для спорного образования): issuer=`saharawi`, display «Сахарская Арабская Демократическая Республика» / «Saharawi Arab Democratic Republic».

**ru-номинал:** песета склоняется как женский род (вики «Песета»: 1 песета / 2 песеты / 5+ песет; после 1000 → «песет», инфобокс «1000 … песет») → «1000 песет» через ru_plural. en = «1000 pesetas» (вербатим, нижний регистр). **Прецедента «песета» в корпусе не было** (spain.json использует евро; mexico.json «песо» — другая валюта) → ru-wiki верифицировано этот раунд.

**Металл:** 0.999 Silver → metal_en «0.999 Silver» (fineness сохранён), ru «серебро» (fineness отброшена). Даты: 2002.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41): у KM#54 нет Subject/Series полей → series='' (schema-optional); футбольная тема живёт в Rev — не извлекается. Лигатурный артефакт «fi shing» (интро, вне чанка) → U+00C0/U+00BF leaks = 0.

**`sahara.json`** (1 запись: **0 оборотных + 1 памятная**): KM#54 1000 песет серебро 2002. Тиражи не хранятся → notes=''.

**Валидация (`_r43_build_sahara.py` + `_r43_check.py`):** sahara circ=0/comm=1 (MATCH с прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — кириллица, nominal_en — без кириллицы); hard-assertions OK (KM#54 «1000 песет» / «1000 pesetas» 2002 серебро/0.999 Silver); U+00C0/U+00BF leaks = 0; JSON re-parse OK.

**Покрытие:** 11620/12306 (94%, 70 стран) → **+1 запись = 11621/12307 (94%), 71 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=71 entries=12307 errors=0` (en-поля: nominal=11935, series=6590, metal=11081), exit=0. Дельты согласованы: +1 entry/nominal_en/metal_en, series_en без изменений (нет темы у KM#54), +1 страна. Файл скопирован в bin-копии справочников (по 71 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11621/12307 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 42)

### ✅ Round 42: ДВЕ новые страны из одной страницы SCOWC 2001-Date (text-layer, НЕ OCR) → **11620/12306 (94%)**, 70 стран, integrity 0 — Gabon (25 памятных, circ=[]) + Gambia (2 оборотных + 1 памятный)

**Выбор кандидата:** p584 (печатная 583) — страница, пропущенная header-based section-map, содержит ДВЕ полные секции: GABON (сверху) и GAMBIA (снизу). Recon: `_probe_r42_gambia.py` → `r42_gambia.txt` (полный дамп p583–586 + intro-scan). Обе секции обработаны в одном раунде (одна страница = максимальное покрытие).

**Границы (p584, одиночный диапазон):**
- **GABON**: START «The Gabonese Republic, a member of the French Community…» (unique в тексте, line 80210) + MINT MARKS (a)-Paris/(t)-Poissy + REPUBLIC/DECIMAL COINAGE → 25 чанков CFA-franc. END = Gambia-интро.
- **GAMBIA**: START «The Republic of The Gambia, occupies a strip of land…» + RULER «British until 1970» / REPUBLIC / DECIMAL COINAGE / «100 Bututs = 1 Dalasi» → 3 чанка. Секция заканчивается границей страницы p584 (p585 = GEORGIA, вне диапазона).
- NOISE_RE фильтрует running header «GAMBIA, THE 583» + indd-строки. Печатная страница 583 (PDF − 1; indd «0583-0626_R7731.indd 583» подтверждает).
- Итог: Gabon 25 чанков (denom-dropped=0, ambiguous=none), Gambia 3 чанка (denom-dropped=0, ambiguous=none).

**GABON — классификация:** все 25 чанков = precious-metal коллекционные выпуски (CFA-franc серебро/золото: животные — лев/слон/газель/змея/буйвол/жираф; springbok-серия KM#15.1–15.5 «65th Anniversary - Springbock on South African Coinage»; PF/MS-only цены, тиражи ≤2000) → **comm=25, circ=[]** (прецедент пустого circulating: alderney/belarus/chad/bvi/cookislands). Базово-металлических оборотных чанков в секции нет. Номиналы: «1000 FRANCS» (KM#18–22, без CFA) и «1000/2000/5000/10000 FRANCS CFA». Даты 2012–2016.

**GAMBIA — классификация через ru-wiki «Даласи»** (redirect «Гамбийский даласи», не Numista): circulating = «монеты номиналом 1, 5, 10, 25 и 50 бутутов 1 даласи». **ТОЧНЫЕ физические совпадения**: KM#59a «8.67 g., Nickel Plated Steel, 28 mm» 2008/2011 ↔ вики-таблица «1 даласи … 8,67 г сталь, плак. никелем 2008 2011 2014 2016»; KM#58a «9.84 g., Nickel Plated Steel, 28.8 mm» 2008/2011 ↔ вики «50 бутутов … 2008 2011». => **circ = {58a, 59a}**; comm = {72} (Gold, Subject: «7th Conference of the African Union in Banjul», 2006 Proof-only). Даты 2006–2011.

**ru-номиналы (решения раунда):** франк склоняется (1000/2000/5000/10000 → «франков», m10=0); **CFA заглавными в обоих языках** по прецеденту chad.json («1000 франков CFA» / «1000 francs CFA») — исключение из правила нижнего регистра для акронимов; бутут склоняется как мужской род (50 → «бутутов», вики «50 бутутов»; 1 → «бутут»); даласи безличный единственный номинал → «даласи» (вики «1 даласи»). en: «1000 francs», «1000 francs CFA», «50 bututs», «dalasi».

**Металлы (ru):** Gabon всё Silver/Gold — fineness в metal_en («0.999 Silver» ×23, «0.999 Gold» ×2), ru без него («серебро»/«золото»); Gambia Nickel Plated Steel → «никелированная сталь» (существующий ключ r39/r41), KM#72 голое «Gold» → «золото». Биметаллов нет.

**Manual validation: 0 skip-артефактов, 0 overrides.** БЕЗ Rev-enrichment (решение r41 — все закоммиченные series в корпусе из Subject/Series полей): Gabon 5 чанков с Subject «65th Anniversary - Springbock on South African Coinage» получают темы; остальные 20 Gabon + 2 Gambia circ — series='' (schema-optional); Gambia KM#72 тема «7th Conference of the African Union in Banjul». Лигатурный артефакт «¿ eld» (KM#15.5 Rev) находится в чанке С Subject-полем → не протекает; U+00C0/U+00BF leaks = 0.

**`gabon.json`** (25 записей: **0 оборотных + 25 памятных**): KM#18–22 1000 франков серебро 2012; KM#15.1–15.5 1000 франков CFA springbok-серия 2012 (темы); KM#26.1/26.2/30 1000 франков CFA 2013; KM#34.1/34.2 2015; KM#38.1/38.2 2016; KM#A21/23 2000 франков CFA 2012; KM#27/31.1/31.2 2013; KM#24/32 5000 франков CFA золото; KM#25 10000 франков CFA серебро 8.991 oz. Тиражи не хранятся → notes='' у всех.

**`gambia.json`** (3 записи: **2 оборотных + 1 памятный**): KM#58a 50 бутутов никелированная сталь 2008/2011; KM#59a даласи никелированная сталь 7-sided 2008/2011; KM#72 даласи золото тема AU-конференция 2006.

**Валидация (`_r42_build_gabon_gambia.py` + `_r42_check.py`):** gabon circ=0/comm=25, gambia circ=2/comm=1 (MATCH с прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — кириллица + A-Z для CFA, nominal_en/series — без кириллицы); gabon precious+CFA checks OK (все 25 Silver/Gold; CFA заглавными в обоих языках); hard-assertions OK (KM#18 «1000 франков» 2012 0.999 Silver; KM#15.1 тема springbok; KM#A21 «2000 франков CFA»; KM#24 золото; KM#25 «10000 франков CFA»; KM#58a «50 бутутов» 2008,2011 никелированная сталь; KM#59a «даласи»; KM#72 золото тема AU); U+00C0/U+00BF leaks = 0; Gabon year-range 2012–2016, Gambia 2006–2011; JSON re-parse OK.

**Покрытие:** 11592/12278 (94%, 68 стран) → **+28 записей = 11620/12306 (94%), 70 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=70 entries=12306 errors=0` (en-поля: nominal=11934, series=6590, metal=11080), exit=0. Дельты согласованы: +28 entries/nominal_en/metal_en, **+6 series_en** (= 5 gabon springbok-тем + 1 gambia AU-тема; circ без тем), +2 страны. Оба файла скопированы в bin-копии справочников (по 70 файлов); при реальной сборке копируются автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11620/12306 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0; процессы от 06.12 живы). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 41)

### ✅ Round 41: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11592/12278 (94%)**, 68 стран, integrity 0 — Сейшельские острова: 35 чанков рупий/центов, 9 «сербских» чанков r39 вернулись домой, решение БЕЗ Rev-enrichment

**Выбор кандидата:** SEYCHELLES (смежная с SERBIA раунда 39 — начинается там, где заканчивается Serbia-секция). Recon: `_probe_r41_seychelles.py` → `r41_seychelles.txt` (boundary-форензика p1234 tail / p1235 head + truncated-census + полный дамп всех 35 чанков).

**Границы:**
- **p1233 mid**: «The Republic of Seychelles, an archipelago of 85 granite islands…» intro (L63 — это END-маркер раунда 39 Сербии) → секция начинается здесь.
- **Конец = граница страницы p1234** (p1235 начинается с «SOVEREIGN NATION / MILLED COINAGE» SHAWNEE TRIBAL NATION — вне диапазона range(1233,1235)). START-only truncation.
- Итог: **ровно 35 чанков** (KM#46.2–145), denom-dropped=0, ambiguous refs=none. Печатные страницы 1232–1233 (PDF − 1).
- **9 чанков, которые r39 исключил из Сербии через END-truncation** (KM#46.2 CENT, 47.2/47a 5 CENTS, 48.2/48a 10 CENTS, 49a 25 CENTS, 50.2 RUPEE, 51.2 5 RUPEES + KM#118) — собственные чанки Сейшел; здесь ВКЛЮЧены (коллизия refs была только проблемой для Serbia-файла).

**Классификация через ru-wiki «Сейшельская рупия»** (не Numista): circulating = «1, 5, 10 рупий + 1, 5, 10, 25 центов». **circ = 8 base-metal чанков БЕЗ Subject-полей** (регулярные дизайны: краб-муравьед, тапиока, жёлтопёрый тунец, чёрные попугаи, тритоновая раковина, плодовое дерево): KM#46.2 цент латунь 2004; KM#47.2/47a 5 центов (латунь 2003 / латунированная сталь 2007–2010); KM#48.2/48a 10 центов; KM#49a 25 центов никелированная сталь 2003–2012; KM#50.2 рупия мельхиор 2007–2010; KM#51.2 5 рупий мельхиор 2007–2010. **comm = 27**: 22 precious-metal (серебро/золото, PF-цены — папская серия 2005, юбилей Елизаветы II 2006, World Cup, юбилеи независимости, принц Джордж, Олимпиада, Ганди) + **5 base-metal памятных выпусков** (KM#118 «John Paul II memorial», KM#119 Бенедикт XVI, KM#127 80-летие Елизаветы II, KM#142 папа Франциск, KM#144 канонизация — Subject/папский дизайн + MS/PF-only цены, вне circulating-списка вики).

**Ключевое решение раунда — БЕЗ Rev-enrichment:** все закоммиченные series в корпусе происходят из Subject/Series полей (проверено: ни одного Rev-обогащённого значения в 67 файлах); Rev-текст Сейшел несёт артефакты («Description John Paul II in mitre waving» префикс KM#120/122, «nisert» garbage KM#135 — изолированный артефакт, 1 occurrence в дампе, «pro¿ le» лигатура KM#141). Консервативно: **16 comm-чанков с чистыми Subject получают темы** (John Paul II memorial, 80th Birthday of Queen Elizabeth II ×2, Canonization ×2, Pitcher Plant, Gandhi/Ghandi, World Cup ×2, Independence ×3, Birth of Prince George, Olympics Kayak, Gold Gram Giant); остальные 11 comm + 8 circ — series='' (schema-optional).

**ru-номиналы:** цент склоняется (1 цент / 2 цента / 5+ центов), рупия склоняется (1 рупия / 2 рупии / 5+ рупий) через ru_plural; безличные единственные «CENT»→«цент», «RUPEE»→«рупия» (прецедент r39 DINAR). en = source verbatim lowercased («cent», «5 cents», «250 rupees»).

**Металлы (ru):** **новый ключ Nickel Clad Steel → «никелированная сталь»** (KM#49a; семейство nickel plated/bonded steel, прецедент fiji.json) + латунь ×3 (Brass), латунированная сталь ×2 (Brass Plated Steel), мельхиор ×7 (Copper-Nickel), серебро ×14 (0.925/0.999 Silver — fineness в metal_en, ru без него), золото ×8 (0.585/0.999/0.9999 Gold). KM#138 «0.585 Gold … with 24Kt plating» → metal_en «0.585 Gold» (oz-strip + конвенция core-metal; plating-деталь опущена).

**Manual validation: 0 skip-артефактов, 0 overrides.** Даты 2003–2014 (стандартный YEAR_RE — AH-формата в этой секции нет; все 35 чанков имеют year-строки). Лигатурные артефакты («Yellow¿ n tuna» KM#48.2, «pro¿ le» KM#141, «Gold ¿ sh» KM#145) только в Obv/Rev-тексте — не протекают в Subject/Series; U+00C0/U+00BF leaks = 0.

**`seychelles.json`** (35 записей: **8 оборотных + 27 памятных**):
- Оборотные (8): KM#46.2 цент; KM#47.2/47a 5 центов; KM#48.2/48a 10 центов; KM#49a 25 центов; KM#50.2 рупия; KM#51.2 5 рупий.
- Памятные (27): 5 рупий base-metal ×5 (KM#118/119/127/142/144); 10 рупий precious ×3 (KM#126/138/141); 25 рупий precious ×16 (KM#120–145 серия); 50 рупий серебро ×1 (KM#135); 250 рупий золото ×2 (KM#122/123). Тиражи не хранятся → notes='' у всех.

**Валидация (`_r41_build_saudi.py`-шаблон → `_r41_build_seychelles.py` + `_r41_check.py`):** circulating=8 / commemorative=27 (MATCH с прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — чистый кириллический, nominal_en/series — без кириллицы); hard-assertions OK (KM#46.2 «цент» 2004 латунь; KM#49a «никелированная сталь» 2003,2007,2010,2012; KM#50.2 «рупия»; KM#118 тема «John Paul II memorial»; KM#138 metal_en «0.585 Gold»; KM#145 тема «Gold Gram Giant»; KM#122 «250 рупий» 0.9999 Gold); U+00C0/U+00BF leaks = 0; year-range 2003–2014; JSON re-parse OK.

**Покрытие:** 11557/12243 (94%, 67 стран) → **+35 записей = 11592/12278 (94%), 68 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=68 entries=12278 errors=0` (en-поля: nominal=11906, series=6584, metal=11052), exit=0. Дельты согласованы: +35 entries/nominal_en/metal_en, **+16 series_en** (= 16 comm-тем из Subject; circ без тем), +1 страна. Новый файл скопирован в bin-копии справочников (по 68 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11592/12278 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 40)

### ✅ Round 40: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11557/12243 (94%)**, 67 стран, integrity 0 — Саудовская Аравия: AH-формат дат (консервативное решение по голым AH1423), все 8 чанков = оборотные, comm=[]

**Выбор кандидата:** SAUDI ARABIA (смежная с SERBIA раунда 39 — та же страница p1231). Recon: `_probe_r40_saudi.py` → `r40_saudi.txt` (полный дамп p1231 L1–L84 + truncated-census + дамп всех 8 чанков).

**Границы:**
- **p1231 сверху**: «The Kingdom of Saudi Arabia, an independent and absolute hereditary monarchy…» intro + TITLES/RULERS (ал Сауд: Fahad AH1403-1426/1982-2005, Abdullah AH1426-/2005-) + KINGDOM/REFORM COINAGE «5 Halala = 1 Ghirsh; 100 Halala = 1 Riyal» → 8 чанков (KM#62/63/64/68/69/70/71/72).
- **END-граница = SERBIA**: intro «The Republic of Serbia, a former inland Balkan kingdom» mid-p1231 L85 (начало секции раунда 39 — уже отработана).
- Итог: **ровно 8 чанков**, denom-dropped=0, ambiguous refs=none. Печатная страница 1230 (PDF − 1). Одиночный диапазон range(1231,1232).

**Ключевая находка — AH-формат дат:** строки годов хиджра: «AH1430(2009)», «AH1427 (2006)» (AD в скобках) и голые «AH1423» БЕЗ AD-эквивалента (KM#62/63/64 — выпуски Фахада). Новый AH_AD_RE извлекает AD-год из скобок; голые AH-строки не дают года. **Консервативное решение: НЕ выводить CE из AH** — внутренние якоря SCOWC (ruler-строки «Fahad… AH1403-1426/1982-2005AD», «Abdullah… AH1426-/2005AD» + все 8 date-эквивалентов) дают постоянный сдвиг +579, но лунный год пересекает границу лет → AH1423 неоднозначен (2002 vs 2003) — без фабрикаций. 3 чанка сохранены с years='' (прецедент пустых years: armenia.json/belarus.json; years НЕ в списке обязательных bad-empty полей). **Правило skip отключено для раунда**: все 8 чанков верифицированы как реальные оборотные монеты → catalog_numbers maximized (8/8).

**Классификация через ru-wiki «Саудовский риял»** (не Numista): circulating = «монеты номиналом: 1, 5, 10, 25, 50, 100 халал, 1, 2 рияла» (инфобокс: «1, 5, 10, 25, 50, 100 халалов 1 и 2 рияла»). Все 8 чанков SCOWC — халала-номиналы (5/10/25/50/100) в базовых металлах → **circ = все 8**; comm = [] (прецедент пустого commemorative: bulgaria/croatia/libya/poland). «100 HALALA (1 Riyal)» = монета 1 риял. Precious-металлов в секции нет.

**ru-номиналы (решение раунда):** «халала» несклоняемо после числительных («5 халала», «10 халала», «25 халала», «50 халала», «100 халала») — по прецеденту r38 тетри/лари; юнит-имя верифицировано через ru-wiki «Один риял равен 100 халалам». **Скобочные эквиваленты опущены в ru** (консервативно): source «(Ghirsh)» → транслитерация «гирш», но термин вики — «керш» («риял делился на 22, позднее — на 20 кершей») — расхождение верифицируемых форм + склонение редкого существительного непроверяемо. en сохраняет полный source verbatim lowercased: «5 halala (ghirsh)», «10 halala (2 ghirsh)», «25 halala (1/4 riyal)», «50 halala (1/2 riyal)», «100 halala (1 riyal)».

**Металлы (ru):** мельхиор ×6 (Copper-Nickel; KM#69 без веса/диаметра — «Copper-Nickel Ruler: …» leak-fix через Ruler:-split в metal-regex) + биметалл: Cu-Ni-центр/латунное кольцо ×1 (KM#71 25 халала) + биметалл: латунь-центр/Cu-Ni-кольцо ×1 (KM#72 100 халала) — паттерн r38 KM#94.

**Manual validation: 0 skip-артефактов, 0 overrides.** Даты 2006–2015 (AD-эквиваленты); KM#62/63/64 years='' (голый AH1423). Лигатурные артефакты: «four-fi fths» в intro (вне чанков) — не протекают; U+00C0/U+00BF leaks = 0.

**`saudiarabia.json`** (8 записей: **8 оборотных + 0 памятных**):
- Оборотные (8): KM#69 5 халала мельхиор 2009; KM#62/70 10 халала (Фахад AH1423 / Абдулла 2009); KM#63/71 25 халала (KM#71 биметалл 2006/2009/2012/2014); KM#64/68 50 халала (KM#68 2006/2007/2010/2013/2015); KM#72 100 халала биметалл 2006/2008. Памятных нет → comm=[]. Тиражи не хранятся → notes='' у всех.

**Валидация (`_r40_build_saudi.py` + `_r40_check.py`):** circulating=8 / commemorative=0 (MATCH с прогнозом); ambiguous={}; bad-empty=0; literals check OK (nominal/metal — чистый кириллический, nominal_en — без кириллицы); hard-assertions OK (KM#69 «5 халала» 2009 мельхиор; KM#62 years='' голый AH; KM#71/72 биметалл-паттерны); U+00C0/U+00BF leaks = 0; year-range 2006–2015; JSON re-parse OK.

**Покрытие:** 11549/12235 (94%, 66 стран) → **+8 записей = 11557/12243 (94%), 67 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=67 entries=12243 errors=0` (en-поля: nominal=11871, series=6568, metal=11017), exit=0. Дельты согласованы: +8 entries/nominal_en/metal_en, **+0 series_en** (= у Saudi нет тем: comm=0 и circ без Subject-полей). Новый файл скопирован в bin-копии справочников (по 67 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11557/12243 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 39)

### ✅ Round 39: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11549/12235 (94%)**, 66 стран, integrity 0 — Сербия: классификация через ru-wiki «Сербский динар» (именные 20-динаровые = оборотные), page-break чанк KM#54, коллизия KM# с Seychelles отсечена END-truncation

**Выбор кандидата:** SERBIA (регион S отработан в r36; выбран вместо TURKS & CAICOS/TUVALU — рискованные mid-page-переходы). Recon: `_probe_r39_serbia.py` → `r39_serbia.txt` (boundary-форензика + census p1230–1235 + полный дамп чанков p1232–1233), `_probe_r39_p1233.py` (точная раскладка строк p1233: Serbia tail + mystery CENT/RUPEE chunks + Seychelles intro L63), `_probe_r39_serbia2.py` (дамп сербской части p1231 L85+ + truncated-parse verification: 27 чанков, denom-census только DINAR/DINARA, ambiguous=none).

**Границы:**
- **p1230**: хвост SAN MARINO (EURO silver) — инертен, вне диапазона.
- **p1231 MID-PAGE**: SAUDI ARABIA (HALALA/RIYAL) до L84; «The Republic of Serbia, a former inland Balkan kingdom» intro на L85 + MONETARY SYSTEM «100 Para = 1 Dinara» + REPUBLIC/STANDARD COINAGE → первые 4 чанка (KM#34/39/48/54 bare DINAR).
- **p1232**: 15 чанков (2/5/10/20 DINARA — монастырский дизайн Грачаница/Крушедол/Студеница/храм Саввы + именные Тесла/Д. Обрадович/Миланкович + Универсиада-2009).
- **END-граница = SEYCHELLES**: intro «The Republic of Seychelles, an archipelago of 85 granite» mid-p1233 L63. **Критично: после интро идут чанки Сейшельских островов с коллизией номеров KM# (46.2 CENT, 47.2/47a 5 CENTS, 48.2/48a 10 CENTS, 49a 25 CENTS, 50.2 RUPEE, 51.2 5 RUPEES, 118 5 RUPEES — морские дизайны «Mud Crab»/«Tapioca plant»/«Black parrot»), которые матчат STRICT_RE** — END-truncation отсекает все 9; DENOM_KEEP_RE (DINAR|DINARA) — вторая сеть безопасности. MINT SETS-приложение Сербии на p1233 («KM34-38» без «#») инертно для STRICT_RE.
- Итог: **ровно 27 чанков** (KM#34–62), denom-dropped=0, ambiguous refs=none, no-year=0. Печатные страницы 1230–1232 (PDF − 1).

**Page-break чанк KM#54:** дизайн «4.20 g., Copper Plated Steel, 20 mm. Obv: Arms, À at bottom crown above shield» обрывается внизу p1231; строки годов 2011–2016 продолжаются сверху p1232 (после running-header «SERBIA 1231», отфильтрованного NOISE_RE). Конкатенация lines_all по range(1231,1234) держит их внутри чанка → years=2011—2016.

**Классификация через ru-wiki «Сербский динар»** (не Numista): circulating = 1/2/5/10/20 динаров, включая именные 20-динаровые монеты (Тесла 2006 KM#42, Обрадович 2007 KM#47, Миланкович 2009 KM#52, Вайферт 2010 KM#61, Андрич 2011 KM#53, Пупин 2012 KM#62) и Универсиаду-2009 (KM#51) — тиражи 500K–1M, цены VF/XF/MS. Точные физические матчи: KM#35↔«2 динара Грачаница 5.24г 22мм 2003», KM#46↔5.15г Cu+Ni+Zn (= «Nickel-Brass» у Krause), KM#49↔5.05г, KM#37/41↔«10 динаров Студеница 7.77г 26мм», KM#38↔«20 динаров храм Святого Саввы 9.00г 28мм», KM#36↔«5 динаров Крушедол 6.23г» → **circ = все 22 base-metal чанка**; comm = 5 precious (KM#43/59 серебро 1000 DINARA Тесла/Д. Обрадович; KM#44/60 золото 5000 DINARA; KM#45 золото 10000 DINARA — только PF-цены).

**Enrichment 5 чанков из Rev-текста** (manual validation): KM#43/44/45 «Nikola Tesla», KM#59/60 «Dimitrije Obradovic». Темы заполнены у всех 5 памятных записей. Circ-записи с Subject из источника: KM#47 «Dositej Obradovic, 1742-1811», KM#51 «25th Summer Universiade, Belgrade» (оборотные с темами — не enrichment, а Source Subject).

**ru-номиналы (верифицировано через ru-wiki, не Numista):** динар СКЛОНЯЕТСЯ: «1 динар», «2 динара», «5/10/20/1000/5000/10000 динаров» через ru_plural; en — source spelling verbatim lowercased («dinar», «2 dinara», …).

**Металлы (ru, прецеденты-верифицированные):** медно-никель-цинковый сплав ×14 (Copper-Nickel-Zinc; kazakhstan/fiji/newzealand) / никелевая латунь ×4 (Nickel-Brass; india/greatbritain) / сталь, плакированная медью ×4 (Copper Plated Steel; мажоритет 69x/23 файлов vs 25x «покрытая медью» — европейские раунды используют «плакированная») / серебро ×2 (0.925 Silver verbatim в en) / золото ×3 (0.900 Gold).

**Лигатурные артефакты:** «À at bottom crown above shield» (KM#54/55/56/57 Obv) и «pro¿ le» (KM#52 Rev) — только в Obv/Rev-тексте чанков БЕЗ Subject/Series → не протекают в выходные поля; LIG_FIX пуст; проверка утечек U+00C0/U+00BF = 0. Кириллическая легенда KM#47 «ɊȿɉɍȻɅɂɄȺ ɋɊȻɂJȺ - REPUBLIKA SRBIJA» (Obv. Legend) — не в Subject → не протекает.

**Manual validation: 0 skip-артефактов, 0 overrides** — все 27 чанков валидны. Даты 2003–2016 (KM#34 первый динар республики 2003; KM#54/55/56 до 2016).

**`serbia.json`** (27 записей: **22 оборотных + 5 памятных**):
- Оборотные (22): 1 динар KM#34/39/48/54; 2 динара KM#35/46/49/55 (Грачаница); 5 динаров KM#36/40/56 (Крушедол); 10 динаров KM#37/41/51/57 (Студеница + Универсиада-2009); 20 динаров KM#38/42/47/52/61/53/62 (храм Саввы + Тесла/Д. Обрадович/Миланкович/Вайферт/Андрич/Пупин). Памятные (5): серебро 1000 DINARA KM#43/59 (Тесла/Д. Обрадович), золото 5000 DINARA KM#44/60, золото 10000 DINARA KM#45. Тиражи не хранятся → notes='' у всех.

**Валидация (`_r39_build_serbia.py` + `_r39_check.py`):** circulating=22 / commemorative=5 (MATCH с прогнозом); skipped=0; ambiguous={}; bad-empty=0; comm-no-series=0; literals check OK (nominal/metal — чистый кириллический, nominal_en/series_en — без кириллицы); hard-assertions OK (KM#34 «динар» 2003—2004 Cu-Ni-Zn; KM#54 page-break years=2011—2016 «сталь, плакированная медью»; KM#36 «5 динаров»; KM#47/51 темы; KM#43 «1000 динаров» серебро Tesla; KM#45 «10000 динаров» золото Tesla); CENT/RUPEE leak check = 0 (Seychelles safety net); U+00C0/U+00BF leaks = 0; year-range 2003–2016; JSON re-parse OK.

**Покрытие:** 11522/12208 (94%, 65 стран) → **+27 записей = 11549/12235 (94%), 66 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=66 entries=12235 errors=0` (en-поля: nominal=11863, series=6568, metal=11009), exit=0. Дельты согласованы: +27 entries/nominal_en/metal_en, **+7 series_en** (= 5 памятных с темами + 2 circ с Subject-темами KM#47/51). Новый файл скопирован в bin-копии справочников (по 66 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11549/12235 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 38)

### ✅ Round 38: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11522/12208 (94%)**, 65 стран, integrity 0 — Грузия: классификация через ru-wiki «Грузинский лари», обнаружен и исправлен лигатурный артефакт text-layer

**Выбор кандидата:** GEORGIA. Recon в зондах: `_probe_r38_tcai.py` (регион TURKS & CAICOS/TUVALU p1387–1401 — ОТКЛОНЁН: mid-page-переходы, хвост Turkmenistan TENGE на p1388 до «STANDARD COINAGE» L50 + Tuvalu→Uganda shilling-переход на p1401) → пивот на чистый кандидат GEORGIA (`_probe_r38_georgia.py`): секция = одна страница p585 (KM#89–108), валюта лари (100 Thetri = 1 Lari).

**Границы:**
- **p584**: хвост GAMBIA (FRANCS CFA/DALASI/BUTUTS) — инертен, отсекается START-truncation.
- **p585 сверху**: «Georgia (formerly the Georgian Social Democratic Republic under the U.S.S.R.)» intro + STANDARD COINAGE (лари/тетри KM#89–105) + подsubsection **BULLION COINAGE** («Golden Fleece» золото KM#96–101).
- **END-граница = GERMANY**: running-header «GERMANY - FEDERAL REPUBLIC 585» на p586 фильтруется NOISE_RE, поэтому END-маркер = intro-строка «The Federal Republic of Germany» (не фильтруется). **Критичный фикс раунда**: header нельзя использовать как END — строка отфильтруется как шум и assert падает.
- Итог: **ровно 19 чанков** (KM#89–108), denom-dropped=0, ambiguous refs=none, no-year=0. Печатные страницы 584–585 (PDF − 1).

**Ключевая находка — лигатурный артефакт text-layer:** лигатура «fl» извлекается как «À » (U+00C0 + пробел). Внутреннее доказательство: ~1900 контекстов все fl-совместимы («ButterÀ y»=Butterfly, «Harry À ying»=Flying, «MouÀ ons»=Mouflons, «TU-144 À ying»); в том же файле присутствует чистое «Lighting of the Olympic Flame» и искажённое «Lighting the À ame». Subject KM#107 «13th European Youth Olympic Festival - TiÀ is» → **«Tiflis»** (идеальное позиционное совпадение T-i-[fl]-i-s; en-wiki подтверждает: 13-й EYOF 2015 проведён в Тбилиси, Грузия). LIG_FIX-карта в parse_section; проверка утечек U+00C0 в выходных строках = 0. (Второй артефакт ¿=«fi» обнаружен в файле, но в Грузию не протекает.)

**Классификация через ru-wiki «Грузинский лари»** (не Numista): circulating-монеты = 5/10/20/50 тетри + 1/2 лари (дизайн 2006). Точные физические матчи: KM#89 (50 тетри Cu-Ni 24mm 2006 «Rev: Value» ↔ wiki «50 тетри мельхиор 24мм 2006»), KM#90 (лари Cu-Ni 26.2mm 2006 «Rev: Value» ↔ wiki «1 лари 26.2мм 7.8г»), KM#94 (2 лари биметалл Al-бронза/Cu-Ni 27mm 2006 «Rev: Large value» ↔ wiki «2 лари кольцо мельхиор/центр») → **circ={KM#89,90,94}** (3). Все остальные → памятные: silver/gold (World Cup KM#95, UEFA KM#92/103, нефтепровод Баку-Тбилиси-Джейхан KM#93/102, День св. Георгия KM#106, EYOF-2015 KM#107, юбилей лари KM#108, Пекин-2008 KM#104/105) + 6 BULLION «Golden Fleece» золото (KM#96–101).

**Enrichment 12 чанков из Rev-текста** (manual validation): KM#92/103 «UEFA Winners Cup and soccer player», KM#93/102 «Map with “Baku-Tbilisi-Ceyhan” route», KM#104/105 «Exterior of Bird’s Nest Stadium, torch», KM#96–101 «Golden Fleece» (source-typo KM#97 «Golden Feece» сохранён verbatim по конвенции r36). Темы заполнены у всех 16 памятных записей (4 из Subject + 12 из Rev).

**ru-номиналы (верифицировано через ru-wiki, не Numista):** лари и тетри НЕсклоняемы («1 лари», «2 лари», «50 тетри»); en — source spelling verbatim lowercased («lari», «2 lari», «50 thetri»).

**Металлы (ru):** серебро ×7 (пробы 0.900/0.925/0.999 verbatim в en) / золото ×7 / мельхиор ×4 / биметалл: алюминиевая бронза в центре, медно-никелевый сплав (мельхиор) в кольце ×1.

**Manual validation: 0 skip-артефактов, 0 overrides** — все 19 чанков валидны; circ-группа подтверждена точными физическими матчами с ru-wiki. Даты 2004–2015 (KM#95 World Cup датирован 2004; KM#107/108 EYOF/юбилей лари — 2015).

**`georgia.json`** (19 записей: **3 оборотных + 16 памятных**):
- Оборотные (3): KM#89 50 тетри мельхиор 2006; KM#90 лари мельхиор 2006; KM#94 2 лари биметалл 2006. Памятные (16): серебро World Cup/UEFA/нефтепровод/св. Георгий/EYOF/юбилей лари/Пекин-2008 + золото .900 Пекин + 6 bullion «Golden Fleece» золото. Тиражи не хранятся → notes='' у всех.

**Валидация (`_r38_build_georgia.py` + `_r38_check.py`):** circulating=3 / commemorative=16 (MATCH с прогнозом); skipped=0; ambiguous={}; bad-empty=0; comm-no-series=0; literals check OK (nominal/metal — чистый кириллический, nominal_en/series_en — без кириллицы); spot-checks KM#89/90/94/107/97/95 корректны (KM#107 series='13th European Youth Olympic Festival - Tiflis'); year-range 2004–2015; JSON re-parse OK.

**Покрытие:** 11503/12189 (94%, 64 стран) → **+19 записей = 11522/12208 (94%), 65 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=65 entries=12208 errors=0` (en-поля: nominal=11836, series=6561, metal=10982), exit=0. Дельты согласованы: +19 entries/nominal_en/metal_en, **+16 series_en** (= только 16 памятных с темами; 3 circ без тем). Новый файл скопирован в bin-копии справочников (по 65 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11522/12208 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 37)

### ✅ Round 37: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11503/12189 (94%)**, 64 стран, integrity 0 — Rwanda: классификация через ru-wiki «Франк Руанды», обнаружена пропущенная секция SAHARAWI (mid-page, без running-header)

**Выбор кандидата:** RWANDA. Recon в зондах: `_probe_r37_sectionmap.py` — **полная карта 167 секций SCOWC через running-headers** (revealed ~100 недостающих стран/территорий → систематический бэклог); `_probe_r37_gaps.py` (gap-диапазоны p1214–1219 / p1386–1391); `_probe_r37_rwanda.py` + `rwanda2.py` (boundary-форензика p1213–1216 + дамп всех чанков). RWANDA — первый по page-priority из разведанных gap-кандидатов.

**Границы (ключевой находка раунда):**
- **p1213–1214**: хвост RUSSIA (Y# 1117/1165/1350 = 25000 ROUBLES золото) — префикс Y# (не KM#), инертен для STRICT_RE, отсекается START-truncation.
- **p1214 MID-PAGE**: «The Republic of Rwanda» intro + STANDARD COINAGE (франки KM#22–45) → первый чанк. Секция стартует не с начала страницы (intro на L39).
- **END-граница = SAHARAWI ARAB DEMOCRATIC REPUBLIC** (mid-p1215): «The Saharawi Arab Democratic Republic, located in northwest Africa… Formerly known as Spanish Sahara» + песеты KM#54 1000 PESETAS. **Критично: секция Сахарави НЕ имеет собственного running-header** (mid-page внутри страницы с header «RWANDA»), поэтому автоматическая section-map её ПРОПУСТИЛА — END-truncation по intro-строке надёжнее карты headers.
- Итог: **ровно 21 чанк** (KM#22–45, франки), denom-dropped=0, ambiguous refs=none, no-year=0. Печатные страницы 1213–1214 (PDF − 1).

**Классификация через ru-wiki «Франк Руанды»** (не Numista): таблица circulating-монет = 1/5/10/20/50/100 франков. Точные физические матчи: KM#22 (Al 16mm 2003 ↔ wiki «1 франк алюминий 16мм 2003»), KM#23/33 (латунированная сталь 20mm 2003/2009), KM#24/34 (2003/2009), KM#25/35 (никелированная сталь 20mm рубчатый гурт), KM#26/36 (24mm 2003/2009/2011), KM#32 (биметалл Cu-центр/Cu-Ni-кольцо 2007) → **circ={KM#22,23,33,24,34,25,35,26,36,32}** (10). Все silver/gold чанки → памятные: KM#28 200ф золото Dian Fossey; KM#30/31/27/44 500ф серебро (бананы/Euro Parity/Olympic-2008/Snake); KM#29 1000ф серебро+золото слоны; KM#45 1000ф серебро Horse; KM#39/37/38/43 50ф серебро карта Африки + животные (Zebra/Two Rhinos/Two cheetahs/two impala).

**Enrichment 6 чанков из Rev-текста** (manual validation): KM#39 «Map of Africa, Zebra», KM#37 «Map of Africa, Two Rhinos at lower left», KM#38 «Map of Africa, Two cheetahs at lower left», KM#43 «Map of Africa, two impala at left», KM#30 «Stalk of bananas on leaves», KM#29 «Gilt elephant family of four with diamonds inset in eyes». **REV_RE-терминатор расширен «Rev. Legend:»** — обрезал хвост легенды у KM#29 («…eyes Rev. Legend: AFRICAN ELEPHANT» → тема чистая без легенды).

**Metal-fix (ключевые находки):**
- **KM#29 «0.999 Silver and Gold»**: mm-regex расширен альтернативой `Silver\s+and\s+Gold` → metal_en «0.999 Silver and Gold», ru **«серебро и золото»** (ru_metal: combined silver+gold case до отдельных проверок).
- **KM#35/KM#32 metal без префикса «X g.,»** (строка начинается прямо с металла: «Nickel Plated Steel, 20 mm.» / «Bi-Metallic Copper center in Copper-Nickel ring, 27 mm.») — mm-path с опциональной grams-группой обрабатывает корректно.
- **«Brass Plated Steel»** → translate_metal_ru: добавлен ключ ПЕРЕД generic «brass» → ru **«латунированная сталь»** (parallel с «никелированная сталь»).

**Даты**: KM#27 Subject «Olympic Games 2008 - Peking, marathon races», но date-line = **2006** (year-scan только после «Date Mintage», не захватывает «2008» из subject-текста). Годы 2002–2014.

**ru-номиналы (верифицировано через ru-wiki «Франк Руанды», не Numista):** франк — склоняемый (1 франк / 2–4 франка / 5+ франков); все наши числители (5/10/20/50/100/200/500/1000) → «франков»; bare FRANC (KM#22) → «франк» (конвенция r36: bare DOLLAR → «доллар»). en — source spelling verbatim lowercased («franc», «5 francs», …).

**Металлы (ru):** серебро ×9 (пробы 0.900/0.925/0.999 verbatim в en) / латунированная сталь ×4 / никелированная сталь ×4 / золото ×1 / серебро и золото ×1 / алюминий ×1 / биметалл: медь в центре, медно-никелевый сплав (мельхиор) в кольце ×1. Precious-пробы в en verbatim; ru — без пробы (конвенция раундов).

**Manual validation: 0 skip-артефактов, 0 overrides** — все 21 чанк валидны; 6 enrichment верифицированы raw-дампами; circ-группа подтверждена точными физическими матчами с ru-wiki. Source-аномалия задокументирована: KM#22 SCOWC «0.07 g.» vs ru-wiki «0,7 г» (10× расхождение — источник; диаметр 16mm + год 2003 + материал Al совпадают точно).

**`rwanda.json`** (21 запись: **10 оборотных + 11 памятных**):
- Оборотные (10): KM#22 1 франк Al 2003; KM#23/33 5ф лат.сталь; KM#24/34 10ф; KM#25/35 20ф ник.сталь; KM#26/36 50ф; KM#32 100ф биметалл 2007. Памятные (11): золото Dian Fossey KM#28; серебро 500ф KM#30/31/27/44; серебро+золото слоны KM#29; серебро 1000ф Horse KM#45; серебро 50ф animal/map KM#39/37/38/43. Темы: 11/11 памятных заполнены. Тиражи не хранятся → notes='' у всех.

**Валидация (`_r37_build_rwanda.py` + `_r37_check.py`):** circulating=10 / commemorative=11 (MATCH с прогнозом); skipped=0; ambiguous={}; bad-empty=0; comm-no-series=0; literals check OK (nominal/metal — чистый кириллический, nominal_en/series_en — без кириллицы); spot-checks KM#22/32/29/45/27/30 корректны (KM#29 metal='серебро и золото'); year-range 2002–2014; JSON re-parse OK.

**Покрытие:** 11482/12168 (94%, 63 стран) → **+21 запись = 11503/12189 (94%), 64 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=64 entries=12189 errors=0` (en-поля: nominal=11817, series=6545, metal=10963), exit=0. Дельты согласованы: +21 entries/nominal_en/metal_en, **+11 series_en** (= только 11 памятных с темами; 10 circ без тем). Новый файл скопирован в bin-копии справочников (по 64 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11503/12189 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 36)

### ✅ Round 36: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11482/12168 (94%)**, 63 стран, integrity 0 — Sierra Leone: классификация через ru-wiki, 37 enrichment из Rev-текста

**Выбор кандидата:** SIERRA LEONE (~194 чанков по первичной карте). Recon в 7 зондов (`_probe_r36_sierra*.py`): карта страниц p1236–1245, per-page census с denom-цензами, intro-map, raw-дампы suspect-чанков (precious-no-subject + 28 circ-кандидатов), boundary-проверка p1245, WWII-line forensics (подтверждено: все «Planes in flight»/«Tank, plane» строки внутри уже извлечённых чанков KM#315–320/KM#339–344, ничего не потеряно).

**Границы:**
- **p1234**: хвост SEYCHELLES (RUPEES) → **p1235: SHAWNEE TRIBAL NATION** («SOVEREIGN NATION»/«MILLED COINAGE», золото, «THE SOVEREIGN NATION OF THE SHAWNEE TRIBE», «EXPEDITION OF DISCOVERY») — племенная секция, НЕ страна → пропуск (документировано), отсекается START-truncation.
- **p1236 L101**: «The Republic of Sierra Leone» intro + MONETARY SYSTEM («Beginning 1964, 100 Cents = 1 Leone») + REPUBLIC + STANDARD COINAGE (леоны: KM#295/302/296/346) → первый чанк. Секция стартует MID-PAGE.
- **DOLLAR DENOMINATED COINAGE** — подsubsection внутри секции (p1237): dollar-чеканка KM#198–383 (foreign-unit collector series).
- **MINT SETS/PROOF SETS appendix** p1245: инертен («MS2 2006 (4) — KM# 334-337», «PS7 ... KM# 330-333», «PS8 ... KM# 334a-337a» — range-форматы не матчат STRICT_RE).
- **p1245 L33**: «The Republic of Singapore» intro → END truncation. Итог: **ровно 194 чанков** (4 леоне + 190 долларов), denom-dropped=0, ambiguous refs=none, no-year=0, unknown-metal=0. Печатные страницы 1235–1244 (PDF − 1).

**Ключевые находки раунда (`_r36_build_sierra.py`):**
- **Классификация через ru-wiki «Леоне (денежная единица)»** (не Numista): таблица circulating-монет Сьерра-Леоне = только леоне (10/50/100 леоне 1996, 20 леоне 2003, 500 леоне 2004). Точные физические матчи: KM#295 (3.92 g., Copper-Nickel, 21.7 mm., Rev: Chimpanzee facing, 2003 ↔ wiki «20 леоне Cu+Ni 21,7мм 3,92г шимпанзе 2003») и KM#296 (7.20 g., Bi-Metallic Stainless Steel center in Brass ring, 24 mm., 2004 ↔ wiki «500 леоне кольцо: латунь центр: сталь 24мм 7,2г 2004») → **circ={KM#295, KM#296}**. Все dollar-чеканки → памятные: MONETARY SYSTEM леоне-базисная (доллары — foreign-unit collector series); KM#364–369 Cu-Ni «DOLLAR (100 Cents)» зеркалят серебряные KM#370–374 (Diana Monkey/Capuchin/Chipanzee/Orangutan/Mountain Gorilla/Agile Gibon); KM#297/300 Cu-Ni зеркалят серебряные KM#298/301 (Nelson Mandela/Ronald Reagan); KM#322/323 — папы (John Paul II / Benedict XVI and St. Peter's).
- **Enrichment 37 чанков из Rev-текста** (manual validation raw-дампами `_probe_r36_sierra5/6.py`): 11 precious без Subject/Series (KM#294 «Multicolor Astro Boy cartoon», KM#298/299 «Nelson Mandela», KM#301 «Ronald Reagan», KM#307 «Giraffe», KM#351 «Mountain Gorilla», KM#370–374 приматы) + 26 base-dollars (KM#297/300, KM#304–306 Giraffe/Crocodile/Hippo in water, KM#308–314 Stegosaurus/Tyrannosaurus Rex/Triceratops/Lion/Dromedary Camel/Chimpanzee/Impala, KM#321 Mountain Gorillia, KM#322 John Paul II…, KM#323 Benedict XVI…, KM#324 Brontosaurus, KM#326–329 Cheetah/Zebra/Rhino/African elephant, KM#364–369 приматы). Опечатки источника сохранены verbatim: «Chipanzee» (KM#366/373), «Agile Gibon» (KM#369/374), «Mountain Gorillia» (KM#321), «Battle of Britian» (KM#315), «80th Bithday» (KM#335), «Elizabeth Ii» (KM#335a). REV_RE строгий «Rev:» (колонт) — не ловит «Rev. Legend:».
- **Metal-leak fix**: KM#315–320 формат «Copper-Nickel  Series: 60th Anniversary End of WW II Subject: ...» → mm-path split расширен маркерами Subject:/Series: → metal «Copper-Nickel» (было «Copper-Nickel Series: 60th...»×6).
- **WWII-серия**: KM#315–320 (Cu-Ni dollars) + KM#339–344 (silver 10 DOLLARS) несут BOTH Series («60th Anniversary [of] End of WW II») и Subject (названия битв); theme = subject or series → имя битвы. «Obv. Legend: REPUBLIC OF SIERRA LEONE» — inert-поле; терминаторы «Obv:» (с колонт) его не задевают.
- **KM#330–333** silver 10 DOLLARS: Series «Crown Jewels» (Imperial State crown / Sword of State и т.д.) — именно они реферятся в PROOF SETS appendix PS7. Letter-suffix чанки KM#334a/335a/336a/337a/338a существуют как отдельные записи (silver-версии Cu-Ni коммеморативов).
- **KM#337a**: metal «0.9167 Silver» verbatim (22k-проба у серебра — аномалия источника, precious → comm), Subject «80th Birthday of Queen Elizabeth II».
- **Даты**: «ND (2004)» (KM#302) и «ND-2004» (KM#346) → год 2004 через ND-tolerant regex; no-year чанков = 0. Годы 2001–2012; разрывы («2010, 2012» у KM#380–383 London Olympics) → comma-формат format_years.
- **Denom spelling-варианты verbatim в en**: «Summer Olympics, London» vs «Summer Olympics - London» (KM#376–383), «P'an Ku» с апострофом U+2019.

**ru-номиналы (верифицировано через ru-wiki «Леоне (денежная единица)», не Numista):** леоне — несклоняемое («20 леоне», «100 леоне», «500 леоне»; wiki: «монеты в 10, 50 и 100 леоне», «в 2003 — 20 леоне, в 2004 — 500 леоне»); доллар — склоняемое (1 доллар / 2 доллара / 5+ долларов; все наши числители кратны 10 → «долларов»); «DOLLAR (100 Cents)» → «доллар (100 центов)». **Баг пойман и исправлен**: первая сборка дала untranslated «DOLLAR (100 CENTS)»×12 (denom_display приводит строку к верхнему регистру, а проверка была точного совпадения с mixed-case источником «DOLLAR (100 Cents)») → fix `.upper()`-сравнением; повторная сборка чистая (literals check OK).

**Металлы (ru):** медно-никелевый сплав (мельхиор) ×81 / серебро ×65 / золото ×46 / биметалл: нержавеющая сталь в центре, латунь в кольце ×1 (KM#296) / бронза ×1 (KM#346). Precious-пробы verbatim в en (0.925/0.999/0.9999 Silver, 0.999/0.9999/0.375 Gold, 0.9167 Silver); ru — без пробы (конвенция раундов).

**Manual validation: 0 skip-артефактов, 0 overrides** — все 194 чанка валидны; 37 enrichment верифицированы raw-дампами; circ-пара подтверждена точными физическими матчами с ru-wiki. Source-аномалии задокументированы verbatim (опечатки выше; mojibake «À ank» в теме KM#363 — источник).

**`sierraleone.json`** (194 записи: **2 оборотных + 192 памятных**):
- Оборотные (2): KM#295 20 леоне Cu-Ni 2003; KM#296 500 леоне биметалл 2004. Памятные (192): silver/gold dollar-серии (Chinese zodiac Year of the Snake/Horse, P'an Ku, The Big Five, Big Cats, RMS Titanic, Queen's Golden Jubilee, Olympics 2004/2010/2012, Crown Jewels, WWII-битвы 60th Anniversary, Michael Jackson Death, Princess Diana 10th Anniversary, Marian Shrines, World Cup Soccer, приматы/животные/динозавры) + leone-коммеморативы (40th Anniversary Bank of Sierra Leone KM#302/346). Темы: 192/192 заполнены. Номиналы: доллар, N DOLLARS (10–2500), dollar (100 cents), 20/100/500 леоне. Тиражи не хранятся → notes='' у всех.

**Валидация (`_r36_build_sierra.py` + `_r36_check.py`):** circulating=2 / commemorative=192 (MATCH с прогнозом); skipped=0; ambiguous={}; bad-empty=0; comm-no-series=0; literals check OK (nominal/metal — чистый кириллический, series_en/nominal_en — без кириллицы); spot-checks KM#295/296/302/315/330/337a/346/380/294 корректны; year-range 2001–2012; JSON re-parse OK.

**Покрытие:** 11288/11974 (94%, 62 стран) → **+194 записей = 11482/12168 (94%), 63 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=63 entries=12168 errors=0` (en-поля: nominal=11796, series=6534, metal=10942), exit=0. Дельты согласованы: +194 entries/nominal_en/metal_en, +192 series_en (= все памятные с темами; 2 circ без тем). Новый файл скопирован в bin-копии справочников (по 63 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11482/12168 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 35)

### ✅ Round 35: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11288/11974 (94%)**, 62 стран, integrity 0 — Israel без единого override (все precious-чанки уже имели темы)

**Выбор кандидата:** ISRAEL — крупнейшая из оставшихся быстрых секций (~209 чанков по первичной карте). Recon в 6 зондов (`_probe_r35_israel*.py`): карта страниц p733–746, per-page census (18/14/15/16/31/17/14/16/14/21/15/18), denom-ценз с spelling-вариантами, дампы соседей, raw-чанки suspect-рефов, валидация year-regex на синтетических кейсах.

**Границы (`_probe_r35_israel.py` + `israel2/3.py`):**
- **p733**: ISLE OF MAN-хвост (KM#1467/1486 ANGEL/NOBLE, их MINT SETS L22 / PROOF SETS L40 appendix) → Israel intro L55 «The state of Israel» + HEBREW COIN DATING (JE-дата: JE = AD + 3760; Hanukka-аномалия 3761) + AD/JE-таблица 2001–2019 + MINT MARKS ((m)/(o)/(s)) → первый чанк. Секция стартует MID-PAGE под stale-заголовком «732 ISLE OF MAN».
- **Israel MINT SETS appendix** p745 L135 → p746: все рефы инертны («KM#163b, 172-174» без пробела; «MS92»…«MS109» — иной префикс).
- **p746 L176**: «The Italian Republic» intro → END truncation. LIRA×5 + 2/5/10 LIRE×9 (Italy, KM#91/94/92/93...) отсеаны двойной truncation (start «The state of Israel» + end «The Italian Republic»). Итог: **ровно 212 Israel-чанков**, denom-keep отсёк 0 (ANGEL/NOBLE/LIRA не протекли), дублей рефов нет. Печатные страницы 732–745 (PDF − 1).

**Ключевые находки раунда (`_r35_build_israel.py`):**
- **JE-date year-regex**: оборотные монеты датированы «JE5761 (2001)» (JE + CE в скобках), памятные — «JE5761-2001» (JE-CE через дефис). Regex `^\s*(?:JE\s*\d+\s*[-(]?\s*\(?)?(\(?\s*)?((?:19|20)\d{2})(?![0-9])` покрывает оба формата + India-style «(2012)» + plain годы. **Hanukka dual-date аномалия** «JE5769-2008» (KM#444: JE5769 = AD 2008–2009, Hanukka в конце JE-года) → извлекается 2008 корректно. Source-опечатка «JE57777-2017» (KM#551) поглощена greedy `\d+`. Год 2000 вне [2001,2018] → years='' консервативно: **KM#349** (2 NEW SHEQALIM silver, Subject «Wild Goat and Acacia Tree», дата «JE5761-2000») — сохранён как comm по Subject. Первый год чанков: 2001–2017 (распределение 6–18 на год).
- **Новые металлы/маппинги**: Nickel Plated Steel и Nickel Bonded Steel → «никелированная сталь» (compound-маппинги до bare 'nickel'/'steel'); Aureate Bonded Bronze → «позолоченная бронза» (до bare 'bronze'). Биметалл KM#270/315: «Bi-Metallic Aureate Bonded Bronze center in Nickel Bonded Steel ring» → «биметалл: позолоченная бронза в центре, никелированная сталь в кольце».
- **KM#518/521** (10 NEW SHEQALIM, серии Biblical Art / Views of Israel, 2013): «16.96 g., 0.917 Bi-Metallic 0.500 oz.» — precious-content биметалл без указания составных металлов. tm-regex расширен опциональной пробой-префиксом `(?:0\.\d+\s+)?` перед Bi/Tri-Metallic → metal_en «0.917 Bi-Metallic» (oz-strip по конвенции), ru «биметалл» (консервативно, источник не называет металлы). Siblings серии: 516/520 silver 0.999, 517 gold 0.999, 519 silver 0.925 — все с темами.
- **Denom spelling-варианты источника сохранены verbatim в en**: SHEQEL/SHEKEL (одиночные), SHEQALIM/SHEKELS (множественные) — SCOWC печатает оба написания; ru-перевод схлопывает их в единое «шекель».
- **A-префикс реф**: KM# A503 (NEW SHEQEL, 0.999 Gold, «Daniel in the Lions' Den», 2012) — сохранён as-is «KM# A503» (India-конвенция).
- **ru-номиналы верифицированы через ru-wiki** («Шекель», «Израильская агора» — не Numista): шекель — мужской род: 1 шекель / 2 шекеля / 5+ шекелей (wiki: «10 шекелей», «½, 1, 2, 5 и 10 шекелей»); агора — женский род: 1 агора / 2 агоры / 5+ агор (wiki: «монета в 5 агор», «10 агор»); прилагательное «новых» с числительными («2 новых шекеля», «10 новых шекелей»); дробь «1/2 NEW SHEQEL» → «1/2 нового шекеля».

**Manual validation: 0 overrides** (первый раунд без единого override'а):
- **185 precious-чанков** (0.925/0.999/0.9999 Silver, 0.917/0.999/0.9999/0.9166 Gold) — **все 185 имеют Subject/Series** (в отличие от India, где 4 precious-чанка требовали enrichment из MINT SETS). comm-no-series = 0.
- **19 base-with-theme** → comm: Hanukka-серия (KM#172/173/174 Aluminum-Bronze + 10 «Hanukka Lamp» вариантов 354/355/389/390/391/415/422/434/436/466 + KM#163a Nickel Plated Steel / 163b Nickel Bonded Steel / 432 + KM#315 биметалл) + KM#518/521 (биметалл, Biblical Art / Views of Israel).
- **8 circ-кандидатов** — все подлинные оборотные монеты (проверены raw): KM#157 5 AGOROT / KM#158 10 AGOROT (Aluminum-Bronze), KM#159 1/2 NEW SHEQEL (Aluminum-Bronze), KM#160a NEW SHEQEL (Nickel Plated Steel), KM#433 2 NEW SHEQALIM (Nickel Plated Steel, 2008+, Est. 26M), KM#207/217 5 NEW SHEQALIM (Copper-Nickel, 12-sided/plain), KM#270 10 NEW SHEQALIM (биметалл).

**`israel.json`** (212 записей: **8 оборотных + 204 памятных**):
- Оборотные (8): выше. Памятные (204): silver-чеканки NEW SHEQEL/SHEKEL/2 SHEQALIM/SHEKELS (Education in Israel, Music, Tower of Babel, Einstein's Relativity, FIFA World Cup, White City of Tel Aviv, Hanukka lamps и т.д.) + gold-чеканки (0.917/0.999/0.9999/0.9166 — 20 NEW SHEQALIM/SHEKELS, Biblical Art, Views of Israel, Daniel in the Lions' Den) + base-коммеморативы (Hanukka-серия). Темы (series): 204/204 заполнены. Годы 2001–2017 (+ years='' у KM#349). Номиналы: 5/10 AGOROT, 1/2, NEW SHEQEL/SHEKEL, 2/5/10/20 NEW SHEQALIM/SHEKELS. Металлы (ru): серебро / золото / алюминиевая бронза / никелированная сталь / медно-никелевый сплав (мельхиор) / биметалл (позолоченная бронза в центре, никелированная сталь в кольце; биметалл 0.917). Тиражи не хранятся (конвенция раундов) → notes='' у всех.

**Валидация (`_r35_build_israel.py` вывод + JSON-проверка):** circulating=8 / commemorative=204 (MATCH с прогнозом 185+19); skipped=0; ambiguous={}; bad-empty полей = 0; comm-no-series = 0; KM#518 «биметалл / 0.917 Bi-Metallic / 2013»; KM#270 биметалл-ру корректен; KM#157 «5 агор / 5 agorot»; KM#349 years='' + series; year-range 2001–2017; JSON re-parse OK. Cyrillic-литералы верифицированы по codepoints (`_r35_check_literals.py`).

**Покрытие:** 11076/11762 (94%, 61 стран) → **+212 записей = 11288/11974 (94%), 62 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=62 entries=11974 errors=0` (en-поля: nominal=11602, series=6342, metal=10748), exit=0. Дельты согласованы: +212 entries/nominal_en/metal_en, +204 series_en (= все памятные с темами). Новый файл скопирован в bin-копии справочников (по 62 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11288/11974 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 34)

### ✅ Round 34: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **11076/11762 (94%)**, 61 стран, integrity 0 — крупнейший раунд (152 записей)

**Выбор кандидата:** INDIA-REPUBLIC — крупнейшая из оставшихся быстрых секций (~149 чанков по section-map). Recon в 6 зондов (`_probe_r34_india*.py`): карта страниц p685–695, per-page census (12/18/20/15/23/23/11/12/9/6), denom-ценз, дампы соседей, raw-чанки всех suspect-рефов.

**Границы (`_probe_r34_india.py` + `india2.py`):**
- **p685**: Iceland-хвост (KM#29.1a/31/35 KRÓNUR) → India intro L29 «The Republic of India» + MINT MARKS L39–47 ((B)/(B)/(C)/(H)/M/(N)/(T)) → первый чанк KM#54 25 PAISE L49. Секция стартует MID-PAGE под stale-заголовком «684 ICELAND».
- **Структура секции**: организована **по номиналам** (25/50 PAISE → RUPEE → 2/5/10 RUPEES → серебряные 50/60/75/100/150/1000 RUPEES), **без STANDARD COINAGE heading** — circulating/commemorative перемешаны внутри номинальных групп → классификация только per-coin (металл + тема).
- **MINT SETS appendix** p694 L65 → p695: все рефы инертны («KM#347, 348, 349» без пробела после #; «MS#393» — иной префикс) — но appendix использован как источник тем для manual-валидации (см. ниже).
- **p695 L231**: «The Republic of Indonesia» intro → END truncation. RUPIAH×6 (Indonesia, KM#59/66/70/71/72/73...) отсеаны двойной truncation (start «The Republic of India» + end «The Republic of Indonesia»). Итог: **ровно 152 India-чанков**. Печатные страницы 684–694 (PDF − 1).

**Ключевые находки раунда (`_r34_build_india.py`):**
- **ND-толерантный + скобочный year-regex**: `^\s*(?:ND\s*[-(]?\s*|\(\s*)?((?:19|20)\d{2})(?![0-9])` — покрывает «ND-2003» (KM#A308/317.1/A324/324), «ND (2003)» (KM#317.2), «(2012) ...» (KM#429/430 — unusual parenthesized-year формат), plain «2003 ...». **Range-даты** «1907-2007» (KM#406, Note: «Dated 2007, but released in 2012») и «1857-2007» (KM#409/410, Note: «Issued in 2013») матчат только первый год → фильтр [2001,2018] отбрасывает → years='' консервативно (все три имеют Subject → записи валидны).
- **Stainless Steel** альтернатива в metal-regex до bare «Steel» → metal_en=«Stainless Steel», ru=«нержавеющая сталь» (Индия — страна stainless-чеканки; 20+ чанков).
- **Биметалл center/ring-парсер**: «Bi-Metallic Copper-Nickel center in Aluminum-Bronze ring» → «биметалл: медно-никелевый сплав (мельхиор) в центре, алюминиевая бронза в кольце» (16 чанков 10 RUPEES). Баг пойман при ручном review: «Aluminum-Bronze» маппился в «бронза» — добавлен маппинг 'aluminum-bronze' до bare 'bronze'/'aluminum'.
- **A-префикс рефы**: SCOWC печатает «KM# A308/A324/A330/A365/A391» (варианты, вероятно позднейшие добавления) — сохранены verbatim как catalog_numbers «KM# A...» (консервативно, faithfully).
- **Manual validation — 14 override'ов** (едиственный раунд с manual-классификацией; каждый опирается на каталожные внутренности: Rev-текст монеты и/или MINT SETS appendix):
  - **10 base-metal reclassify circ→comm** (чанки без Subject/Series, но с явными персонами): KM#316/332 «Veer Durgadas» (MS66-сет + Rev «military figure Veer Durgadass with spear»); KM#317.1 «Bharat Ratna Shri K. Kamaraj» (MS68-сет; spelling Kamraj→Kamaraj по Rev монеты «K. Kamaraj»); KM#317.2 «K. Kamaraj» (собственный Rev, не в MS-сете); KM#319 «Maharana Pratap» (MS64 + Rev «Bust of Maharana Pratap left»); KM#324/A324 «Mahatma Basaveshwara» (MS73 spelling «Basveshwar» + coin-Rev «Basaveshwara»); KM#329/329a «Lal Bahadur Shastri Birth Centenary» (собственная Rev. Legend на обеих монетах; MS71 короткая форма); KM#377 «C. Subramaniam» (Rev + MS92 «Subramanian» + серебряный sibling KM#418 с Subject того же лица).
  - **4 precious enrichment** (уже comm по precious-правилу, заполнен пустой series): KM#318 «Bharat Ratna Shri K. Kamaraj» (MS68 + Rev «K. Kamaraj above life dates»), KM#320 «Maharana Pratap» (MS64 + Rev), KM#333 «Veer Durgadas» (MS66 + Rev), KM#339 «Mahatma Basaveshwara» (MS73 + Rev «Bust of Mahatma Basaveshwara slightly left»).
- **Borderline, зафиксированы conservatively как circulating** (документировано): KM#54 25 PAISE (Rhinoceros-дизайн, без Subject/MS), KM#327 2 RUPEES (Hasta Mudra / Bharata Natyam-мотив; sibling KM#331 имеет Subject «Bharata Natyam Dance Expressions», но связь в каталоге не заявлена — SCOWC наделил Subject 331 и сознательно не дал 327), KM#360.1a/360.2 («Ghandi seated facing»; нет MS-упоминания, семейственная связь с 360.1 Khadi не эксплицитна).
- **Spelling-варианты источника сохранены per-chunk**: KM#324a Subject «Mahatma Basveshwara» (своё поле) vs override «Mahatma Basaveshwara» (324/A324/339 по Rev-написанию монеты); MS73 «Basveshwar». Каждая запись отражает собственное доказательство своего чанка.
- **ru-номиналы**: «рупия» склоняется (1 рупия / 2–4 рупии / 5+ рупий → «2 рупии», «5/10/50/60/75/100/150/1000 рупий»); «пайса» — фикс. форма («25 пайса», «50 пайса»). en: rupee/rupees/paise.

**`india.json`** (152 записи: **20 оборотных + 132 памятных**), секция SCOWC INDIA-REPUBLIC (стр. 684–694):
- Оборотные (20): KM#54 25 PAISE / KM#374/398 50 PAISE (Stainless Steel) / KM#92.2/322/394 RUPEE (Stainless Steel) / KM#326/327/395 2 RUPEES (Stainless Steel) / KM#154.1/154.2/154.4/360.1a 5 RUPEES (Cu-Ni) / KM#360.2/390 5 RUPEES (Stainless Steel) / KM#373/399.1/399.2/399.3 5 RUPEES (Nickel-Brass) / KM#400 10 RUPEES (Bi-Metallic Cu-Ni center in Aluminum-Bronze ring).
- Памятные (132): 41 precious (Silver/0.500/0.562/0.5626 — 50–1000 RUPEES) + 81 base-with-theme (Cu-Ni/Stainless Steel/Nickel-Brass/Bi-Metallic с Subject/Series: National Integration, Dandi March, Commonwealth Games, портреты деятелей и т.д.) + 10 override reclassify. Тем (series): 132/132 заполнены (включая 14 manual). Годы 2001–2016 (+ years='' у 3 range-чанков). Номиналы: 25/50 PAISE, RUPEE, 2/5/10/50/60/75/100/150/1000 RUPEES.
- Металлы (ru): нержавеющая сталь / медно-никелевый сплав (мельхиор) / никелевая латунь / серебро / биметалл (Cu-Ni в центре, алюминиевая бронза в кольце). Тиражи не хранятся (конвенция раундов) → notes='' у всех.

**Валидация (`_r34_build_india.py` вывод + JSON-проверка):** circulating=20 / commemorative=132 (MATCH с прогнозом 41+81+10); skipped=0; ambiguous={}; все 152 чанков сверены с compact-таблицей (ref/denom/years/metal/theme); bad-empty полей = 0; KM#400 биметалл-ру корректен («алюминиевая бронза в кольце»); KM#318 series='Bharat Ratna Shri K. Kamaraj' years=2003; KM#54 «25 пайса / 25 paise»; KM#429/430 years=2012; KM#406/409/410 years='' (range-даты); JSON re-parse OK.

**Покрытие:** 10924/11610 (94%, 60 стран) → **+152 записи = 11076/11762 (94%), 61 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=61 entries=11762 errors=0` (en-поля: nominal=11390, series=6138, metal=10536), exit=0. Дельты согласованы: +152 entries/nominal_en/metal_en, +132 series_en (= все памятные с темами). Новый файл скопирован в bin-копии справочников (по 61 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **11076/11762 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 33)

### ✅ Round 33: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10924/11610 (94%)**, 60 стран, integrity 0

**Выбор кандидата:** CHAD — соседний раунд после LIECHTENSTEIN. Recon (`_probe_r33_chad.py`, полный дамп p349–352): регион оказался **запутанным** — три соседа + денежный союз на одной странице:
- **p349**: хвост CAYMAN ISLANDS (KM#142/148 DOLLARS) → CENTRAL AFRICAN REPUBLIC (intro L15+ + FRANCS CFA Wildlife-чанки KM#14–21) → **CENTRAL AFRICAN STATES monetary union** (intro L82 «The Central African States, a monetary union comprised...», STANDARD COINAGE base-metal чанки).
- **p350 L3–80**: продолжение юнион-монет (KM#7–24, легенда «CAMEROUN.CENTRAFRIQUE.CONGO.GABON.GUINEE EQUTORIALE.TCHAD.» — общая валюта 6 стран).
- **p350 L81**: «The Republic of Chad» intro + NOTE («For earlier and related coinage see French Equatorial Africa... For later coinage see Central African States») + MINT MARKS ((a) Paris / (b) Brussels / NI Italiana / (s) Scottsdale) + REPUBLIC / DECIMAL COINAGE → секция Чад стартает MID-PAGE под stale-заголовком «CHAD 349».
- **p351**: серебряные коммеморативы продолжаются до L74 (KM#40 date line), затем «The Republic of Chile» L75 → CHILE. Печатные страницы 349–350 (PDF − 1).

**Ключевые находки раунда (`_probe_r33_chad.py`, `_r33_build_chad.py`):**
- **Юнион-монеты ИСКЛЮЧЕНЫ консервативно**: CENTRAL AFRICAN STATES — региональная валюта 6 стран (Cameroon/CAR/Congo/Gabon/Guinea/Eq. Guinea + Chad в легенде), ownership ambiguous → не присваиваются chad.json; документированы как union coinage. Оборотная база Чад в SCOWC выпускается именно через этот юнион → **circulating = []** (пустой сет, прецеденты Alderney r29 / Liechtenstein r32 — ReferenceCatalogService обрабатывает корректно).
- **Двойная truncation (start+end)**: START at «The Republic of Chad» (p350 L81), END at «The Republic of Chile» (p351 L75) → ровно 15 Chad-чанков. Denom-фильтр FRANCS — вторая страховка. Ambiguous refs = {}.
- **Классификация**: все 15 precious (Silver ×4 / 0.999 Silver ×7 / 0.985 Silver ×4) с темами → **comm=15, circ=0**. Base-metal+no-theme правило даёт circ=0.
- **Темы** (10 из Obv/Rev free-text, 5 из явных Subject:/Series:): Rhino (KM#30) / Ancient Arabic warship (KM#20) / Soccer player and stadium (KM#21) / Multicolor orang-outan (KM#29) / African Fauna—Balearica Pavonina (KM#35, Subject) / soccer+Arch of Triumph (KM#22) / soccer (KM#23) / DC-10 (KM#31) / Boeing 747 (KM#32) / DC-9 (KM#33) / Fokker F-7a (KM#34) / Animals in Peril—Leopard (KM#36, Subject) / Animals in Peril—Hippopotamus (KM#38, Subject) / Egyptian Relics—Horus (KM#39, Subject) / Egyptian Relics—King Tut (KM#40, Subject). Конвенция раундов: темы из free-text Obv/Rev не извлекаются → series='' у 10 записей, series=5 заполнены.
- **Годы**: regular CE, line-anchored regex — 2001×5 (KM#30/20/21/29/35), 2002×4 (KM#22/23/31/32), 2003×4 (KM#33/34/36/38), 2016×2 (KM#39/40). KM#39/40 «FRANCS CFA» с mint-mark «(s)» Scottsdale и Antique finish — внутри границ секции Чад → включены.
- **Mojibake источника** «Antique ¿ nish» (= «Antique finish») — только в описательном тексте чанков; metal-экстрация не затронута (regex останавливается на «Silver», oz-strip убирает «1.998/4.995 oz. ASW»).
- **KM#22 тираж 5,000** — по конвенции раундов mints=[] / notes='' (тиражи не хранятся).
- **ru-номиналы**: «франк» склоняется (500/1000/3000 франков); суффикс «CFA» сохраняется as-is в ru и en («1000 франков CFA» / «1000 francs CFA») — корректная аббревиатура денежно-финансовой зоны, без выдуманного перевода.

**`chad.json`** (15 записей: **0 оборотных + 15 памятных**), секция SCOWC CHAD (стр. 349–350):
- Памятные (15): KM#30 500 FRANCS (Silver, 2001) / KM#20/21/29/22/23 1000 FRANCS (0.999 Silver, 2001–2002) / KM#31/32/33/34 1000 FRANCS (0.985 Silver, 2002–2003) / KM#35 1000 FRANCS (Silver, African Fauna, 2001) / KM#36/38 1000 FRANCS (Silver, Animals in Peril, 2003) / KM#39 1000 FRANCS CFA (0.999 Silver, Egyptian Relics—Horus, 2016) / KM#40 3000 FRANCS CFA (0.999 Silver, Egyptian Relics—King Tut, 2016).
- Металл (ru): серебро ×15 (проба опускается, конвенция); metal_en: Silver ×4 / 0.999 Silver ×7 / 0.985 Silver ×4. Номиналы: 500 FRANCS ×1 / 1000 FRANCS ×12 / 1000 FRANCS CFA ×1 / 3000 FRANCS CFA ×1. Годы 2001–2016. Тем (series): 5. Тиражи «—» (кроме KM#22=5,000) → notes='' у всех.

**Валидация (`_r33_build_chad.py` вывод + сверка с дампом):** circulating=[] (MATCH); commemorative={KM#30/20/21/29/35/22/23/31/32/33/34/36/38/39/40} (15); все 15 сверены с полным дампом p350/p351 (denom/год/металл/тема — совпадают); юнион-чанки (KM#7–24 union) и Cayman/CAR исключены truncation'ом; years в [2001,2018]; nominal/nominal_en + metal/metal_en заполнены; JSON re-parse OK.

**Покрытие:** 10909/11595 (94%, 59 стран) → **+15 записей = 10924/11610 (94%), 60 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=60 entries=11610 errors=0` (en-поля: nominal=11238, series=6006, metal=10384), exit=0. Дельты согласованы: +15 entries/nominal_en/metal_en, +5 series_en (= 5 тематизированных). Новый файл скопирован в bin-копии справочников (по 60 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10924/11610 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 32)

### ✅ Round 32: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10909/11595 (94%)**, 59 стран, integrity 0

**Выбор кандидата:** LIECHTENSTEIN — соседний быстрый раунд после LIBYA (полностью разведан в r30_s1: p868 dump + Y# scan). Boundary-форенсика (`_probe_r30_s1.py`): LIBYA tail p868 L4–44 (KM# DIRHAM/DINAR — инертны для Y#-regex); stale-заголовок «LITHUANIA 867» L2; **LIECHTENSTEIN intro L45** («The Principality of Liechtenstein») + RULERS/MINT MARKS/PRINCIPALITY/REFORM COINAGE L51–56 + «100 Rappen = 1 Frank» L57 + Y#24 10 FRANKEN L59 + Y#25 50 FRANKEN L67; заканчивается L71 (Y#25 ND line), далее «The Republic of Lithuania» intro L72 → TRUNCATION. Печатная страница 867 (PDF − 1).

**Ключевые находки раунда (`_r32_build_liechtenstein.py`) — новая машинерия:**
- **Префикс «Y#!» вместо KM#**: header-regex `Y#\s+(\d+(?:\.\d+)?[a-z]?)\s+\S`; catalog_numbers = «Y# NN» (нумерация Yeoman, не Krause KM#). LIBYA KM#-чанки на той же p868 инертны для Y#-regex → чисто исключены.
- **ND (No Date) year-pattern**: дата «ND (2006)  B — PF63 45.00 PF65 55.00» — год в скобках после «ND». Regex `^\s*ND\s*\(?\s*((?:19|20)\d{2})`. Литовские plain-year строки («2003 ...») не начинаются с ND → утечки нет (и truncation их убирает).
- **Классификация**: обе монеты precious (0.900 Silver / 0.999 Gold) + Subject → commemorative; base-metal+no-theme правило даёт circ=0 (**пустой circulating-сет**, прецедент Alderney r29 — ReferenceCatalogService обрабатывает корректно, smoke errors=0).
- **ru-номиналы**: «франк» склоняется (1 франк / 2–4 франка / 5+ франков → «10 франков», «50 франков»). en: «10 francs / 50 francs». Металлы: серебро/золото (проба в ru опускается, конвенция).

**`liechtenstein.json`** (2 записи: **0 оборотных + 2 памятных**), секция SCOWC LIECHTENSTEIN (стр. 867):
- Памятные (2): Y#24 10 FRANKEN (0.900 Silver, «200 Years of Sovereignty», ND 2006, proof PF63/PF65) / Y#25 50 FRANKEN (0.999 Gold, «200th Anniversary of Sovereignty», ND 2006, proof PF63/PF65).
- Металлы (2 вида, empty=0): серебро ×1 / золото ×1. Номиналы: 10 FRANKEN ×1 / 50 FRANKEN ×1. Годы 2006. Темы (series=2): 200 Years of Sovereignty / 200th Anniversary of Sovereignty. Тиражи «—» → notes=''.

**Валидация (`_r32_build_liechtenstein.py` вывод):** circulating=[] (MATCH); commemorative={Y#24, Y#25}; ND-год извлечён (2006) у обеих; metal en/ru чистые (0.900 Silver→серебро, 0.999 Gold→золото); nominal/nominal_en + series/series_en спарены; JSON re-parse OK.

**Покрытие:** 10907/11593 (94%, 58 стран) → **+2 записи = 10909/11595 (94%), 59 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=59 entries=11595 errors=0` (en-поля: nominal=11223, series=6001, metal=10369), exit=0. Дельты согласованы: +2 entries/nominal_en/metal_en/series_en (= 2 тематизированные). Новый файл скопирован в bin-копии справочников (по 59 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10909/11595 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 31)

### ✅ Round 31: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10907/11593 (94%)**, 58 стран, integrity 0

**Выбор кандидата:** LIBYA — соседний быстрый раунд после GUERNSEY (полностью разведан в r30_s1: DIRHAM/DINAR token-scan + heading-scan). Boundary-форенсика (`_probe_r30_s1.py`, полные дампы строк p867/p868): LIBERIA → p866–867 (хвост KM#844–847 100 DOLLARS + KM#727 2500 DOLLARS на p867 L3–30, затем PATTERNS-appendix Pn58–60 L31–45 — «Pn»-префикс инертен); **LIBYA стартает MID-PAGE на p867** (stale-заголовок «866 LIBERIA» L2; Liberia-хвост + PATTERNS L3–45, Libya-intro L46–59 с TITLES + заголовком **STANDARD COINAGE** L58 + «1000 Dirhams = 1 Dinar» L59, затем KM#28 50 DIRHAMS с L61); продолжается p868 (stale-заголовок «LITHUANIA 867» L2) чанками KM#26/30/34 1/4 DINAR + KM#27/31/35 1/2 DINAR (L4–44); заканчивается p868 L44, далее **«The Principality of Liechtenstein» intro L45 → TRUNCATION** (LIECHTENSTEIN Y#24/Y#25 + LITHUANIA KM#106–108 CENTǏ-mojibake + straddle-хвост p869 исключены). Печатные страницы 866–867 (PDF − 1; indd-штампы «866»/«867»).

**Ключевые находки раунда (`_probe_r30_s1.py`, `_r31_build_libya.py`):**
- **Контаминация отсечена**: Liberia DOLLAR ×5 (p867 верх, KM#844–847/727) → denom-фильтр DIRHAMS/DINAR; Lithuania CENTǏ ×3 (p868 низ) → за точкой truncation. Kept = **10 DIRHAM/DINAR-чанков**. Ambiguous refs = {}.
- **KM#26 «MD1369» пропущен консервативно**: дата MD1369 не имеет CE-эквивалента в строке (+ «Note: Restruck in 2001-2002» — это заметка, не каталожная дата) → years=[] → skip. Итог **9 записей** (не 10).
- **MD/AH даты**: эры MD/AH с CE-эквивалентом на той же строке — «MD1377-2009», «AH1435-2014», «MD1372 (2004)». Строка НЕ начинается с CE-года → стандартный line-anchored regex не матчит → нужен MD/AH-толерантный: `^\s*(?:(?:MD|AH)\d{3,4}\s*\(?\s*-?\s*)?((?:19|20)\d{2})(?![0-9])`. Проверено на всех формах (дефис «-2009», скобки «(2004)»); «MD1369» не матчится → skip. Годы: 2009/2014/2004.
- **Классификация — region-правило по «STANDARD COINAGE»** (Liberia r28 / Alderney r29 прецедент): заголовок есть (p867 L58), все 9 kept-чанков base-metal (Copper-Nickel ×4 / Nickel-Brass ×3 / Bi-Metallic Aluminum-Bronze ×3) без Subject/Series → region не закрывается → **circ=9, comm=0** (стандартная чеканка, не коммеморативы).
- **Typo-фикс источника**: «Aluminumn bronze» → «Aluminum-Bronze» (KM#27 1/2 DINAR; siblings KM#31/35 уже используют «Aluminum-Bronze» — достоверный фикс). Биметалл-парсер даёт «биметалл: алюминиевая бронза в центре, медно-никелевый сплав в кольце» для всех трёх.
- **ru-номиналы**: «дирхам» склоняется (1 дирхам / 2–4 дирхама / 5+ дирхамов → «50 дирхамов», «100 дирхамов»); дробный динар — генитив ед.ч. («1/4 динара», «1/2 динара»). en: «50 dirhams / 100 dirhams / 1/4 dinar / 1/2 dinar».

**`libya.json`** (9 записей: **9 оборотных + 0 памятных**), секция SCOWC LIBYA (стр. 866–867):
- Оборотные (9): KM#28/32 50 DIRHAMS (Cu-Ni, 2009/2014) / KM#29/33 100 DIRHAMS (Cu-Ni, 2009/2014) / KM#30/34 1/4 DINAR (Ni-Brass, 2009/2014) / KM#27/31/35 1/2 DINAR (Bi-Metallic Aluminum-Bronze center in Cu-Ni ring, 2004/2009/2014).
- Металлы (3 вида, empty=0): Copper-Nickel ×4 → «медно-никелевый сплав (мельхиор)» / Nickel-Brass ×3 → «никелевая латунь» / Bi-Metallic Aluminum-Bronze center in Copper-Nickel ring ×3 → «биметалл: алюминиевая бронза в центре, медно-никелевый сплав в кольце».
- Номиналы: 1/4 DINAR ×3 / 1/2 DINAR ×3 / 50 DIRHAMS ×2 / 100 DIRHAMS ×2. Годы 2004–2014. Тем нет (comm=0, series=0). Тиражи в источнике «—» → notes='' у всех.

**Валидация (`_r31_build_libya.py` вывод + grep):** circulating set = {KM#28/32/29/33/30/34/27/31/35} (9); KM#26 skipped (years=[]); commemorative=[]; FOREIGN-denom контаминация (DOLLAR/CENT/LITAS/LITAI/QUETZAL/FRANC) = 0; все годы в [2001,2018]; nominal/nominal_en + metal/metal_en заполнены; typo-фикс «Aluminum-Bronze» применён ко всем 3 биметалл-чанкам; JSON re-parse OK.

**Покрытие:** 10898/11584 (94%, 57 стран) → **+9 записей = 10907/11593 (94%), 58 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д.). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=58 entries=11593 errors=0` (en-поля: nominal=11221, series=5999, metal=10367), exit=0. Дельты согласованы: +9 entries/nominal_en/metal_en, +0 series_en (Ливия без тематических записей). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored; по 58 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10907/11593 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 30)

### ✅ Round 30: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10898/11584 (94%)**, 57 стран, integrity 0

**Выбор кандидата:** GUERNSEY — крупнейший управляемый кандидат Crown-dependency семьи с реальной оборотной чеканкой (r27_s2-census: 264 чанков). Boundary-форенсика (`_probe_r30_g1/g2/g3/g4.py`, полные дампы строк): GUATEMALA → p662–663 (хвост CENTAVO/QUETZAL на p663 L7–107); **GUERNSEY стартает MID-PAGE на p663** (stale-заголовок «662 GUATEMALA» L2, Guatemala-хвост L7–107, Guernsey-intro L108–118 с MONETARY SYSTEM «100 Pence = 1 Pound» L121–122 + заголовками «BRITISH DEPENDENCY»/«DECIMAL COINAGE» L123–124, затем KM#89 PENNY с L126); заканчивается p671 KM#279 50 POUNDS (L57–62), далее PIEDFORT-appendix (L63–67, «P3»-префикс инертен) + MINT SETS-appendix (L68–80, «MS10/MS11 ... KM#83, 89-90» без пробела после KM# — инертен); затем GUINEA-intro L81–101 + MONETARY SYSTEM «100 Centimes = 1 Franc» L102–103 + KM#65 2000 FRANCS (L106) + GUYANA-intro L111+ + DOLLAR-чанки (KM#50–61). HONG KONG → p672+ (stale-заголовок, Guyana 5000 DOLLARS-хвост на p672). Печатные страницы 662–670 (PDF − 1). **Важно:** r27-census дал диапазон p664–671, но фактический старт mid-p663 → KM#89 PENNY (оборотный) почти не попал в выборку; DENOM_KEEP_RE включает PENNY.

**Ключевые находки раунда (`_probe_r30_g2/g3/g4.py`, `_r30_build_guernsey.py`):**
- **Контаминация отсечена denom-фильтром**: Guatemala CENTAVO/QUETZAL ×13 (p663 верх) + Guinea FRANC ×1 + Guyana DOLLAR ×10 (p671 низ) → kept только POUND/POUNDS/PENCE/PENNY = **255 чанков** (dropped 24). Ambiguous refs = {} после фильтра. Последний kept-чанк KM#279 поглощает PIEDFORT+MINT SETS+Guinea-intro, но line-anchored извлечение годов («год только в начале строки») предотвращает утечки: «P3 2002»/«MS10 2003» начинаются с букв, прозаические строки — с слов → KM#279 years=[2013].
- **Оборотные монеты ЕСТЬ (10)** — в отличие от Alderney r29. Заголовка «STANDARD COINAGE» в секции НЕТ → denom-правило (не region-правило): base/bi-metallic + без Subject/Series + denom ∈ пеньевый набор → circulating (KM#89 PENNY / KM#96 2P / KM#97 5P / KM#97a 5P Ni-plated / KM#149 10P / KM#149a 10P Ni-plated / KM#90 20P / KM#156 50P); POUND/2 POUNDS + years>=2 → circulating (KM#83 2 POUNDS биметалл 2003–2006).
- **KM#110 POUND Ni-Brass «Subject: Circulation Type»** — источник буквально маркирует его как оборотный £1 (тиражи 175 000 / 46 600 / 11 000, годы 2001/2003/2006/2012) → special-case `circ_type`, тема снята → circulating.
- **KM#145–148 50 PENCE Cu-Ni имеют Subject «Coronation Jubilee» → памятные** (не оборотные!). Ручное ревью поймало баг билдера: первое пеньевое правило не проверяло тему → KM#145–148 ошибочно попали в circulating (circ=14). Фикс: пеньевое правило требует отсутствия Subject/Series. Серебряные варианты KM#145a–148a (0.925 Silver) — тоже Coronation Jubilee → памятные. Итог circ=10.
- **Single-year Cu-Ni 5 POUNDS без темы** (KM#143 «Prince William wearing sweater» / KM#191 «Horatio Nelson» / KM#192 «Brunel») → памятные (denom 5 POUNDS вне circ-сета; тематические по Rev-описанию; Alderney r29 прецедент).
- **Metal-фиксы**: oz-weight-strip «0.925 Copper-Nickel 0.841 oz.» (KM#210/223 source-quirk — жадный захват веса без запятой; сохранено как написано минус oz-артефакт, parallels Alderney KM#175a silver); структурный фикс KM#119a «Base Metal Gilt Gold plated copper-nickel» (bare-Gold misparse → «Copper-Nickel gold plated» → «...позолоченный»); purity-prefix strip в ru_metal (ru опускает пробу); METAL_RU += plated-steel записи (NZ r27 прецедент): «copper plated steel»→«сталь, покрытая медью», «nickel plated steel»→«никелированная сталь».
- **Typo-фикс источника**: «Decimialization» → «Decimalization» (KM#225 Subject «Decimalization, 40th Anniversary»; Anniversay r29 прецедент).
- **ru-номиналы**: «фунт» склоняется (1 фунт / 2 фунта / 5–50 фунтов); **«пенни» по нумизматической конвенции ru-wiki** (Зварич + Грамота.ру): 1 пенни / 2–4 пенса / 5+ пенсов → «50 пенсов». en: «1 pound / 2 pounds / 50 pence / 1 penny».

**`guernsey.json`** (255 записей: **10 оборотных + 245 памятных**), секция SCOWC GUERNSEY (стр. 662–670):
- Оборотные (10): KM#89 PENNY / KM#96 2P / KM#97 5P / KM#97a 5P / KM#149 10P / KM#149a 10P / KM#90 20P / KM#156 50P (пеньевая decimal-чеканка) + KM#110 POUND Ni-Brass («Circulation Type») + KM#83 2 POUNDS биметалл.
- Металлы (17 видов, empty=0): 0.925 Silver ×113 / Copper-Nickel ×71 / золото ×53 (0.917 ×34, 0.9166 ×13, 0.9167 ×6) / 0.999 Silver ×3 / Copper Plated Steel ×2 / Nickel Plated Steel ×2 / Nickel-Brass ×2 / 0.925 Copper-Nickel ×2 / Bi-Metallic ×1 / Copper-Nickel gold plated ×1 / bare Silver ×1 / Brass gilt ×1 / 0.9995 Platinum ×1 / 0.916 Silver ×1 / 0.916 Gold ×1. Проба в ru опускается (конвенция всех файлов).
- Номиналы: 5 POUNDS ×196 / 25 POUNDS ×18 / 10 POUNDS ×17 / 50 PENCE ×9 / 50 POUNDS ×4 / POUND ×3 / 5 PENCE ×2 / 10 PENCE ×2 / PENNY ×1 / 2 PENCE ×1 / 20 PENCE ×1 / 2 POUNDS ×1. Годы 2001–2013.
- Темы (series=227): Coronation Jubilee (KM#145–148a), Queen Victoria Centennial, Golden Jubilee, Elizabeth II 75th Birthday / 60th Wedding, Royal Wedding, Decimalization 40th Anniversary, Trafalgar/Nelson/Brunel и др. Оборотные записи без темы (circ_with_series=0).
- Тиражи: 88 записей с «Тираж N шт.» (single-year чанки; напр. KM#119a «Тираж 50 000 шт.»).

**Валидация (`_probe_r30_g_val.py`):** **ALL GREEN — 0 проблем**: circulating set = {89,96,97,97a,149,149a,90,156,110,83} (MATCH=True); KM#145–148 в commemorative с series «Coronation Jubilee»; FOREIGN-denom контаминация (CENTAVO/QUETZAL/FRANC/DOLLAR/CENTE...) = 0; 0 дублей catalog_numbers; 0 пустых catalog_numbers/metal; 0 годов вне [2001,2018]; nominal/nominal_en заполнены у всех; series/series_en спарены; metal spot-checks (Copper Plated Steel→«сталь, покрытая медью», Nickel Plated Steel→«никелированная сталь», Nickel-Brass→«никелевая латунь», Bi-Metallic→«биметалл: ...в центре, ...в кольце», gold plated→«позолоченный», Brass gilt→«латунь, позолоченная») верны.

**Покрытие:** 10643/11329 (93%, 56 стран) → **+255 записей = 10898/11584 (94%), 57 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=57 entries=11584 errors=0` (en-поля: nominal=11212, series=5999, metal=10358), exit=0. Дельты согласованы: +255 entries/nominal_en/metal_en, +227 series_en (= 227 тематизированных). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored; по 57 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10898/11584 = 94%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 29)

### ✅ Round 29: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10643/11329 (93%)**, 56 стран, integrity 0

**Выбор кандидата:** ALDERNEY — крупнейший управляемый кандидат из r27_s2-census (279 чанков, p18–26, единственный bleed — LEKE ×3). Boundary-форенсика (`_probe_r29_s1/s2/s3.py`, полные дампы строк): ALBANIA → p14–18 (хвост KM#85/98/99 200 LEKE серебро/золото на p16 L87 – p18 L22 + Albania MINT SETS appendix p18 L23–29 «MS3 2002-03 (4) — KM86, 89...» инертен); **ALDERNEY стартает MID-PAGE на p18** (stale-заголовок «ALDERNEY 17» L2 — **двухзначные номера страниц**, HDR_RE `\d{3,4}` не матчил → фикс `\d{2,4}`; Albania-хвост + MINT SETS L3–29, Alderney-intro L30–48 с MONETARY SYSTEM «100 Pence = 1 Pound Sterling» + заголовком «STANDARD COINAGE» L49, затем KM#75 50 PENCE с L50); заканчивается p26 собственным MINT SETS-appendix (L105+, «MS1 2004 (1) — Alderney KM#43, Guernsey KM#155...» — инертен, строки не начинаются с года → утечки нет). ALGERIA → p27 чисто (intro L3+). Печатные страницы 17–25 (PDF − 1).

**Ключевые находки раунда (`_probe_r29_s1–s3.py`, `_r29_build_alderney.py`):**
- **«5 POUNDS» ×203 разгаданы**: это серебряные/золотые памятные Crown-dependency семьи (Ruler: Elizabeth II, темы: Queen's 75th Birthday, Coronation, Trafalgar, D-Day...). Крупнейшие: KM#40 50 POUNDS = 1000 г 0.925 Silver «D-Day» (Тираж 600), KM#37 1000 POUNDS 0.9166 Gold «Last Flight of the Concorde» (Тираж 34).
- **Ambiguous refs {85, 98, 99}** — Albania LEKE-чанки численно коллидируют с Alderney-фунтами (KM#85/98/99 существуют в обеих странах!). Разрешение: denom-фильтр POUND/POUNDS/PENCE применяется ДО подсчёта ambiguous → среди kept чанков ambiguous={} (`_probe_r29_s3.py`). Билдер фильтрует внутри parse_section (как NZ/Liberia) — проблема отсутствует.
- **Классификация: circulating=[]** — region-правило по заголовку источника «STANDARD COINAGE» (Liberia r28 прецедент): первый чанк после заголовка (KM#75 50 PENCE) уже серебро+Subject → region закрывается мгновенно. Все 19 base-metal Cu-Ni 5 POUNDS-кандидатов подтверждены тематическими в raw (`_probe_r29_s3.py`: HMS Mary Rose / Alfred the Great on ship / HMS Belfast «Note: D-Day» / Elizabeth I / Concorde / HMS Revenge at Azores) — **Alderney не выпускала оборотных монет в 2001–2018** (Crown-dependency паттерн: только коммеморативы; ru-wiki аттестует: «выпускает свои марки и памятные монеты номиналами в 2 и 5 фунтов стерлингов»). Первая страна со пустым circulating-сетом — ReferenceCatalogService обрабатывает корректно (smoke errors=0).
- **ru-номиналы**: «фунт» склоняется (1 фунт / 5 фунтов / 25–1000 фунтов); **«пенни» по нумизматической конвенции ru-wiki** (Зварич + Грамота.ру): 1 пенни / 2–4 пенса / 5+ пенсов → «50 пенсов» (ru_plural пенни/пенса/пенсов). en: «1 pound / 5 pounds / 50 pence».
- **Typo-фикс источника**: «Anniversay» → «Anniversary» (KM#77 Subject, достоверный фикс; прецедент Manchia→Mancha r26).
- **«Est. NNNN» тиражи пропущены** консервативно (прецедента Est.-capture нет): KM#96/97/98 (многолетние, оба года Est.) → notes=''; реальные тиражи захвачены (KM#124 «20 000», KM#156 «20 000», KM#40 «600», KM#37 «34»).
- **Multi-year чанки ×3**: KM#96/97/98 5 POUNDS 0.925 Silver «Locomotives, 200th Anniversary» 2005–2006 → «2005—2006» (реальный двухлетний выпуск подтверждён raw: «2005 Est. 10000» / «2006 Est. 25000»).
- **Биметалл ×1**: KM#92 50 POUNDS «Bi-Metallic .925 Silver center in .917 Gold ring» → «биметалл: серебро в центре, золото в кольце» (bi-parser Mexico r26).

**`alderney.json`** (276 записей: **0 оборотных + 276 памятных**), секция SCOWC ALDERNEY (стр. 17–25):
- Металлы (9 видов, empty=0): 0.925 Silver ×149 / Copper-Nickel ×51 / золото ×73 (0.9167 ×27, 0.916 ×20, 0.999 ×15, 0.9166 ×10) / 0.916 Silver ×2 / bare Silver ×1 / Bi-Metallic ×1. Проба в ru опускается (конвенция всех файлов).
- Номиналы: 5 POUNDS ×203 / 25 POUNDS ×20 / POUND ×18 / 50 POUNDS ×11 / 10 POUNDS ×9 / 1000 POUNDS ×9 / 50 PENCE ×4 / 100 POUNDS ×2. Годы 2001–2015.
- Темы (series=171): Queen's 75th Birthday, 50th Anniversary of Coronation, Trafalgar (Horatio Nelson / «England expects that every man will do his duty»), Locomotives 200th Anniversary, D-Day, Concorde, Princess Diana 10th Anniversary, Shakespeare/Dickens/Newton/Churchill/Elgar/Drake/Constable/Captain Cook.
- Тиражи: 62 записей с «Тираж N шт.» (single-year чанки).

**Валидация (`_probe_r29_val.py`):** **ALL GREEN — 0 проблем**: 0 структурных / 0 nominal ASCII-leak / 0 metal-ru ASCII-leak (все 9 пар en/ru чистые) / 0 field-label bleed / 0 пустых годов / 0 mojibake / 0 KM# не найдены в секции / 0 дублей; circulating set = {} (MATCH=True); foreign-denom leak (LEKE/QINDAR/cent/franc/dinar...) = 0 + проверка формы номиналов (RU_DENOM_RE/EN_DENOM_RE — все 276 матчат); spot-checks vs raw совпадают (KM#73 «1 фунт» 2001, KM#75 «50 пенсов», KM#77 typo-фикс, KM#96/97/98 «2005—2006», KM#44 Cu-Ni памятная, KM#124 Тираж 20 000, KM#119 Est.-skip notes='', KM#92 биметалл, KM#40/KM#37 raw-дампы); series=171 empty=0, notes=62 malformed=0, mints=[] все.

**Покрытие:** 10367/11053 (93%, 55 стран) → **+276 записей = 10643/11329 (93%), 56 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=56 entries=11329 errors=0` (en-поля: nominal=10957, series=5772, metal=10103), exit=0. Дельты согласованы: +276 entries/nominal_en/metal_en, +171 series_en (= 171 тематизированных). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored; по 56 файлов); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10643/11329 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 28)

### ✅ Round 28: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10367/11053 (93%)**, 55 стран, integrity 0

**Выбор кандидата:** LIBERIA — крупнейшая чистая секция после NZ (decimal DOLLAR/CENTS; s2-census r27 показал только 4 DIRHAM-bleed). Boundary-форенсика (`_probe_r28_s1/s2.py`, полные дампы строк): LESOTHO → p854–855 (хвост KM#63/66/59/73 LICENTE/LOTI/MALOTI на p855 L4–25); **LIBERIA стартает MID-PAGE на p855** (stale-заголовок «854 LESOTHO» L2, Liberia-intro L26–38 с «100 Cents = 1 Dollar» + заголовком «STANDARD COINAGE» L37, затем KM#618 5 CENTS с L40); заканчивается p867 KM#727 2500 DOLLARS (L26–30), далее PATTERNS-appendix Pn58–60 (L31–45) и **LIBYA-intro с L46** («1000 Dirhams = 1 Dinar» + DIRHAM/DINAR-чанки). Печатные страницы 854–866 (PDF − 1).

**Ключевые находки раунда (`_probe_r28_s3/s4/s5.py`, `_r28_build_liberia.py`):**
- **PATTERNS-appendix утечка года**: чанк KM#727 поглощал appendix + Libya-intro → ложный год 2001 из «Pn58 2001». Фикс — обрезка конкатенации на строке «PATTERNS» (p867 L31): KM#727 years=[2007] ✓, Тираж 48 ✓; заодно Libya DIRHAM-чанки ×4 полностью исключены (denom-фильтр остаётся safety-net для Lesotho LICENTE/LOTI/MALOTI ×4).
- **«2001S» нотация** (KM#643, silver-proof): year-regex `\b((?:19|20)\d{2})\b` не матчит «2001S» (нет word-boundary перед S) → пустые годы. Фикс: lookahead `(?![0-9])` → KM#643 years=[2001] ✓.
- **Niobium** — новый металл для справочника: KM#831–835 (0.999 Niobium, Series «From ancient to Modern Sports», тиражи ~2 000) + KM#865–869 (Niobium partially gilt, Subject «10th Anniversary of the Euro - San Marino»). Добавлен в metal-alternatives + METAL_RU («ниобий») + BASE_METALS; bare-Niobium без хвостового wildcard (иначе «0.4994 oz.» текло бы в metal_en).
- **Классификация — region-правило по заголовку источника**: Liberia не выпускала многолетних оборотных типов в 2001–2018 (все 228 чанков single-year; Australia r17 правило years>=2 → пустой circulating). Источник сам маркирует KM#618 5 CENTS заголовком «STANDARD COINAGE» (p855 L37) → **region-правило**: чанки после заголовка до первого precious/Subject/Series-чанка; требуют denom ∈ CIRC_DENOMS + base metal. Результат: circulating=[KM#618] (Cu-Ni, 2003, «Chimpanzee family»), region закрывается на KM#1033 (Silver + Subject «Euro Currency») ✓. Консервативно: KM#1036 DOLLAR Cu-Ni (religious theme, collector-only pricing) → памятная.
- **ru_metal фиксы**: «Copper-Nickel Silvered and Gilt» (KM#733) — core-strip не содержал «silvered» → ложное «серебро»; добавлено «silvered and gilt|silvered» в alternation → «медно-никелевый сплав (мельхиор), позолоченный» ✓. «Copper-Nickel Silver plated» ×43 (KM#951–993, 2009) → «...покрытый серебром» ✓. Биметалл KM#664 «Brass center in Copper-Nickel ring» → «биметалл: латунь в центре, медно-никелевый сплав в кольце» ✓ (Mexico r26 bi-parser).
- **Открыты новые несобранные секции без running-headers** (расширение карты r27_s1): **LIBYA** (p867 L46 – p868 L44: KM#28/32 50 DIRHAMS, KM#29/33 100 DIRHAMS, KM#26/30/34 1/4 DINAR, KM#27/31/35 1/2 DINAR биметалл; даты MD/AH с CE-эквивалентами) и **LIECHTENSTEIN** (p868 L45–71: intro + **префикс «Y#» вместо KM#** — Y#24 10 FRANKEN / Y#25 50 FRANKEN, инертны для strict-regex; будущий билдер потребует Y#-толерантный regex). LITHUANIA стартает p868 L72 (intro + KM#106–108 «CENTǏ» = mojibake «CENTŲ» + straddle-хвост Date-Mintage на p869 L3–8) — кандидат следующего раунда.

**`liberia.json`** (228 записей: **1 оборотный + 227 памятных**), секция SCOWC LIBERIA (стр. 854–866):
- Оборотный (1): KM#618 (5 центов, Cu-Ni, 2003) — единственный standard-issue периода по заголовку источника.
- Памятные (227): 0.999 Silver ×86 / Copper-Nickel ×39 / 0.925 Silver ×16 / Gold ×15 (вкл. KM#727 2500 DOLLARS 155.52 г leopard + KM#844–847 100 DOLLARS 1 кг silver Tanks of WWII/St. Paul) / Niobium ×10; темы — Pope John-Paul II (KM#739.1/.2), Battle of Gettysburg, Euro-юбилеи, «From ancient to Modern Sports», Black Madonna of Czestochowa, Wreck of the Princess Louisa (770 г медь). Номиналы до 2500 долларов.
- Переводы: «доллар» склоняется (1 доллар / 2 доллара / 5–2500 долларов), «цент» → «5 центов»; en инвариант. Проба в ru опускается (конвенция всех файлов). Темы (series=131) — на английском по источнику, ru=en. mints=[] — конвенция SCOWC-раундов.

**Валидация (`_probe_r28_val.py`):** **ALL GREEN — 0 проблем**: 0 структурных / 0 nominal ASCII-leak / 0 metal-ru ASCII-leak (все 15 пар en/ru чистые) / 0 field-label bleed / 0 пустых годов / 0 mojibake / 0 KM# не найдены в секции / 0 дублей; circulating set = {618} (MATCH=True); foreign-denom leak check (LICENTE/LOTI/MALOTI/DIRHAM/DINAR) = 0; spot-checks vs raw совпадают (KM#618 standard, KM#643 2001S→2001, KM#727 truncation+Тираж 48, ниобий ×2, биметалл KM#664, silver-plated KM#951, silvered-and-gilt KM#733, KM#1029 «12 долларов», KM#739.1/.2 decimal refs, KM#493 медь 770 г, KM#510 «медь, позолоченная»); series=131 empty=0, notes=84 malformed=0, mints=[] все.

**Покрытие:** 10139/10825 (93%, 54 стран) → **+228 записи = 10367/11053 (93%), 55 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д.). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=55 entries=11053 errors=0` (en-поля: nominal=10681, series=5601, metal=9827), exit=0. Дельты согласованы: +228 entries/nominal_en/metal_en, +131 series_en (= 131 тематизированных). Новый файл скопирован в bin-копии справочников (win-x64 + xaml-smoke, gitignored); при реальной сборке копируется автоматически.

### App-валидация / Crawler
- `_coverage.py`: **10367/11053 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 27)

### ✅ Round 27: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **10139/10825 (93%)**, 54 стран, integrity 0

**Инвентаризация каталога (ключевое достижение раунда, `_probe_r27_s1.py`):** полный скан running-headers по всему файлу → **172 секций** с page-диапазонами и chunk-счётчиками. Выявлено ~100 несобранных секций SCOWC (cross-ref с 53 существующими JSON). Это базовая карта для директивы «разбери каждую страницу каждого каталога». Reconnoiter чистоты кандидатов (`_probe_r27_s2.py`, denom-census + foreign-token детекция по 10 крупным секциям): **NEW ZEALAND — единственная абсолютно чистая** (только DOLLAR/CENT, ноль foreign-токенов); CHAD (1 PESO bleed), LIBERIA (4 DIRHAM), INDIA-REPUBLIC (RUPIAH ×4), GUERNSEY (DOLLAR+FRANC bleed), ALDERNEY (LEKE ×3), ISRAEL (SHEQEL/SHEKEL варианты + AGOROT), SIERRA LEONE (запутанная DOLLAR/LEONE смесь), ISLE OF MAN/GIBRALTAR (CROWN-доминанта + AGOROT/NOBLE/CEDI/PESEWA — сложные). Выбрана NZ как cleanest + устоявшийся Commonwealth-dollar builder-паттерн (australia/fiji/palau/bvi/cookislands/niue уже собраны).

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **NEW ZEALAND** — decimal DOLLAR/CENTS (Commonwealth). Границы проверены header-зондами (`_probe_r27_s3/s4.py`): NEW CALEDONIA → p966–967 (CFPS franc), **NEW ZEALAND стартает MID-PAGE на p967** (строка 1 — stale running header «966 NEW CALEDONIA», строки 2–114 — хвост New Caledonia FRANCS KM#16/11/12/13/15/11a–15a, затем NZ intro-параграф + «DECIMAL COINAGE 100 Cents = 1 Dollar» строки 115–132, затем **KM#116 5 CENTS со строки 134**), заканчивается Hobbit-хвостом на p978 (KM#369/370/371/374 10 DOLLARS gold под stale-заголовком «NICARAGUA 977», строки 3–25; затем NZ MINT/PROOF SETS appendix строки 26–161 + NICARAGUA intro/CORDOBA от строки 162). NICARAGUA → p978+ (CORDOBA/CENTAVOS). Печатные страницы 966–977 (PDF − 1).

**Контаминация/фильтры:** New Caledonia FRANCS ×9 (p967 верх) + NICARAGUA CENTAVOS/CORDOBA ×6 (p978 низ) → исключены denom-фильтром «только DOLLAR/CENTS» (`_probe_r27_s5.py`: 219 strict headers → **204 kept**, dropped 15 foreign). Denom-regex безопасен: `CENTS?\b` не матчит «CENTAVOS» (нет word-boundary), FRANCS/CORDOBA исключены. Ambiguous refs = 0. Соседи NZ (NEW CALEDONIA=franc, NICARAGUA=cordoba) не дают dollar-bleed — подтверждено census.

**Ключевые находки раунда (`_probe_r27_s3–s6.py`, `_r27_build_newzealand.py`):**
- **MID-PAGE start + Hobbit-хвост**: страницы конкатенируются со strip шумовых строк (running headers «NEW ZEALAND 967» + InDesign-footer «*.indd», 20 строк). KM#117 orphan-хвост (второй Date-Mintage блок на p968: «Note: All but 28,000 melted» + 2005 set/proof) восстановлен в один чанк без годовой утечки (только 2005).
- **Mint-марки в СКОБКАХ** («2001 (l) 20,000,000», «(c)/(o)/(u)/(w)/(m)») — mintage-regex Мексики не толерантен к ним → фикс `(?:\([a-z]\)\s+|[A-Z]{1,3}\s+)?`. Строки «(c) Sets only» естественно пропускаются (после марки нет цифр).
- **Дискриминатор circulating (Australia r17 same-family прецедент)**: denom ∈ NZ_CIRC_DENOMS + base metal + нет Subject/Series + **len(years)>=2** (оборотные типы span many years; коллекционные single-year). Подтверждено `_probe_r27_s6.py`: многолетние оборотные (KM#116–121 cents/$1/$2, years 3–10) vs одногодные коллекционные (KM#152/234/321/322/343, years==1, марки «(c)/(w)/(m)», коллекционные цены 20–50) — правило идеально разделяет. Тематические base-metal (LOTR KM#135–140/235–239 50 центов с Series) исключены через `not series`.
- **BASE_METALS += 'copper'**: KM#117b (10 центов, чистая медь, 2010–2012) не попадал в кандидаты без bare-'copper' → добавлен, корректно оборотная («медь»).
- **ru_metal фикс**: «Nickel-Brass gold plated» (×1) → core-strip не убирал «gold plated» → ASCII-leak + ошибка рода. Фикс: «gold plated» в core-strip alternation + rod через substring (`any(x in base_ru for x in ('медь','сталь','бронза','латунь'))`) → «никелевая латунь, позолоченная» (ж.р.).
- **Конвенция пробы**: ru опускает пробу («0.999 Silver» → «серебро») — grep «проба» по всем справочникам = **0 совпадений** (Moldova/Bulgaria/Mexico плоская форма; ветка «(проба)» в билдере Австралии — мёртвый код, никогда не триггерилась). Консистентно со всеми странами.
- **Годовой пропуск KM#121** (2010 отсутствует — выпущен как др. ref) — реальный в источнике → запятый список, не диапазон.

**`newzealand.json`** (204 записи: **14 оборотных + 190 памятных**), секция SCOWC NEW ZEALAND (стр. 966–977):
- Оборотные (14): KM#116 (5 центов, Cu-Ni, 2001–2006), KM#117/117a/117b (10 центов, Cu-Ni/Copper Plated Steel/Copper), KM#118/118a/118b (20 центов), KM#119/119a/119b (50 центов), KM#120/120a (1 доллар, Al-Bronze/Brass), KM#121/121a (2 доллара, Al-Bronze/Brass).
- Памятные (190): 0.999 Silver ×69 / 0.999 Gold ×21 / 0.925 Silver ×31 / 0.917 Gold; темы — **Lord of the Rings** (KM#135–140/235–239 50 центов Cu-Ni 2003), **Hobbit gold** (KM#369–374 10 DOLLARS 0.999 Gold: Gandalf/Thorin Oakenshield/Bilbo Baggins/Maroi art «TEKAU TARA»), Native Fauna (tuatara/koruru/Hector's dolphin/Kakapo), silver/gold dollar-коммеморативы; номиналы до 10 долларов.
- Переводы: **ру «цент» склоняется** (1 цент / 2 цента / 5 центов), **«доллар» склоняется** (1 доллар / 2 доллара / 5 долларов) — Australia r17 конвенция; en инвариант («5 cents», «2 dollars», «10 dollars»). Проба в ru опускается. Темы (series) — на английском по источнику, ru=en (конвенция r24/r25/r26). mints=[] — конвенция SCOWC-раундов.

**Валидация (`_probe_r27_val.py`):** **ALL GREEN — 0 проблем**: 0 структурных / 0 nominal ASCII-leak / 0 metal-ru ASCII-leak (все 13 пар en/ru чистые) / 0 field-label bleed / 0 пустых годов / 0 mojibake / 0 KM# не найдены в секции / 0 дублей catalog_numbers; circulating set = ожидаемые 14 refs (MATCH=True); typo residuals все 0; spot-checks vs raw совпадают (KM#116 2001—2006, KM#117b «медь»/Copper circulating, KM#120a safety-net «Brass», KM#121 gap 2010, KM#369 Hobbit «Gandalf»+Тираж 250, KM#135 LOTR+Тираж 41 221, KM#152 одногодная коллекционная Тираж 2 500); series=123, notes=157 malformed=0, mints=[] все.

**Покрытие:** 9935/10621 (93%, 53 стран) → **+204 записи = 10139/10825 (93%), 54 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=54 entries=10825 errors=0` (en-поля: nominal=10453, series=5470, metal=9599), exit=0. Дельты согласованы: +204 entries/nominal_en/metal_en, +123 series_en (= 123 тематизированных записей). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **10139/10825 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 26)

### ✅ Round 26: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **9935/10621 (93%)**, 53 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **MEXICO** — PESO/CENTAVO decimal-система. Границы проверены header-зондами (`_probe_r26_s1.py`): MAURITANIA → p900–901, **MEXICO стартает MID-PAGE на p902** (строка 1 — running header «MEXICO 901», строки 3–85 — хвост MAURITIUS KM#55/55a/56/65–71 RUPEE «Sir Seewoosagur Ramgoolam» / Bank of Mauritius, затем intro Мексики + KM#546 со строки 86), заканчивается p925 (BS set-listing appendix после последнего чанка); MOLDOVA → p926+ (running header + хвост BS-appendix + intro Молдовы). Straddle-хвоста Мексики в p926 нет (`_probe_r26_s7.py`: верх p926 = BS set-строки + intro Молдовы, чанков нет). Печатные страницы 901–924 (PDF − 1).

**Контаминация/фильтры:** 10 RUPEE-чанков на p902 (хвост Mauritius) → исключены denom-фильтром «только PESO/CENTAVO/ONZA/KILO» независимо от позиции. Строгий regex `KM#\s+<ref>\s+\S` = 345 чанков (loose давал 371 — 26 ложных Note-ссылок «Prev. KM#…» без пробела + BS set-listing «KM#908, 910…»); после denom-фильтра **335 чанков**, empty-denom=0, дублей=0, годы 2001–2017.

**Ключевые находки раунда (`_probe_r26_s1–s8.py`, `_r26_build_mexico.py`):**
- **4 straddle-региона** (p903 KM#603 хвост описания, p911 KM#790, p924 KM#611 1/4 ONZA Date-Mintage, p925 KM#677 KILO) — страницы конкатенируются со strip шумовых строк (running headers «MEXICO 901»/«902 MEXICO» + InDesign-footer «*.indd», 48 строк). KM#603 восстановлен полностью: заголовок на p902, «21 mm. Obv:... Note: Similar to KM#550 but without N.» + Date-Mintage на p903 → годы 2001—2017 (металл подтверждён в s4).
- **Libertad ONZA/KILO ×17**: малые унции KM#609–612 (серебро) и KM#671–675 (золото) БЕЗ Subject/Series; крупные KM#639/614/615 Subject: Libertad, KM#677 KILO Subject: Collector Bullion; Cultural Fusion золото KM#957–960 (1/25 ONZA, опечатки «!/25» ×3 только в скобочных пояснениях). Precious metal → памятные по uniform-правилу. Скобочные пояснения «(1/20 Troy Ounce of Silver)» удаляются из номинала и из pre-slice металла (иначе «Silver» из скобки матчится раньше реальной пробы).
- **50000 PESOS = KM#771 подлинный** (2006 World Cup Soccer, 0.999 Gold 0.2496 oz AGW, тираж 9 505) — не опечатка источника.
- **KM#894–931** = серия «Mexican Independence 200th Anniversary» (5 PESOS би-металл, 2008–2010) → памятные; опечатки металлов Aluninum/cetner/Aluminumn ×1 каждая.
- **Оборотный сет = ровно 11 refs** (подтверждено билдер-логикой в s7): KM#546 (5 C, Stainless Steel, 2001–2002), KM#547 (10 C SS 2001–2009), KM#548/549 (20/50 C Al-Bronze 2001–2009), KM#603 (PESO би-металл 2001–2017), KM#604 (2 PESOS 2001–2017), KM#605 (5 PESOS 2001–2017), KM#616 (10 PESOS CuNiZn/Al-Bron 2002–2017), KM#934/935/936 (10/20/50 C SS 2009–2017). Правило: denom ∈ MX_CIRC_DENOMS + нет Subject/Series + is_base + circ_n>0.
- **KM#546 годы 2001–2002 подтверждены**: чанк структурно полон (сразу заголовок KM#547); findstr по всему файлу — единственный «5 CENTAVOS» в секции Мексики; KM#933 не существует. Источник авторитетен.
- **Годовые пропуски — реальные в источнике** (s8): KM#604 нет 2014, KM#616 нет 2003 → запятый список, не диапазон.
- **Mintage regex с mint-mark tolerance**: «2001 Mo 34,811,000», «ND-2011 Mo 10,000 PF65 90.00» (r25-regex падал на мint-марке между годом и тиражом); ND-форматы «ND-YYYY»/«ND (YYYY)»/«ND(YYYY)».
- **Опечатки (Mandella/Beijing precedent, обе стороны):** Anniversay→Anniversary (×1 vs ×63 корректных), Natioan→National (×1), metal-опечатки Aluninum/cetner/Aluminumn (×1 каждая vs ×30+ корректных). **Manchia→Mancha** (×2 — знаменитое имя собственное «Don Quijote de la Mancha»; ноль корректных вхождений в книге, но неоднозначно → фикс с документированием обоснования). «Juarez» оставлен как есть (×2 консистентно, акцентного варианта в источнике нет).
- **Би-металл структурный парсер** (32 различных строк источника: опечатки + переносы «Aluminum- Bronze» + варианты порядка слов): normalize `-\s+`→`-`, split «center (in|within)? ring», на каждую часть — металл (silver/gold первыми, затем base-словарь longest-first), вес **предпочитает oz над g** (KM#964 total-weight-prefix «33.97 g.,» и KM#950 center-weight «16.812g» обрабатываются корректно); части без слова металла → только вес; ru опускает пробу (конвенция r22), сохраняет вес с запятой-десятичной.
- **Дефекты источника, сохранены без домысливания** (s8): KM#814/879 кольцо без слова металла («Silver» пропущен ×2); веса без единиц «20.1753 center»/«12.015 ring»/«17.154 center» (×11 чанков) восстановлены bare-decimal фоллбэком; «.500 oz.» без ведущего нуля → «0,500 унции»; KM#839 «Silver» без пробы — действительно так.
- **tm-терминаторы расширены**: Subject|Series + `Edge(?:\s+Lettering)?` — предотвращает утечку в «...ring Subject: 200th Anniversary Birth of Benito Juarez Garcia» (×1 случай). Field-label bleed scan = 0 ✓.

**`mexico.json`** (335 записей: **11 оборотных + 324 памятных**), секция SCOWC MEXICO (стр. 901–924):
- Оборотные (11): KM#546/547 (Stainless Steel), KM#548/549 (Al-Bronze), KM#603 (би-металл CuNiZn/SS… по источнику), KM#604/605, KM#616, KM#934/935/936.
- Памятные (324): 0.999 Silver ×96 / 0.999 Gold би-металл ×55 / .925 Silver би-металл; темы — 180th Anniversary of Federation ×63 (Series: Second, штаты в Rev. Legend), Numismatic Heritage of Mexico ×18, Independence 200th (KM#894–931), Libertad ONZA/KILO bullion, Cultural Fusion, World Cup Soccer (KM#771 50000 PESOS), Monetary Reform Centennial, Mexico City Mint 470th, Bank of Mexico 80th, Benito Juarez Garcia 200th; номиналы до 50000 песо и 1 кило.
- Переводы: **ру «песо»/«сентаво» НЕсклоняемы** (аттестация ru-wiki «Мексиканское песо»: «5, 10, 20 и 50 сентаво», «1, 2, 5, 10 песо»); унция склоняется (1 унция / 2 унции / 5 унций), дробные genitive sg. («1/20 унции» — конвенция SA r25); «KILO» → «1 кило»/«1 kilo»; en инвариант («2 pesos», «10 centavos», «1/20 ounce»). Проба в ru опускается («0.999 Silver» → «серебро»). Темы (series) — на английском по источнику, ru=en (конвенция r24/r25). mints=[] — конвенция SCOWC-раундов (china r24 / southafrica r25); «Mo»uniform во всех записях.

**Валидация (`_probe_r26_val.py`):** **ALL GREEN — 0 проблем**: 0 структурных / 0 nominal ASCII-leak / 0 metal-ru ASCII-leak (все 38 пар en/ru чистые) / 0 field-label bleed / 0 пустых годов / 0 mojibake / 0 KM# не найдены в секции / 0 дублей catalog_numbers; circulating set = ожидаемые 11 refs (MATCH=True); typo residuals все 0 (Anniversay/Manchia/Mandella/Aluninum/cetner/Aluminumn/Natioan); spot-checks vs raw совпадают (KM#546 2001–2002, KM#603 straddle 2001—2017, KM#616 2002–2017, KM#771 «50000 песо», KM#609 «1/20 унции», KM#677 «1 кило», KM#894 Bicentenario + Тираж 9 934 397, KM#921 без темы); series=312, notes=6 malformed=0.

**Покрытие:** 9600/10286 (93%, 52 стран) → **+335 записей = 9935/10621 (93%), 53 стран**, integrity 0 (`_coverage_all.py` + `_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=53 entries=10621 errors=0` (en-поля: nominal=10249, series=5347, metal=9395), exit=0. Дельты согласованы: +335 entries/nominal_en/metal_en, +312 series_en (= 312 тематизированных записей). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **9935/10621 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 25)

### ✅ Round 25: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **9600/10286 (93%)**, 52 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **SOUTH AFRICA** — RAND/CENT decimal-система. Границы проверены header-зондами (`_probe_r25_s1/s7.py`): SOMALILAND → p1284–1285 (mid-page), **SOUTH AFRICA стартает MID-PAGE на p1285** (строка 31: KM#221 CENT, после хвоста Somaliland KM#6/KM#2 + intro-параграфа SA с «MONETARY SYSTEM 100 Cents = 1 Rand»), заканчивается p1301; SOUTH GEORGIA → p1302+ (running header + KM#7 2 POUNDS Shackleton). Stray-скан p1302–1310: 0 RAND/CENT чанков ✓.

**Контаминация/фильтры:** p1301 содержит **4 Kon Tiki POUND-чанка** (KM#55/55a/56/56a, Ruler: Elizabeth II, Pobjoy Mint — НЕ южноафриканские; ЮАР республика без фунтов) + intro-параграф SOUTH GEORGIA → исключены denom-фильтром «только CENT/RAND/KRUGERRAND/OUNCE/PROTEA». Хвост Somaliland (KM#6 20 SHILLINGS, KM#2 1000 SHILLINGS на p1285) отсекается тем же фильтром. Остальные страницы чисты.

**Ключевые находки раунда (`_probe_r25_s1–s8.py`, `_r25_build_southafrica.py`):**
- **SOUTH AFRICA начинается mid-page на p1285**: running header «1284 SOMALILAND» устарел — секция стартает ниже, с KM#221 CENT (1 цент, Copper Plated Steel). Пер-страничный диапазон p1286–1301 терял 15 чанков (CENT ×1, 2 CENTS ×1, 5 CENTS ×11, 10 CENTS ×2) → диапазон расширен до **p1285–1301** с конкатенацией страниц.
- **88 ложных Note-ссылок** (тот же паттерн что у Китая r24): loose-парсинг давал 394 «чанков», strict regex `KM#\s+<ref>\s+\S` — 306 на p1286–1301 (+15 на p1285). Ложные — хвосты прайс-листов («KM#268-274», «MS38 2002 (7)…»).
- **Ambiguous-дубликат KM#552 ×2** (политика r23 — удалить оба): p1296 «2 RAND Rugby silver» vs p1298 «100 RAND Rhino gold» — два РАЗНЫХ монета с одним номером (ошибка источника). 317 чанков → 315 записей.
- **Straddle KM#269** (10 центов, легенда Afrika Dzonga): заголовок на p1285, Date-Mintage блок («2002 — — 0.30… / 2002 3,250 PF65 6.00») на p1286 после section running header (orphan-регион). Конкатенация страниц восстановила чанк целиком (Тираж 3 250 шт.). Единственный orphan-регион в секции (скан `_probe_r25_s5.py`).
- **Дискриминатор circulating**: у ЮАР proof-строки идут В ТОМ ЖЕ чанке что и circulation («2003 — — 0.30…» + «2003 2,909 PF65 6.00»), поэтому `has_pf` НЕ маркер proof-only (в отличие от Китая r24). Вместо этого: **circ-line > 0** (строка года без PF-грейда) → circulating-кандидат; proof-only чанки имеют 0 circ-строк.
- **Bi-metallic 5 RAND ×8** (KM#281/297/492/346/446/470/499/506, 2004–2011): «Bi-Metallic Brass center in Copper-Nickel ring», Edge Lettering «SARB R5"» ×10 — ПОДЛИННЫЕ оборотные (circulation-строки + CW privy mintage). s3/s4-зонды их не увидели (regex обрезал до «Bi-Metallic» без base-metal токена) — исправлено BASE_METALS + is_base bi-metallic ветка.
- **Mandella→Mandela** (KM#439 Subject «Nelson Mandella, 90th Birthday»): ×1 опечатка vs ×11 корректных вхождений в секции — тот же паттерн что Bejing→Beijing (r24). Остаток после билда: 0.
- **Metal-фиксы**: `Bronze[^,\n]*` захватывает «Bronze Plated Steel» (r24 regex обрезал до «Bronze»); новые METAL_RU: bronze plated steel → «сталь, покрытая бронзой», nickel plated copper → «медь, покрытая никелем», copper-nickel plated nickel (KM#555) → «медно-никелевый сплав, покрытый никелем»; TRIMETAL_WHOLE_RU += «brass center in copper-nickel ring» → «латунный центр в мельхиоровом кольце».

**`southafrica.json`** (315 записей: **83 оборотных + 232 памятных**), секция SCOWC SOUTH AFRICA (стр. 1284–1300):
- Оборотные (83): KM#221 (1 цент, Copper Plated Steel, 2001), KM#222 (2 цента), 5 центов ×11 (2001–2011, Copper Plated Steel, Blue crane), 10 центов ×11 (Bronze Plated Steel; KM#465 2009 — Copper Plated Steel), 20 центов ×11, 50 центов ×14 (вкл. KM#287 2002 «Soccer player» и KM#330 2003 «Strelitzia» — тематические реверсы без Subject/Series, circulating по uniform structural rule), 1 рэнд ×11 + 2 рэнда ×11 (Nickel Plated Copper), 5 рэндов ×12 (Nickel Plated Copper ×3 2001–2003 + Bi-Metallic ×8 2004–2011 + KM#555 2012 «Black wildebeest»). Legends rotates по официальным языкам (ISEWULA AFRIKA / Afrika Dzonga / Aforika Borwa / uMzantsi Afrika…).
- Памятные (232): 0.925 Silver / 0.999–0.9999 Gold / 0.917 Gold; Krugerrand ×4 (Paul Kruger/Springbok, 0.917 Gold), Natura series ×4 (Gemsbok, 0.9999 Gold OUNCE), Tourism ×2 (PROTEA), Wildlife-серии, Nelson Mandela «Life of…» / 90th Birthday, World Cup Soccer, 90th Anniversary of the Rand, Griqua Town Coinage; номиналы до 200 рэндов (1 кг золото); 2-1/2 CENTS ×13 серебряные.
- Переводы: **ру «рэнд» склоняется** (м.р.: 1 рэнд / 2 рэнда / 5 рэндов — подтверждено ru-wiki + госсемант. словарь Фенглер–Гироу–Унгер использует «рэнд»); «цент» по конвенции usa.json («1 цент», «10 центов»); дробные — genitive singular («1/10 унции», «1/4 крюгерранда», «1/10 протеи», «2 1/2 цента»; конвенция niue/gb/sssr); en инвариант («2 rand», «10 cents», «2-1/2 cents»). Проба в ru опускается («0.999 Gold» → «золото») — консистентно со всеми странами.

**Валидация (`_probe_r25_val.py`):** **ALL GREEN — 0 проблем**: 0 структурных / 0 nominal ASCII-leak / 0 metal-ru ASCII-leak (все 10 пар en/ru чистые) / 0 field-label bleed / 0 пустых годов / 0 mojibake / 0 KM# не найдены в секции / 0 дублей catalog_numbers; circulating set = ожидаемые 83 refs (MATCH=True); Mandella residual 0; spot-checks vs raw совпадают (KM#221/269/555/105/264/262/347/227/439/281/242/287/330).

**Покрытие:** 9285/9971 (93%, 51 стран) → **+315 записей = 9600/10286 (93%), 52 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=52 entries=10286 errors=0` (en-поля: nominal=9914, series=5035, metal=9060), exit=0. Дельты согласованы: +315 entries/nominal_en/metal_en, +155 series_en (= 155 тематизированных записей). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **9600/10286 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 24)

### ✅ Round 24: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **9285/9971 (93%)**, 51 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **CHINA, PEOPLES REPUBLIC** — крупнейшая оставшаяся несобранная секция (asian decimal-free units YUAN/JIAO/FEN). Границы проверены header-зондом (`_probe_r24_s1.py`): CAYMAN → p349, CHAD → p350–351, **CHINA PRC → p352–379** (печатные 351–378), CHINA TAIWAN → p380–381, COLOMBIA → p382+.

**Контаминация/фильтры:** p352 (первая страница CHINA PRC) содержит **6 чилийских PESOS-чанков** (KM#232/228.2/219.2/219.3/236/235 — O'Higgins, би-металл под заголовком CHINA; bleed с границы CHAD) → исключены denom-фильтром «только YUAN/JIAO/FEN». Остальные 27 страниц (p353–379) полностью чисты (foreign-token=0). Denom census: 10 YUAN ×214, 50 ×91, 100 ×65, 200 ×65, 2000 ×47, 300 ×38, bare YUAN ×29, 10000 ×28, 3 ×26, 15 ×25, 5 ×23, 20 ×21, 150 ×20, 500 ×15, JIAO ×3, 5 JIAO ×2, 100000 ×2, FEN ×1, 3000 ×1, 30 ×1.

**Фиксы парсера/качества (ключевые находки раунда, `_r24_build_china.py`, зонды `_probe_r24_s1–s10.py`):**
- **Ложные Note-ссылки (строгий KM#-regex):** 9 «empty-denom» чанков оказались ссылками внутри полей Note («Note: Prev. Y#X; KM#Y.» — форма «KM#1212.» без пробела после # и с точкой сразу после ref). Строгий regex заголовка `KM#\s+<ref>\s+\S` отсекает их; родительские чанки (KM#1570, 1677, 1679–1682, 1685–1687) возвращают себе хвосты Date-Mintage. Строгий парсинг: **723 чанков, все ref уникальны** (ambiguous-дубликатов нет — политика r23 не потребовалась).
- **Year-guard баг:** защитный regex `^(19|20)\d{2}` ошибочно убивал legit номинал **«2000 YUAN»** (47 золотых памятных ×155 г!) как «год». Убран: при строгом парсинге year-bleed структурно невозможен (чанк всегда начинается с реального заголовка «KM# <ref>»).
- **Split на границе страниц:** KM#1367 (50 YUAN, золото, панда Temple of Heaven 2001) — заголовок на p374, а блок Date-Mintage («2001 D 150,000 / 2001 50,000») продолжался на p375 после строки заголовка секции. Пер-страничный парсер терял continuations → **страницы конкатенируются** в parse_section (зонд `_probe_r24_s10.py`: ровно ОДИНА orphan-continuation регион на всю секцию — p375; header-строки/InDesign-footer не несут field-токенов и 4-значных годов).
- **Metal-regex фиксы:** `Brass[^,\n]*` (KM#1411 «Brass Plated Steel» → сталь, покрытая латунью), `Stainless[^,\n]*` (KM#1210b «Stainless Steel, 19 mm.» — остановка на запятой, без утечки размера); size-bleed safety net.
- **Ru-переводы металлов:** platinum/palladium fallthrough («0.999 Platinum» → платина, KM#1573 «0.9995 Platinum» → платина, KM#1534 «0.999 Palladium» → палладий); METAL_RU += nickel plated brass (латунь, покрытая никелем), nickel clad steel / brass plated steel (сталь, покрытая никелем/латунью); TRIMETAL_WHOLE_RU += KM#2096 «Nickel-steel center with Nickel-brass ring» → «биметалл: стально-никелевый центр в кольце из никелевой латуни».
- **Опечатка:** Bejing→Beijing (×29 опечаток vs ×41 корректных вхождений в секции — подтверждено; KM#1671–1673 «29th Summer Olympics, Beijing»).

**`china.json`** (717 записей: **16 оборотных + 701 памятных**), секция SCOWC CHINA PRC (стр. 351–378):
- Оборотные (16): base metal + низкий номинал {YUAN, JIAO, FEN, 5 JIAO} + нет Subject/Series + не proof-only: KM#1 (1 фэнь, Aluminum, 2005–2011), KM#1210/1210a/1210b (1 цзяо, Aluminum/Copper-Nickel/Stainless Steel), KM#336/1411 (5 цзяо, Brass/Brass Plated Steel), KM#1212 (1 юань, Nickel Plated Steel, «Chrysanthemum», 2001–2015), KM#1465/1521/1522/1574/1810–1813/2080 (1 юань, Brass/Nickel Plated Steel/Nickel Clad Steel). Base-metal «5 YUAN» ×19 — коллекционные выпуски (у КНР нет регулярного оборотного 5-юаня) → памятные.
- Памятные (701): precious .999/.9999 серебро/золото + платина/палладий; темы — Year of the Zodiac (Rooster/Dog/Pig/Bull/Rabbit/Snake…), 29th Summer Olympics Beijing, панды, Temple of Heaven, Mogao/Yungang Grottoes, P.R.C. anniversaries, Chinese Space Program (KM#2096 би-металл), номиналы до 100000 юаней (1 кг золото).
- Переводы: **юань/цзяо/фэнь несклоняемы в ru** (форм plural нет), yuan/jiao/fen инвариантны в en; проба в ru опускается («0.999 Silver» → «серебро») — консистентно с конвенцией всех стран; темы (series) — на английском по источнику.

**Валидация (`_probe_r24_val.py`):** **0 структурных проблем, 0 nominal ASCII-leak, 0 metal-ru ASCII-leak, 0 metal field-label bleed, 0 series field-label bleed, 0 записей без года, 0 KM# не найдены в секции, 0 mojibake; 0 непереведённых металлов** (все 17 пар en/ru полностью переведены). Circulating-сет = ожидаемые 16 refs. Spot-checks vs raw совпадают (KM#1523/1864/2068/1695/1968/1818).

**Покрытие:** 8568/9254 (92%, 50 стран) → **+717 записей = 9285/9971 (93%), 51 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=51 entries=9971 errors=0` (en-поля: nominal=9599, series=4880, metal=8745), exit=0. Дельты согласованы: +717 entries/nominal_en/metal_en, +503 series_en (= 505 тематизированных − 2 PESOS-чанков с темами). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **9285/9971 = 93%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 23)

### ✅ Round 23: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **8568/9254 (92%)**, 50 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **SOLOMON ISLANDS** выбрана как чистейший decimal-кандидат после reconnoiter-сканирования контаминации по всем несобранным секциям (`_probe_r23_s5.py`). Границы проверены header-зондом (`_probe_r23_s6.py`): SLOVENIA → p1265, **SOLOMON ISLANDS → p1266–1273** (печатные 1265–1272), SOMALIA → p1274+. Все 8 страниц чистый SOLOMON ISLANDS.

**Reconnoiter контаминации (ключевой вывод раунда):** систематический сканнер (`_probe_r23_s5.py`, header-regex исправлен включением запятой → «CHINA, PEOPLES REPUBLIC» / «CHINA, REPUBLIC OF TAIWAN» больше не сливаются с CHAD) выявил **межстрановую контаминацию text-layer** в нескольких регионах: BARBADOS p166–167 (бангладешские TAKA ×11, «Sheikh Mujibur Rahman»), ARUBA p50–53 (армянские DRAM ×18, «Liberation of Shushi»), CHAD/CHINA-граница p351–352 (чилийские PESOS/O'Higgins под заголовком CHINA), MALDIVE (RINGGIT bleed), GIBRALTAR (CEDI/PESEWA — эфиопские единицы), ISLE OF MAN p733 (AGOROT/NOBLE). Эти секции **исключены как грязные** (консервативная директива). Также исправлено заблуждение предыдущего раунда: «CHAD 775 (p350–381)» был НЕверен — s1 header-regex не включал запятую, поэтому CHINA PRC (p352–379) слился в диапазон CHAD; истинный CHAD = p350–351 (~30 FRANC CFA чанков), CHINA PRC = отдельная огромная секция. **SOLOMON ISLANDS = 190 KM#-чанков, empty-denom=0, non-target denoms=0** — абсолютно чистая десятичная секция (доллары/центы), точь-в-точь паттерн decimal-билдера Cook/Fiji/Palau/BVI.

**Контаминация/фильтры:** denom census чист: 5 DOLLARS ×58, 10 DOLLARS ×50, DOLLAR ×41, 25 DOLLARS ×33, 2 DOLLARS ×5, 50 CENTS ×3. Ноль не-целевых номиналов. **Ambiguous-дубли KM#:** KM#137a и KM#139a встречаются по 2 раза в источнике для РАЗНЫХ монет (KM#137a = 50 CENTS «Eagle» 2012 ИЛИ 25 DOLLARS «AV-8B Harrier II» 2005; KM#139a = 2 DOLLARS «Bokolo» 2012 ИЛИ 25 DOLLARS «Douglas DC-3» 2005) — конфликт ссылок в исходном каталоге, неверифицируемо (Numista исключён) → консервативно отброшены ВСЕ вхождения обоих refs (4 чанка), вместо коммита потенциально неверной привязки KM#.

**`solomonislands.json`** (186 записей: **6 оборотных + 180 памятных**), секция SCOWC SOLOMON ISLANDS (стр. 1265–1272):
- Оборотные (6): низкие номиналы base-metal регулярных выпусков — KM#29a/237 (50 CENTS, Nickel Plated Steel), KM#72 ($1 Copper-Nickel), KM#72a ($1 Nickel Plated Steel), KM#238 ($1 Aluminum-Bronze), KM#239 ($2 Aluminum-Bronze). Правило: base metal + низкий номинал (50 CENTS/DOLLAR/2 DOLLARS) + нет Subject/Series + не proof-only.
- Памятные (180): precious-metal коллекционные (серебро .900/.925/.999, золото .585/.999) с темами — Seven Ancient/New Wonders of the World, 2014 FIFA World Cup Brazil (11 Friends), WWI (Gallipoli/Somme/Fromelles/Lone Pine), Archangels (colorized), Royal Dynasties, Ships and Explorers (HMS Beagle/Warrior/Golden Hind), Great Rulers (Peter/Catherine the Great), Maya Calendar, Smallest Gold Coins, Eldorado, Solar System, Matroyshka. High-denom ($5/$10/$25) и proof-only (KM#159/160/161 Bronze Archangels PF65) → памятные.
- Переводы: цент/цента/центов, доллар/доллара/долларов; металлы (Nickel Plated Steel → никелированная сталь, Copper-Nickel → медно-никелевый сплав (мельхиор), Aluminum-Bronze → алюминиевая бронза, Bronze → бронза); проба в ru опускается («0.999 Silver» → «серебро», «0.585 Gold» → «золото») — консистентно с конвенцией всех стран. Темы (series) — на английском по источнику.

**Фиксы парсера/качества (`_r23_build_solomonislands.py`, зонды `_probe_r23_s*.py`):**
- **Field-bleed фикс (Shape:/Issuer:):** subject/series regex stop-list не включал `Shape:`/`Issuer:`, поэтому «Shape: 7-Sided» и «Issuer: 11» протекали в тему (KM#204 «Icarus Issuer: 11», KM#240/241/250 «… Shape: 7-Sided»). Добавлены терминаторы `Shape:|Issuer:` → темы чистые («Icarus», «Royal Train», «Queen Elizabeth II», «Queen Elizabeth II 60th Wedding Anniversary»).
- **Опечатки text-layer (clean_mojibake):** FiFA→FIFA (KM#219), Olumpics→Olympics (KM#124), Calndar→Calendar (KM#231; KM#232 имеет корректное «Maya Calendar»), Smalles→Smallest (KM#231 series; KM#232 «Smallest Gold Coins») — каждая опечатка подтверждена корректным вхождением в той же секции. По прецеденту Bejing→Beijing (r22) / Rootball→Football (r20). Proper-noun варианты (Neferititi, Machu Pichu, Mausollos, Colossos of Rhodos) оставлены как source-варианты (консервативно).
- **Proof-only детекция:** has_pf = наличие PF-грейда в Date-Mintage регионе → proof-only монеты (KM#159/160/161 Bronze Archangels, PF65 17.50) исключены из circulating.
- Годы: фильтр [2001, 2018] (диапазон Solomon-данных 2001–2016). Артефакты: 0 пропущено. Mojibake: 0 À/¿.

**Валидация (`_probe_r23_val.py`):** **0 структурных проблем, 0 nominal ASCII-leak, 0 metal field-label bleed, 0 series field-label bleed (Shape:/Issuer:), 0 записей без года, 0 KM# не найдены в секции, 0 mojibake; 0 непереведённых металлов** (все 11 пар en/ru полностью переведены). Circulating-сет = [29a, 237, 72, 72a, 238, 239] (6, как задумано). Spot-checks vs raw совпадают.

**Покрытие:** 8382/9068 (92%, 49 стран) → **+186 записей = 8568/9254 (92%), 50 стран**, integrity 0 (`_coverage.py`). unfilled осталось 686 (document-only: ukraine 300, canada 72 и т.д. — не уменьшаются от добавления стран). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=50 entries=9254 errors=0` (en-поля: nominal=8882, series=4377, metal=8028), exit=0. Дельты согласованы: +186 entries/nominal_en/metal_en, +124 series_en (= 186 − 62 записей без темы). Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **8568/9254 = 92%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0). Второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 22)

### ✅ Round 22: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **8382/9068 (92%)**, 49 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **BRITISH VIRGIN ISLANDS (BVI)** выбрана как крупнейшая оставшаяся преимущественно-десятичная секция (`_probe_r22_s1.py`). Границы проверены header-зондом: BRITISH ANTARCTIC TERRITORY → p219, **BVI → p220–233** (печатные 219–232), BRUNEI → p234+.

**Контаминация/фильтры:** из 303 KM#-чанков **15 чанков «2 POUNDS»** (KM#2–9, стр. 220 — британские royal-темы: Engagement/Royal Wedding 2011, Coronation 50th, Prince Philip 90th) = bleed/не на BVI (BVI использует доллары) → консервативно исключены decimal-фильтром (как не-десятичный bleed в раундах Fiji/Cook). Остаток: **288 DOLLAR-чанков** = чистые BVI. Denom census: 10 DOLLARS ×101, DOLLAR ×86, 100 DOLLARS ×33, 5 DOLLARS ×19, 50/20/25/75/125/200/250/500 DOLLARS, 2/4/30 DOLLARS, десятичные «1.50/2.50 DOLLARS» ×3.

**`bvi.json`** (288 памятных, **0 оборотных** — коллекционный эмитент, как Palau/Cook), секция SCOWC BVI (стр. 219–232):
- Оборотные (0): BVI использует доллар США; собственная чеканка 2002–2015 полностью памятная ($1–$500). Все $1 Copper-Nickel тематизированы (Sir Francis Drake, Sir Walter Raleigh, Queen's Golden Jubilee, Teddy Bear Centennial, Princess Diana) → памятные по правилу. Пустой whitelist ⇒ 0 circulating (подтверждено: circulating-сет = []).
- Памятные (288): серия Beijing Olympics (Tennis/Swimming + титановые KM#383–387), marine life (Sea horse/Dolphin KM#447/454, Pink Flamingo KM#475 — титан), серебряное/золотое дрейф-литьё .925/.999/.9999, royal-темы в долларовом сегменте. Номиналы $1–$500 + десятичные «1,50/2,50 доллара» (KM#429, KM#269.1/269.2).
- Переводы: доллар/доллара/долларов; металлы (Copper-Nickel → медно-никелевый сплав (мельхиор), Titanium → титан); темы (series) — на английском по источнику.

**Фиксы парсера/качества (`_r22_build_bvi.py`, зонды `_probe_r22_s1–s3.py`, дифф `_probe_r22_diff.py`):**
- **tm-regex capture bleed фикс:** би-металлические монеты без size-маркера (`, N mm`) — KM#340 «Bi-Metallic Silver center in Gold ring», KM#389 «Bi-Metallic Titanium and gold» — захватывали «Ruler/Obv/Rev…». Добавлены field-label терминаторы: `(?:,\s*[\d.]+\s*mm\.?|\s+(?:Ruler|Obv\.?|Rev\.?|Edge|Note|Shape)\s*:|$)`.
- **Титан (9 пустых metal):** причина — в regex металлов отсутствовала альтернатива `Titanium` (НЕ «(No Composition)», как Fiji KM#337). Три варианта записи: «0.990 Titanium» с пробой (KM#284/475), чистый «Titanium» (KM#447/454), металл встроен между номиналом и «Ruler:» (Beijing Olympics KM#383–387). Фикс: альтернатива `Titanium` + ru-fallback «титан»; проба в ru опускается — консистентно со конвенцией всех стран («0.999 Silver» → «серебро», «0.925 Gold» → «золото»).
- **TRIMETAL_WHOLE_RU:** whole-phrase ru-маппинг 5 BVI-композиций устранил English-leak: «Silver center in Gold ring» → «серебряный центр в золотом кольце», «Gold and Titanium» → «золото и титан», «Silver, Gold and Titanium» → «серебро, золото и титан», «.990 Titanium 2g center in .9999 Gold 9g ring» → «.990 титан 2 г в центре, .9999 золото 9 г в кольце», «Titanium and gold» → «титан и золото».
- **Bejing→Beijing:** систематическая опечатка text-layer (8 записей, Beijing Olympics) очищена в clean_mojibake — по прецеденту Rootball→Football (раунд 20).
- Decimal-dollar ветки: «2.50 DOLLARS» → «2,50 доллара» / «2.50 dollars» — работают (KM#429 «1,50 доллара», KM#269.1/269.2 «2,50 доллара»).
- Годы: фильтр [2001, 2018] (диапазон BVI-данных 2002–2015). Артефакты: 0 пропущено. Дедупликация KM#: 0 коллизий. Mojibake: 0 À/¿.

**Валидация (`_probe_r22_s2.py` + дифф `_probe_r22_diff.py`):** **0 структурных проблем, 0 metal field-label bleed, 0 записей без года, 0 ASCII-leak в ru-номиналах, 0 KM# не найдены в секции, 0 mojibake; 0 непереведённых металлов** (все 22 пары en/ru полностью переведены). Дифф исходного черновика vs финал: ровно 17 изменённых записей (9 титан + 6 би/триметалл + 2 additional Beijing-only), регрессий нет.

**Покрытие:** 8094/8780 (92%, 48 стран) → **+288 записей = 8382/9068 (92%), 49 стран**, integrity 0 (`_coverage.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=49 entries=9068 errors=0` (en-поля: nominal=8696, series=4253, metal=7842), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **8382/9068 = 92%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); пережил рестарт сервера (PID 24396 + worker 20932, `_commons_cache.json` обновляется). Второй инстанс не запускался. OCR-данные НЕ использовались. Python: `E:\CoinDetailCompare\env\venv\Scripts\python.exe`; прогон зондов через `cmd /c "python -X utf8 script > out.txt 2>&1"`.

## Completed This Round (round 21)

### ✅ Round 21: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **8094/8780 (92%)**, 48 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **PALAU** выбрана как чистейший decimal-кандидат среди крупнейших несобранных секций (`_probe_r21_s1.py`: reconnoiter PALAU 421 / SOUTH AFRICA 394 / MEXICO 371 / BVI 303 / INDIA-REPUBLIC 252). SOUTH AFRICA (RAND/CENT + KRUGERRAND/OUNCE-дроби + 88 пустых denom + POUND bleed), MEXICO (PESO/CENTAVO но тяжёлый RUPEE-bleed + мусор), INDIA-REPUBLIC (RUPEE но RUPIAH-bleed Индонезии + 102 пустых) — грязнее; BVI имеет «2 POUNDS» ×15 контaminaцию. **PALAU = чистые десятичные DOLLARS, ноль контаминации** (все 421 чанков — долларовые номиналы), проверенный decimal-билдер. Границы уточнены header-зондом: PAKISTAN → стр. 1049, **PALAU → стр. 1050–1079** (печатные 1049–1078), PANAMA → стр. 1080+. Все 30 страниц чистый PALAU.

**Контаминация/фильтры:** не потребовались — все 421 KM#-чанков имеют долларовый номинал (denom census: 5 DOLLARS ×187, DOLLAR ×167, 2 DOLLARS ×31, 10 DOLLARS ×29, 500/50/20 DOLLARS). Ноль пустых/не-десятичных номиналов.

**`palau.json`** (421 памятных, **0 оборотных** — коллекционный эмитент, как Cook Islands), секция SCOWC PALAU (стр. 1049–1078):
- Оборотные (0): Палау использует доллар США; собственная чеканка — только памятные ($1–$500), регулярного оборота 2001–2015 нет. Все $1 Copper-Nickel тематизированы (Marine Life Protection, Endangered Wildlife) → памятные по правилу. Пустой whitelist ⇒ 0 circulating (подтверждено: circulating-сет = []).
- Памятные (421): Marine Life Protection (KM#56–92), Endangered Wildlife (KM#167), золотые реплики древнеримских монет (KM#235–238 Augustus/Germanicus/Julius Caesar/Brutus aureus/denarius, KM#244–247 Claudius/Tiberius/Caligula/didrachm — «MMIX (2009)»), Teutobury Forest 2000-летие (KM#260 серебро), Ferrari 60 Years Anniversary (KM#121 Cu-Ni + KM#130–134 серебро $2, ND-2007), Madonna and child (KM#177 золото), Teddy bear/Angel/Golden Butterfly irregular-золото (KM#303/317/410), Our Lady of Fatima (KM#429), Treasure board game 680 г новелти (KM#490 «Copper and Zinc»), Four leaf clover и др. Номиналы $1–$500, серебро .900/.925/.999, золото .999/.9999, Cu-Ni, Bi-Metallic, Copper and Zinc.
- Переводы: доллар/доллара/долларов; металлы (Copper-Nickel → медно-никелевый сплав (мельхиор), Bi-Metallic → биметалл, **Copper and Zinc → медь и цинк**). Темы (series) — на английском по источнику.

**Парсинг/качество (`_r21_build_palau.py`, зонды `_probe_r21_s*.py`) — 2 фикса парсера дат:**
- **ND-YYYY фикс:** 12 чанков изначально пропущено как артефакты (нет года + нет Subject) из-за формата дат «ND-YYYY» (No Date + год атрибуции): KM#121/130–134 (Ferrari, ND-2007), KM#177 (Madonna, ND-2009), KM#303/317 (ND-2010), KM#410 (ND-2011). ND-regex расширен до `\s*ND\b` + извлечение года → все 12 восстановлены как памятные с годом + тиражом. Ferrari 60-летие = 2007 ✓ (годы достоверны).
- **MMIX (YYYY) фикс:** 9 записей без года — формат дат «MMIX (2009)» (римские цифры + арабский год в скобках): KM#235–238/244–247 (золотые античные реплики), KM#260 (Teutobury серебро). Добавлена ветка извлечения года в скобках `\((?:19|20)\d{2}\)` → все 9 восстановлены с годом 2009 + тиражом. **empty-years: 0.**
- Годы: фильтр [2001, 2018] (диапазон PALAU-данных 2001–2015). Артефакты: 0 пропущено (после фиксов). Дедупликация KM#: 0 коллизий.
- Mojibake: clean_mojibake (À→fl, ¿→fi) + Rootball→Football; **0 артефактов À/¿** в файле (¿ в raw Obv/Rev-описаниях не попадают в поля).
- Валидация (`_probe_r21_s3.py`): **0 структурных проблем, 0 metal field-label bleed, 0 записей без года, 0 KM# не найдены в секции (page-scoped), 0 mojibake**; circulating-сет = [] (Палау коллекционный подтверждён); восстановленные ND-монеты (KM#121/130–134/177/303/317/410) все с годом+тиражом; metal-аудит **0 непереведённых**.

**Покрытие:** 7673/8359 (91%, 47 стран) → **+421 записей = 8094/8780 (92%), 48 стран**, integrity 0 (`_coverage.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=48 entries=8780 errors=0` (en-поля: nominal=8408, series=4080, metal=7554), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **8094/8780 = 92%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 20)

### ✅ Round 20: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **7673/8359 (91%)**, 47 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **FIJI** выбрана как чистейший decimal-кандидат среди крупнейших несобранных секций (`_probe_r20_s1.py`: reconnoiter ISLE OF MAN 741 / GIBRALTAR 727 / FIJI 474 / KOREA-NORTH 1055). ISLE OF MAN/GIBRALTAR доминируются CROWN + дробными кронами (1/5, 1/25 CROWN) — GB-билдер их не покрывает = сложнее; KOREA-NORTH won/chon + политические темы = выше риск (отложен); **FIJI десятичные доллары/центы → проверенный decimal-билдер Cook Islands (r19)**. Границы уточнены header-зондом (`_probe_r20_s7.py`): FALKLAND ISLANDS → стр. 503, **FIJI → стр. 504–525** (печатные 503–524, заголовки «FIJI 503»…«524 FIJI»), FINLAND → стр. 526+. Все 22 страниц 504–525 — чистый FIJI.

**Контаминация и фильтры:** p504 начало — возможный bleed FALKLAND (CROWN) + не-десятичные токены (CROWN ×5, PACIFIC SOVEREIGN, PENNI'A); все отсекаются decimal-фильтром `^([\d/\.\-]+\s+)?(CENT|CENTS|DOLLAR|DOLLARS)\b`. Итог: **450 KM#-чанков** после decimal+year-фильтра (denom census: 10 DOLLARS ×207, DOLLAR ×137, 2 DOLLARS ×36, 5/50 DOLLARS, центы).

**`fiji.json`** (449: **8 оборотных** + 441 памятных), секция SCOWC FIJI (стр. 503–524):
- Оборотные (8, ручная сверка `_probe_r20_s2.py`): KM#49a (1 цент, Copper Plated Zinc, 2001—2005, тиражи **5,88/8,03/8,84/9,72 млн** = точно оборотные), KM#50a (2 цента, CP Zinc, 2001—2005, 2,8–7,8 млн), KM#119 (5 центов, Nickel Plated Steel, 2009—2010), KM#121 (20 центов, NPS, 2009—2010), KM#333 (10 центов, NPS, 2012—2013), KM#334 (20 центов, NPS, 2012—2013), KM#335 (50 центов, NPS, 2012—2013), KM#336 (1 доллар, Brass Plated Steel, 2012—2013). **Ключевой фикс:** `BASE_METALS` Initially не содержал `zinc` → KM#49a/50a (миллионные тиражи) ошибочно классифицированы как памятные; добавление `zinc` в BASE_METALS исправило. Правило: десятичный номинал + base metal + без Subject/Series + мультигодные даты (≥2 лет).
- Памятные (441): доминирует серия мелких 11-мм золотых «мировых достопримечательностей» $10 (KM#298–305, 383–392, 426–440: Matterhorn, Bay of Halong Viet Nam, Amazon Brazil, Monument Valley USA, Pamukkale Turkey, Belem tower Portugal, Coliseum Rome, Christ the Redeemer Rio, Hagia Sophia Istanbul, Statue of Liberty NY, Stonehenge UK, Taj Mahal, Machu Picchu, Kilimanjaro и др.), плюс FIFA World Cup (KM#108 Germany 2006; **KM#154–163 South Africa 2010 tri-metallic**), London Olympics 2012, Sochi 2014, Euro motif, Diamonds of Nature, Aztec Calendar, Year of the Dragon. Номиналы $1–$1000, серебро .999/.925, золото .585/.916/.999/.9999, платина.
- Переводы: цент/цента/центов, доллар/доллара/долларов; металлы (Copper-Nickel → медно-никелевый сплав (мельхиор), Nickel Plated Steel → никелированная сталь, Brass → латунь, Aluminum-Bronze → алюминиевая бронза, Platinum → платина). Темы (series) — на английском по источнику.

**Фиксы металлов/артефактов (раунд 20, `_probe_r20_s5.py`–`_probe_r20_s8.py`):**
- **Tri-Metallic (KM#154–163, FIFA South Africa 2010 $1):** состав «Tri-Metallic Copper center, Brass inner ring, Copper-Nickel outer ring» изначально захватывался неполно как «Copper center» (непереведено). Фикс: полный захват Bi/Tri-Metallic-композиции + ru-перевод **«трёхметалл: медный центр, латунное внутреннее кольцо, мельхиоровое внешнее кольцо»** (TRIMETAL_PART_RU).
- **Metal-переводы:** добавлены `copper`→«медь», `copper plated zinc`→«цинк, покрытый медью»; gender-aware суффикс покрытия (Copper Plated Silver → «медь, **покрытая** серебром», женский род; позолоченный/ая согласуется).
- **«Rootball»-артефакт:** KM#108 series «XVIII FIFA World Rootball Championship» → очищено до «Football» (изолированный text-layer-артефакт, 1 раз во всём файле; FIFA = football достоверно).
- **KM#337 «(No Composition)»:** источник явно оставляет состав unspecified (2 доллара, 27.5 mm, Gani Yatu/Peregrine Falcon + Tanoa drinking vessel, 2012—2013). Metal оставлен пустым (честно, без фабрикаций). Единичный случай в FIJI. Принят как source-accurate исключение (аналог приемлемых empty-years раундов).
- **KM#305 «Map of Estonia» проверено как подлинное:** стр. 519 — заголовок «518 FIJI», KM#305 стоит в непрерывной последовательности фижийских 11-мм золотых landmark-памятных (KM#304 Sossusvlei/Namibia → KM#305 → KM#426 Niagara Falls), десятичный номинал + «Ruler: Elizabeth II». Тематически необычно, но source-faithful и структурно встроено — оставлено (Estonia-bleed невозможен: секции country-ordered, Estonia в E, использует центы не доллары).

**Парсинг/качество (`_r20_build_fiji.py`, зонды `_probe_r20_s*.py`):**
- Годы: фильтр [2001, 2018] (диапазон FIJI-данных 2001–2017).
- Артефакты: 1 чанк пропущено (KM#95 «South Pacific Games … Note: Proof like examples», **без таблицы дат** = cross-ref фрагмент).
- Дедупликация KM#: 0 коллизий.
- Mojibake: clean_mojibake (À→fl, ¿→fi) + Rootball→Football; **0 артефактов À/¿** в файле.
- Валидация (`_probe_r20_s3.py`): единственные 2 «структурных проблемы» = KM#337 пустой metal/metal_en (принятое исключение); **0 metal field-label bleed, 0 записей без года, 0 KM# не найдены в секции (page-scoped), 0 mojibake**; circulating-сет = ровно {49a, 50a, 119, 121, 333, 334, 335, 336}; spot-check сверен с raw (все 8 оборотных + памятные выборки: FIFA Germany, London Olympics, Diamonds of Nature, Euro motif).
- Metal-аудит (`_probe_r20_s5.py`): 24 различимых (metal_en, metal_ru) пар; **0 непереведённых** кроме пустого KM#337.

**Покрытие:** 7224/7910 (91%, 46 стран) → **+449 записей = 7673/8359 (91%), 47 стран**, integrity 0 (`_coverage.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=47 entries=8359 errors=0` (en-поля: nominal=7987, series=3824, metal=7133), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **7673/8359 = 91%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 19)

### ✅ Round 19: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **7224/7910 (91%)**, 46 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **COOK ISLANDS** выбрана как 2-я крупнейшая несобранная секция (`_probe_r19_s1.py`: полная карта секций; KOREA-NORTH 1055 отложена — won/chon + политические темы = выше риск; Cook Islands десятичные/NZ-доллары → проверенный decimal-подход). Границы уточнены (`_probe_r19_s3.py`): CONGO REPUBLIC → стр. 394–395, **COOK ISLANDS → стр. 396–449** (печатные 395–448, заголовок «COOK ISLANDS 395»), CREEK NATION POARCH CREEK INDIANS → стр. 450–451, CROATIA → стр. 452+. **Важно:** s1-карта секций ошибочно отнесла COOK ISLANDS к 396–450 (не распознала p450 как начало CREEK из-за заголовка «CREEK NATION 449POARCH CREEK INDIANS»); header-зонд исправил диапазон на **396–449**.

**Контаминация и фильтры:** p396 начало — bleed CONGO REPUBLIC (1000/1500 FRANCS ×9), p449 конец — bleed PENNY/PENCE/COLONES, p450 CREEK NATION — COLONES-токены; все не-десятичные → отсекаются decimal-фильтром `^([\d/\.\-]+\s+)?(CENT|CENTS|DOLLAR|DOLLARS)\b`. **Критично:** p450 (CREEK NATION) имеет 2 чанка с десятичным номиналом «DOLLAR» — исключены диапазоном 396–449 (не 396–451); это убрали ровно 2 CREEK-чанка (944→942 против диапазона до 451). Итог: **942 KM#-чанков** после decimal+year-фильтра.

**`cookislands.json`** (940 памятных, **0 оборотных** — belarus-style), секция SCOWC COOK ISLANDS (стр. 395–448):
- **Оборотные (0):** Cook Islands — коллекционный эмитент, использующий новозеландскую валюту; регулярного оборота 2001–2016 нет. Кандидаты проверены вручную (`_probe_r19_s5.py`): KM#416 ($1 Copper-Nickel, фигура Tangaroa, **Scalloped**-форма, только 2003/2010, тираж «—») и KM#417 ($2, **Triangle**-форма, ступка/pestle Atiu, 2003/2010) — спец-формы = коллекционные; KM#470 ($1 Bronze-silver-plated, «Statue of Liberty and Twin Towers» / «WE WILL NEVER FORGET» = 9/11, только PF65) — памятная; центы KM#419–423 (Aluminum, 2003) и KM#756–761 (2010, баз-металлы) — однодовые сеты. Все → памятные. Пустой whitelist ⇒ 0 circulating.
- Памятные (940): themes — Capt. James Cook центы (KM#419–423, **проверено как подлинные Cook Islands, не Congo bleed**: «Bust of Capt. James Cook», fauna), British monarchs (KM#1633 gold), Boris Pasternak (KM#1626), Ukraine Landmarks (KM#655), Hollywood Stars Marlene Dietrich (KM#1437), Five Continents / Biggest Silver Ounces of the World (KM#1506). Номиналы $1–$1000, серебро .999/.925, золото .999/.9999, палладий.
- Переводы: цент/цента/центов, доллар/доллара/долларов; металлы (Copper-Nickel → медно-никелевый сплав (мельхиор), Aluminum → алюминий, Brass → латунь, Nickel Plated Steel → никелированная сталь, **Palladium → палладий (проба)**, Bronze silver plated → бронза, покрытый серебром). Темы (series) — на английском по источнику.

**Парсинг/качество (`_r19_build_cookislands.py`, зонды `_probe_r19_s*.py`):**
- Годы: фильтр [2001, 2018] (диапазон Cook Islands 2001–2016); stray «1961» (bleed/юбилейная ссылка) отсекается фильтром.
- Артефакты: 2 чанка пропущено (KM#729/730 — interlocking «Martin Luther King» / «Barack Obama» серебро $5, «Note: Fits together with», **без таблицы дат** = cross-ref фрагмент).
- Дедупликация KM#: 0 коллизий.
- Mojibake: clean_mojibake (À→fl, ¿→fi); **0 артефактов À/¿** в файле.
- Валидация (`_probe_r19_s6.py`): 0 структурных проблем; **0 записей без года** (чище, чем NIUE); все 940 KM# найдены в секции (page-scoped); circulating-сет пуст; spot-check сверен с raw (Capt. Cook цент, British monarchs золото, Pasternak, Ukraine Landmarks, Marlene Dietrich, Five Continents).
- Остаточные пробелы: 2 артефакта пропущено (KM#729/730). Записей без года нет.

**Покрытие:** 6284/6970 (90%, 45 стран) → **+940 записей = 7224/7910 (91%), 46 стран**, integrity 0 (`_coverage.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=46 entries=7910 errors=0` (en-поля: nominal +940 → 7538, series +673 → 3651, metal +940 → 6685), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **7224/7910 = 91%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 18)

### ✅ Round 18: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **6284/6970 (90%)**, 45 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **NIUE** выбрана как крупнейшая несобранная секция после Australia (`_probe_r18_s1.py`). Границы проверены (`_probe_r18_s3.py`): NEW ZEALAND → стр. 977, NICARAGUA → стр. 978–979, **NIUE → стр. 980–1041** (печатные 979–1040, заголовок «NIUE 979»), NORWAY → стр. 1042+; 62 страниц без разрывов. Контаминация только на начале p980 — bleed предыдущей секции NIGERIA (KOBO/NAIRA/1000 FRANCS CFA) отсекается строгим denom-фильтром `^([\d/\.\-]+\s+)?(CENT|CENTS|DOLLAR|DOLLARS)\b` (Нигерия использует kobo/naira/francs, не cents/dollars); year-bleed артефакты «2012 CENTS» ×2 отсекаются year-prefix фильтром; пустые номиналы ×3 — фильтром. 1079 KM#-чанков после фильтра (80 дробных N/M DOLLAR + 999 обычных).

**`niue.json`** (1079: 4 оборотных + 1075 памятных), секция SCOWC NIUE (стр. 979–1040):
- Оборотные (4, ручная сверка после census `_probe_r18_s3.py`–`_probe_r18_s4.py`): KM#193 (5 центов, «Two whales», Copper Plated Bronze, 2009—2010), KM#194 (10 центов, «Coconut crab», Copper Plated Bronze), KM#195 (20 центов, «scuba divers and coral», Nickel Plated Bronze), KM#196 (50 центов, «Outrigger canoe», Nickel Plated Bronze). Ниуэ — преимущественно коллекционные выпуски; эти 4 базально-металлических десятичных цента с каталожными ценами circulation-grade (VF20–MS65, $0.50–3.00), незаявленными тиражами («—») и мультигодными строками дат = оборотные. **Правило классификации:** десятичный номинал (cent/dollar) + base metal + без Subject и без Series + мультигодные строки дат (≥2 лет).
- Памятные (1075): характерные для Ниуэ серебряные/золотые/дробные памятные — Olympics (KM#309–320 «ND Est. 2008», KM#606), Pokémon (KM#148–168, 2002), Hello Kitty (KM#379), Snoopy/Peanuts (KM#125/255), Bears (KM#380), Zodiac Kagaya Art (KM#594 Capricorn), Endangered Species (Siberian tiger KM#1270, Macaw KM#1291), Amber Route (KM#689 gold), Good Luck stork (KM#1272), William Shakespeare (KM#1282), Russian municipalities (KM#788 Belgorod), Year of the Rooster/Dog/Dragon (KM#268/297/742). Номиналы $1–$250, дробные 1/33–1/9 доллара (серебро .999: Sistine Chapel KM#462/463, DaVinci KM#526/527), золото 0.917/0.9999. **Дробные номиналы проверены как реальные** (`_probe_r18_s2.py`): 1/33 DOLLAR ×33 (Sistine Chapel), 1/24 ×24 (DaVinci), 1/14 ×14, 1/9 ×9 — подлинные ниуйские серебряные памятные, не артефакты.
- Переводы: цент/цента/центов, доллар/доллара/долларов; дробные «1/33 доллара», «1/24 доллара»; металлы (Copper Plated Bronze → бронза с медным покрытием, Nickel Plated Bronze → бронза с никелевым покрытием, Aluminum-Brass → алюминиевая латунь). Темы (series) — на английском по источнику.

**Парсинг/качество (`_r18_build_niue.py`, зонды `_probe_r18_s*.py`):**
- Годы: только из строк дат (после «Date Mintage»); фильтр [2001, 2018] (диапазон NIUE-данных 2001–2016).
- Артефакты: 0 чанков пропущено (после denom/year-фильтра нет чанков без строк дат И без Subject).
- Дедупликация KM#: 0 коллизий.
- Mojibake: clean_mojibake (À→fl, ¿→fi); **0 артефактов À/¿** в файле.
- Валидация (`_probe_r18_s5.py`): 0 структурных проблем (нет дублей, все catalog_numbers валидны, nominal/metal/nominal_en/metal_en непустые, series/series_en спарены); все 1079 KM# найдены в секции (page-scoped); circulating-сет = ровно {193,194,195,196}; spot-check сверен с raw (все 4 оборотных: whales 5c, crab 10c, divers 20c, canoe 50c; памятные: KM#606 Olympics 50c silver, KM#197 Aluminum-Brass $1, KM#855 egg silver, KM#1270 Siberian tiger, KM#594 Capricorn, KM#689 Amber Route gold).
- Остаточные пробелы: 16 памятных записей без года (1.5%): 12 Olympics «ND Est. 2008» (источник — No Date, год не заявлен на монете), KM#379/380 (Hello Kitty/Bears золото — таблица дат разделена многоколоночной вёрсткой на стр. 1037, год 2010 не извлекаем без рискованного column-merge), KM#1272/1291 (без даты). Все имеют series+metal+KM#. Тот же приемлемый паттерн, что 9 AU в раунде 17 / 5 GB в раунде 16.

**Покрытие:** 5205/5891 (88%, 44 стран) → **+1079 записей = 6284/6970 (90%), 45 стран**, integrity 0 (`_coverage.py`/`_coverage_all.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=45 entries=6970 errors=0` (en-поля: nominal +1079 → 6598, series +823 → 2978, metal +1079 → 5745), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **6284/6970 = 90%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 17)

### ✅ Round 17: 1 новая страна из SCOWC 2001-Date (text-layer, НЕ OCR) → **5205/5891 (88%)**, 44 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). **AUSTRALIA** выбрана как крупнейшая несобранная секция SCOWC (`_probe_r17_s1.py`: 167 секций, 34 собрано, 133 нет; AUSTRALIA — PDF стр. 56–147). Границы проверены (`_probe_r17_s3.py`): стр. 56–147 uniformly AUSTRALIA (54–55 = ASCENSION ISLAND, 148+ = AUSTRIA); контаминация только на краях — начало p56 (POUNDS/CROWNS из предыдущей секции) и конец p147 (GROSCHEN/SCHILLING → Austria) отсекаются строгим denom-фильтром `^([\d/\.\-]+\s+)?(CENT|CENTS|DOLLAR|DOLLARS)\b` (Австралия использует только cents/dollars). 1701 KM#-чанков после фильтра → 1695 записей.

**`australia.json`** (1695: 7 оборотных + 1688 памятных), секция SCOWC AUSTRALIA (стр. 55–146):
- Оборотные (7, ручная сверка после census `_probe_r17_s4.py`–`_probe_r17_s8.py`): KM#401 (5 центов, Echidna, Copper-Nickel, 2001—2015), KM#402 (10 центов, Lyrebird), KM#403 (20 центов, Duckbill Platypus), KM#404 (50 центов, герб с кенгуру и эму, 2004—2015), KM#694 (50 центов, Koala/Lorikeet/Wombat, 2001+2004), KM#489 ($1, Aluminum-Bronze, «Circle of 5 kangaroos», 2001—2015), KM#406 ($2, Aluminum-Bronze, Aboriginal elder, 2001—2015). **Правило классификации:** десятичный номинал (cent/dollar) + base metal + без Subject и без Series + мультигодные строки дат (≥2 лет); тиражи подтверждены (миллионы: KM#401 — 174 млн, KM#489 — 38.7 млн, KM#404 — 17.9 млн). Одиночные Aluminum-Bronze $1 (KM#1024–1027, 1168–1178, 1440–1448…) отсеяны — у них Series («Colored Oceans») или низкие тиражи/проф-знаки («P») → памятные. 1 и 2 цента (KM#767/768, Bronze 2006) — «Sets only», не оборотные.
- Памятные (1688): характерные для Австралии **50-центовые памятные** (Federation Centennial 1901–2001 KM#491.1/491.2, Coronation Anniversary KM#799, Commonwealth Games KM#769/770/1003, Year of the Snake KM#535, Military cemetery KM#746), золото/серебро $1–$30000 (Lunar series, Australian Fauna KM#955, bullion Kangaroo Road Sign KM#1958), тематические $2/$5/$10/$50/$100. Подозрительные номиналы проверены как реальные (`_probe_r17_s7.py`): 8 DOLLARS (золото, Chinese Mythological Character), 25/55/60 CENTS (серебряные памятные: Parliament House star, Postal Service 200th, London Olympics), 150/500/3000/30000/1000000 DOLLARS (золотой бульон/памятные) — все → памятные.
- Переводы: цент/цента/центов, доллар/доллара/долларов (плюрализация как фунт/фунта/фунтов); металлы (Aluminum-Bronze → алюминиевая бронза, Copper-Nickel → медно-никелевый сплав (мельхиор), Bi-Metallic → биметалл). Темы (series) — на английском по источнику; поле Series: использовано и для классификации, и как fallback темы.

**Парсинг/качество (`_r17_build_australia.py`, зонды `_probe_r17_s*.py`):**
- Годы: только из строк дат (после «Date Mintage»); фильтр [2001, 2018] (диапазон AU-данных 2001–2016). Пропуски годов у оборотных source-accurate (`_probe_r17_s10.py`): у KM#403 нет строки 2003 в SCOWC, у KM#489 нет 2002/2003 — не ошибка парсинга (regex variety `([A-Z]?\d+(?:\.\d+)?[a-z]?)` корректно отделяет KM#403 от KM#403a/b/c).
- Артефакты: 6 чанков пропущено (без строк дат и без Subject): KM#552, 599, 1004, 849, 1012, 878.
- Дедупликация KM#: 0 коллизий.
- Mojibake: clean_mojibake (À→fl, ¿→fi); **0 артефактов À/¿** в файле.
- Валидация (`_probe_r17_s11.py`): 0 структурных проблем (нет дублей, все catalog_numbers валидны, nominal/metal/nominal_en/metal_en непустые, series/series_en спарены); все 1695 KM# найдены в секции (page-scoped); circulating-сет = ровно {401,402,403,404,406,489,694}; spot-check сверен с raw (все 7 оборотных: Echidna 5c, Lyrebird 10c, Platypus 20c, coat-of-arms 50c, Koala 50c, 5-kangaroos $1, Aboriginal elder $2; памятные: KM#62a silver cent glider, KM#955 Australian Fauna gold, KM#853 FIFA World Cup gold).
- Остаточные пробелы: 9 памятных записей без года (0.5% — KM#491.1/491.2a, 1003, 534.1, 600.1, 725, 1009, 1428, 623.2; таблицы дат не извлекаемы из текстового слоя; есть series+metal+KM#). Тот же приемлемый паттерн, что 5 GB в раунде 16.

**Покрытие:** 3510/4196 (83%, 43 стран) → **+1695 записей = 5205/5891 (88%), 44 стран**, integrity 0 (`_coverage.py`/`_coverage_all.py`). russia/sssr 100%, usa 95%. Крупнейшие остаточные пробелы: ukraine 300, canada 72, belgium 30.

**xaml-smoke:** `ReferenceWindow OK countries=44 entries=5891 errors=0` (en-поля: nominal +1695 → 5519, series +1088 → 2155, metal +1695 → 4666), exit=0. Новый файл скопирован в bin-копии справочников (`src/.../bin/.../win-x64/Resources/references` и `tools/xaml-smoke/bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируется автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **5205/5891 = 88%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 16)

### ✅ Round 16: 2 новые страны из SCOWC 2001-Date (text-layer, НЕ OCR) → **3510/4196 (83%)**, 43 стран, integrity 0

**Источник:** локальный текстовый дамп `scowc_2001_p.txt` (Standard Catalog of World Coins 2001-Date, 13th ed., Krause, 2019 — встроенный текстовый слой PDF, НЕ ocrpdf; по директиве пользователя OCR-данные не используются). Оценка всех 150 секций SCOWC (`_probe_r16_s1.py`): крупнейшие новые секции — AUSTRALIA (1728), NIUE (1089), KOREA-NORTH (1046), COOK ISLANDS (983), CHAD (795), GIBRALTAR (725), ISLE OF MAN (698), GREAT BRITAIN (592). Для раунда 16 выбраны **GREAT BRITAIN** и **KAZAKHSTAN** (постсоветский фокус каталога + наличие оборотных монет). CZECH/HUNGARY/ROMANIA/SERBIA оценены (`_probe_r16_s2.py`) — памятные-доминированные или контаминация границ (RIYALS/RUPEES) → отложены.

**`greatbritain.json`** (573: 20 оборотных + 553 памятных), секция SCOWC GREAT BRITAIN (стр. 627–656):
- Оборотные (20): десятичные разменные пенни–50 пенни (KM#987–991 серия 2001–2008 с национальными реверсами, KM#1107–1112 Royal Arms 2008–2014, KM#1109d/1110d никелированная сталь 2011–2014, KM#1333–1339 mature bust 2015). Тиражи подтверждены (пенни KM#1107 — 507 млн.).
- Памятные (553): фунты (мостовая серия KM#1048–1074, городские гербы, цветы, Royal Arms щит), золотые суверены (KM#1001/1002 и др., St. George), золотые/серебряные памятные (2/5/10/100/1000 фунтов). **Классификация:** circulating = только десятичные разменные (base metal + без Subject + строки дат); все фунты/суверены → памятные (у Великобритании не было regular circulating £1 в 2001–2015 — биметаллический £1 появился в 2017; фунты этого периода — спецвыпуски).
- Переводы: пенни/пенни (несклоняемо), фунт/фунта/фунтов, соверен/1⁄2 соверена; металлы (Copper Plated Steel → сталь с медным покрытием, Nickel-Brass → никелевая латунь и др.). Темы (series) — на английском по источнику.

**`kazakhstan.json`** (307: 7 оборотных + 300 памятных), секция SCOWC KAZAKHSTAN (стр. 779–794):
- Оборотные (7, консервативный whitelist после ручной сверки): KM#23 (1 тенге), KM#64 (2), KM#24 (5), KM#25 (10), KM#26 (20), KM#27 (50), KM#39 (100 биметалл) — генерические дизайны «National emblem/Value», мультигодные строки дат, незаявленные тиражи («—»). Остальные 39 базально-металлических чанков без Subject — тематические памятные (Kasteev, космос/Спутник, орденские знаки, animals) → в памятные (консервативно).
- Памятные (300): серебро/золото/биметалл тенге с темами (Олимпиада, Спутник, азиатские зимние игры, fauna, ордена). Тенге несклоняемо; Copper-Nickel-Zinc → медно-никель-цинковый сплав.

**Парсинг/качество (`_r16_build.py`, зонды `_probe_r16_s*.py`):**
- Годы: только из строк дат (после «Date Mintage»); findall для range-строк («1986-2006» → 2006, «1957-2007» → 2007); фильтр [2001, 2018] отсекает bleed-артефакты («DECIMAL COINAGE 1971-1981» у GB KM#902a). ND(YYYY)-парсинг восстанавливает undated-монеты (GB KM#1035/1035a/b «ND(2002)», KZ KM#41 «ND(2002)»).
- Артефакты: чанки без строк дат и без Subject пропускаются (GB KM#1122 «Obv: Head right. Obverse of» — обрезанный cross-ref; KM#1107a/1341b — обрезка на границе страницы).
- Дедупликация KM#: коллизии в исходном тексте (GB KM#1266 = 20 PENCE серебро + 100 POUNDS золото; KZ KM#245 = 100 TENGE золото + 5000 TENGE серебро) → оставлена первая, гарантия уникальности ключа.
- Лигатурные артефакты текстового слоя SCOWC (`À` = лигатура «fl», `¿` = лигатура «fi» + паразитный пробел после): чистятся `clean_mojibake` в билдере GB/KZ («À ag»→flag, «À ight»→flight, «Musta¿ n»→Mustafin). Таргет-правка «Moufflon»→«Mouflon» (KZ Red List «Ustyurt's mouflon» — удвоенная «f» page-артефакт; корректно с одной «f»; общий rule À→fl дал бы «Moufflon», но «RafÀ esia»→Rafflesia легитимно держит «f», поэтому только целевая правка). Те же артефакты хирургически очищены raw-заменой (форматирование сохранено) в committed `belarus.json` (King¿ sher→Kingfisher ×2, Bull¿ nch→Bullfinch ×4, ButterÀ ies→Butterflies ×2) и `moldova.json` (Ef¿ gy→Effigy ×4); итог — **0 артефактов À/¿ во всех 43 файлах**, все парсятся (`_probe_r16_s15.py`).
- Валидация (`_probe_r16_s9.py`): 0 структурных проблем (нет дублей, все catalog_numbers валидны, nominal/metal непустые); все KM# найдены в секции страны (page-scoped); год-диапазоны чистые (GB 2001–2015, KZ 2001–2018); spot-check сверен с raw (GB KM#898 silver penny, KM#1051b Menai Bridge gold, KM#1309 Churchill 1000 фунтов; KZ KM#40, KM#116 Olympics, KM#62 tiger, KM#218 solar system).
- Остаточные пробелы: 5 GB памятных без года (KM#1073a/1052/1055/1056a/1056b — обрезка таблицы дат на границе страницы; есть series+metal+KM#). Тиражи KZ оборотных в источнике не заявлены.

**Покрытие:** 2630/3316 (79%, 41 стран) → **+880 записей = 3510/4196 (83%), 43 стран**, integrity 0 (`_coverage.py`). russia/sssr 100%, usa 95%.

**xaml-smoke:** `ReferenceWindow OK countries=43 entries=4196 errors=0` (en-поля: nominal +880 → 3824, series +509 → 1067, metal +880 → 2971). Reference-pick flow работает (выбор «Dirham» → год 2005 установлен). Прогон завершается на find-similar («no similar candidates») — известный артефакт harness/UI-flow (раунд 13), не связан с reference-данными. Новые файлы скопированы в bin-копию справочников (`src/.../bin/.../Resources/references`, gitignored) для проверки загрузки; при реальной сборке копируются автоматически (`ReferenceCatalogService` сканирует обе папки, хардкод-списка стран нет).

### App-валидация / Crawler
- `_coverage.py`: **3510/4196 = 83%**, integrity issues: 0 (все JSON парсятся; numista отсутствует).
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался. OCR-данные НЕ использовались.

## Completed This Round (round 15)

### ✅ Round 15: окончательный анализ Украины + 2 новые страны из SCOWC → **2630/3316 (79%)**, 41 стран, integrity 0

**Украина — окончательный вердикт (document-only, без изменений данных):** перекрёстный анализ всех 300 пробелов `ukraine.json` против секции SCOWC UKRAINE (560 записей, стр. 1406–1437) с исправленным кириллическим/латинским парсингом номиналов («гривен» ≠ «гривн»; SCOWC HRYVEN/HRYVNI/HRYVNIA) и фильтрацией по металлу (нейзильбер/биметалл/серебро/золото ↔ SCOWC metal): **0 уникальных кандидатов**. Каждый пробел либо неоднозначен (много типов SCOWC на год+номинал: 2004 «2 гривны» → 16 типов, 2005 → 17, 2006 → 19…), либо за пределами покрытия SCOWC (оборотные монеты образца 2018 г. 2018–2024, памятные 2016–2022 — секция UKRAINE в издании заканчивается ~2015). НБУ «КМ.x.y» ≠ Krause KM#, темы в записях нет (`series='Інші монети'`) → неразрешимо по локальным источникам. Зонды `_probe_r15_s12.py`–`_probe_r15_s16.py` (выводы `r15_s*.txt` локально по .gitignore).

**2 новые страны из SCOWC 2001-Date (text-layer дамп `scowc_2001_p.txt`, НЕ OCR — по директиве пользователя «данные ocr пока не используй»):**
- **`belarus.json`** (570 памятных, 0 оборотных): секция BELARUS SCOWC (стр. 167–195) содержит только памятные монеты — оборотные типы в данном издании каталога отсутствуют (проверено: ноль тиражей ≥100 000 на стр. 168–196; все 570 чанков с темами/малыми тиражами 2–5 тыс. либо драгоценными металлами). Номиналы/металлы/issuer переведены на русский (рубль/рубля/рублей, мельхиор/серебро/золото); темы (`series`) — на английском по источнику, перевод ru задокументирован как отдельная задача в `unstructured_notes`. Артефакт KM#472 (чанк «проглотил» интро Бельгии после последнего монета секции) исправлен извлечением годов только из строк дат → 2014 ✓.
- **`moldova.json`** (5 оборотных + 59 памятных): секция MOLDOVA SCOWC (стр. 925–928). Оборотные: KM#1 BAN, KM#2 5 BANI, KM#3 25 BANI, KM#7 10 BANI (aluminum), KM#10 50 BANI (brass clad steel). Памятные: lei серебро/золото с темами. Никелевые 10 LEI (KM#25 «Wine Holiday» 2003, KM#29 «European Women's Chess Championship» 2005) — памятные с темами, не оборотные (классификация проверена).
- Билдер `_r15_build_new.py` (парсинг KM#-чанков + переводы номиналов/металлов + классификация circulating/commemorative + guards + post-write re-parse). Валидация `_probe_r15_s25.py`/`_probe_r15_s26.py`: 0 структурных проблем; все KM# найдены в секции страны (page-scoped, не глобально — одноимённые KM# других стран отсечены); spot-check сверен с raw-текстом (Belarus: KM#110 «900th Anniversary of Euphrasinta» 2001 Copper-Nickel ✓, KM#359 «Cycling» 2006 0.925 Silver ✓, KM#472 «Life of the Saints» 2014 0.999 Gold ✓; Moldova: KM#1/2/3/7/10 баны ✓, KM#12 «European wildcat» 2001 серебро ✓, KM#55 «Maria Cebotari» 2010 ✓, KM#70 «Stefan Cel Mare» 2012 золото ✓).
- Покрытие: 1996/2682 (74%, 39 стран) → **+634 записей = 2630/3316 (79%), 41 стран**, integrity 0.
- xaml-smoke: `ReferenceWindow OK countries=41 entries=3316 errors=0` (en-поля: nominal +634 → 2944, series +510 → 558, metal +634 → 2091). Новые файлы скопированы в bin-копию справочников (`src/.../bin/.../Resources/references`, gitignored) для проверки загрузки в приложении; при реальной сборке `Resources/references/*.json` копируются в output автоматически, хардкод-списка стран отсутствует (`ReferenceCatalogService` сканирует обе папки).

### App-валидация
- `_coverage.py`: **2630/3316 = 79%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). russia/sssr 100%, usa 95%. Unfilled 686 (без изменений — новые страны добавлены отдельно).
- xaml-smoke: `ReferenceWindow OK countries=41 entries=3316 errors=0` — справочник загружается в приложении чисто с новыми странами. Прогон завершается SMOKE-FAIL на шаге find-similar («no similar candidates») — известный артефакт harness/UI-flow (задокументировано в раунде 13), не связан с reference-данными.

### Crawler / OCR
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался.
- OCR-данные НЕ использовались (по директиве пользователя «до отдельного задания»); новые страны построены из text-layer дампа SCOWC (`scowc_2001_p.txt`, встроенный текстовый слой PDF, не ocrpdf).

## Completed This Round (round 14)

### ✅ Round 14: census + восстановление упущенных извлечениями записей из raw-текста → **1996/2682 (74%)**, integrity 0
Census всех справочников (`_probe_r14_census.py` → `r14_census.txt`): **692 пробелов** на старте раунда (ukraine 300, canada 72, belgium 30, andorra 26, greece 19, luxembourg 18, finland 18, sanmarino 16, vatican 15, germany 15, malta 13, estonia 12, france 12, slovenia 12, italy 11, slovakia 11, poland 10, lithuania 7, portugal 7, monaco 7, croatia 8, latvia 5, abkhazia 5, armenia 6, albania 4, afghanistan 3, cyprus 3, spain 8, usa 12, ireland 1, austria 1, netherlands 1, argentina 2 + микро-династии). Карта летних границ разделов SCOWC (`r14_s1.txt`): ITALY 1946..2017, FRANCE 2001..2016, FINLAND 2001..2016, GREECE 2002..2016, IRELAND 2002..2017, CYPRUS 2001..2017, BELGIUM 2001..2016, MALTA 2001..2015, NETHERLANDS 2001..2016, AUSTRIA 2001..2018, LUXEMBOURG 2002..2014, SLOVAKIA 2001..2014, PORTUGAL 1998..2017, MONACO 2001..2014, ANDORRA 1999..2016, SPAIN 1949..2015; GERMANY в scowc_2001_p.json = 0 записей. Зонды `_probe_r14_s1.py`–`_probe_r14_s11.py`, скрипты `_r14_fills.py`/`_r14_fills2.py` (выводы `r14*.txt` остаются локально по .gitignore). Покрытие: 1990 (раунд 13) → +6 филлов = **1996/2682 = 74%**, unfilled 686.

**Филлы (+6):**
- **Netherlands [2]** «500 лет издания книги „Похвала глупости“ Эразма Роттердамского» 2011 → **KM# 303**: SCOWC raw KM#303 = 2 EURO 2011, Obv «Beatrix at left, Erasmus writing at right», тираж 4,003,000; 2euros.org UNC-тираж 3,983,000 (= note рефа EXACT) + 20,000 = 4,003,000 SCOWC ✓; zwei-euro.com: выпущена 24.01.2011 «500 Years of Laus Stultitiae»; eurocoinscatalog.com: «catalogued as KM#303». En-твина у записи нет — заполнена только ru-запись. NL теперь 0 пробелов.
- **Luxembourg [0]/[1]/[2]** разменные 1/2/5 центов → **KM# 75 / KM# 76 / KM# 77**: восстановление артефакта извлечения — JSON пропустил стр. 875 (начало секции LU); raw-текст содержит KM#75 EURO CENT / KM#76 2 EURO CENT / KM#77 5 EURO CENT, Copper Plated Steel (= metal рефа EXACT), строки дат 2002–2014 (KM#75/76) и 2002–2013+ (KM#77, обрыв на колонтитуле страницы); таблицы наборов MS8 (2002)–MS24 (2011) и PS2 (2002)–PS12 (2011) последовательно включают KM#75-77 как разменные монеты; единственные центовые типы в секции LU.
- **Malta [4]** €0,20 → **KM# 129**: SCOWC raw «KM# 129 20 EURO CENT, 5.75 g., Brass, 22.25 mm», первый год 2008; единственный 20-центовый тип в секции MT; последовательность KM#128 (10c) → 129 → KM#130 (50c) совпадает с закоммиченными соседями.
- **Latvia [2]** €0,05 → **KM# 152**: SCOWC raw «KM# 152 5 EURO CENT, 3.92 g., Copper Plated Steel, 21.25 mm», Obv: National shield + three stars (та же серия дизайна, что закоммиченные KM#150/151), дата 2014; единственный 5-центовый тип в секции LV; последовательность 150-151-152-153.

**Разрешено/задокументировано (без изменений данных):**
- **AT [0]** «50 лет Декларации о независимости Австрии» 2015 — фантом: единственный €2 AT 2015 в SCOWC = KM#3247 «30th Anniversary - European Union Flag» → совпадений нет.
- **LU [28]** «50 лет восшествия на престол Жана» 2014 — монета реальна (EUR-Lex; 2euros.org; euro-coins.tv: тираж 500,000+10,000 Coincards+2,000 Proof; zwei-euro.com: LU-14, выпущена 06.11.2014), но в секции LU SCOWC нет €2 с темой Жана («Jean» = только KM#116 2011 lieutenant-représentant, тираж 707,500 ≈ note закоммиченного [9]; «Ascension» = 0 hits); 2014 = только KM#129 «175th Anniversary» (подтверждено золотой KM#132 «State of Luxembourg, 175th Anniversary, dates 1839/2014»). Claim eurocoinscatalog «KM#93» противоречит SCOWC (KM#93 = circulating-тип серии 2007+); KM#134 для LU не существует нигде в книге. Запись уже очищена в раунде 12 — остаётся пустой (document-only).
- **Andorra**: SCOWC содержит ноль €2 памятных для AD (только KM#520-527 разменные 2014; keyword-sweep «Commemorative/Council/Anthem/Gotten/Ski/Ibero» ≈ 0 хитов). Реальные €2 AD подтверждены официально (ECB: «100 years of the anthem of Andorra» 2017 и др.) → реальны, но нет локального номера Krause → заблокировано. also andorra.json [c:8]–[c:13] с series=':' (годы 2019–2024) — кандидаты на очистку.
- **FR** пробелы (UEFA-Euro-2016, Fête-de-la-Fédération-2015, World-AIDS-Day-2014): SCOWC FR 2014–2016 €2 = KM#2174 D-Day 2014, KM#2192 EU-flag 2015, KM#2227/2256 2015, KM#2281 Mitterrand 2016 — ни один не совпадает; UEFA EURO 2016 существует только как серебро/золото (KM#2290/2291/2330/2351); «AIDS»/«Fédération»/«225th» = 0 hits → document-only.
- **FI** пробелы: «European Flag»/«EU flag»/«30th Anniversary» = 0 hits в секции FI; 2015 €2 = KM#230 Gallen-Kallela + KM#233 Sibelius (web: тиражи по 1,000,000 — euronumi/monnaies-euros) → флаг ЕС 2015 для FI = фантом; Лейно/фон Врайта 2016 отсутствуют в SCOWC → document-only.
- **IT** «Тит Ливий» 2017: единственный €2 IT 2017 в SCOWC = KM#411 → фантом-кандидат (согласуется с раундами 8/12).
- **MT [2]/[6]**: очистка раунда 12 подтверждена зондом s8 — единственный €2 MT 2015 = KM#167 «Constitution History» (тираж не указан); ни «30 лет флагу ЕС» (300,000), ни «Первый полёт из Мальты» (325,000) не совпадают → остаются пустыми.
- **AF [0]/[1]/[2]** ('1/2/5 afghan', Commons-записи без года/металла): уникальные 1/2/5 афгани по всей книге = KM#1044/1045/1046 (SH1383/2004, SH1384/2005, республиканская десятичная чеканка); но локальное покрытие SCOWC Afghanistan частичное (всего 6 монет на стр. 16; монархическая эпоха отсутствует), а закоммиченные AF[3]/[4] (1980/1981) цитируют KM#997/KM#1002, которые не резолвятся в афганские записи нигде в книге → неоднозначность эпохи (республика 2004–05 vs монархия) → пропуск, document-only.
- **AL** пробелы: «qindar» = 0 hits по всей книге; «10 lekë» 2009 vs SCOWC KM#93/94 10 LEKE датированы 2005 (темы «85th Anniversary Tirana as capital»/«Culture»); «20 lekë» 2012 vs KM#87 20 LEKE датирован 2002 → несовпадение годов → пропуск, document-only.
- **AM** «5 dram» 1994/1998 + «75 dram» 2020: таких номиналов нет в секции SCOWC ARMENIA (146 записей, минимальный номинал 50 DRAM) → мусорные кандидаты для фазы очистки.
- **AR** памятные «Sesquicentenario de la Independencia» 1966 / «Centenario de la Asunción» 1968: в секции SCOWC ARGENTINA (стр. 40–43) нет монет 1960-х (самая ранняя строка дат 1982) → фантом-кандидаты.
- **HR** circulating 8 пробелов: вступление в евро 2023–2024; SCOWC CROATIA (стр. 452–455, печать 6/2018) содержит только kuna/lipi → заблокировано, document-only.
- **NL en-твины** («Change of Throne» 2014 → 'KM# 351; KM# 356'; «EU flag» 2015 → 'KM# 351; KM# 357'): EUR-Lex C2014/252/03 подтверждает, что нидерландский €2 2014 = «official farewell to the former Queen Beatrix», а координированная программа флага ЕС — 2015; SCOWC KM#356 subject «30 years of European flag» 2014 тираж 5,000,000 vs numisview/Wikipedia 2015 EU-flag тираж 1,000,000 — противоречие; закоммиченные записи не изменены (консервативно), задокументировано для фазы очистки.
- **Политика web-источников**: two-euro.com/zwei-euro.com/eurocoinscatalog подтверждают существование/тему/тираж, но НЕ дают верифицируемых номеров Krause (собственная схема «LU-14», «NL-11») → document-only для SM/VAT/SI/EE/LT/CY/IE[5]/GR 2017+ и всех пробелов за границами покрытия SCOWC (SK 2015–2022, PT 2018–2021, MC 2015–2021, ES 2017–2021, DE 2019–2026, USA 2021–2023) сохраняется.

**Открытия об артефактах извлечения (важно для будущих раундов):**
- Границы стран в JSON-извлечении ненадёжны: страницы LU [876–879] включают монеты MACAU; страницы ALBANIA {16,17} включают конец афганской секции (KM#1043–1048 не извлечены как записи — ключа страны 'AFGHANISTAN' в JSON вообще нет); страницы ARGENTINA [40–43] содержат kwanzas (Angola) и dram-записи; стр. 875 (начало секции LU) полностью пропущена из JSON, но присутствует в raw-тексте. Верификация всегда по raw-тексту с ручными границами секций.
- Раздел SCOWC Afghanistan в локальном excerpt = 6 монет (KM#1043–1048, стр. 16) — монархическая чеканка отсутствует; KM#997/KM#1002 по всей книге принадлежат другим странам (Австралия/Канада/Египет/Великобритания/Корея/Россия).

### App-валидация
- `_coverage.py`: **1996/2682 = 74%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). russia/sssr 100%, usa 95%. Unfilled 686 (было 692 на старте раунда).
- xaml-smoke: `ReferenceWindow OK countries=39 entries=2682 errors=0` — справочник загружается в приложении чисто. Прогон завершается SMOKE-FAIL на шаге find-similar («no similar candidates» + карточка закрыта посреди теста) — проблема harness/UI-flow, не связанная с reference-данными (задокументировано в раунде 13).

### Crawler / OCR
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался.

## Completed This Round (round 13)

### ✅ Round 13: систематический обзорный скан + верификация по raw-тексту SCOWC → **1990/2682 (74%)**, integrity 0
28 правок в 6 файлах (git diff = ровно 28 строк, без форматированного шума; indent определён авто и round-trip-проверен: IE/MC/CY/NL/AT = 1 пробел, BE = 2 пробела). Зонды `_probe_r13.py`–`_probe_r13n.py`, скрипты `_r13_ireland.py`, `_r13_fills.py`, `_r13_belgium.py`, `_r13_at3.py` (выводы `r13*.txt` остаются локально по .gitignore). Покрытие: 1969 (раунд 12) → +23 филла = 1992 → −2 очистки = **1990/2682 = 74%**.

**Филлы (+23):**
- **Ireland +5** (`_r13_ireland.py`; все сверены с raw `Subject:` SCOWC + тиражами): [0] «Римский договор» 2007 → KM# 53 («50th Anniversary Treaty of Rome», тираж 4,605,112 EXACT); [1] «EMU 10 лет» 2009 → KM# 62 (тема/год уникальны в разделе; расхождение тиража задокументировано); [2] «10 лет наличному обращению евро» 2012 → KM# 71 («Euro Coinage, 10th Anniversary», 3,000,000 EXACT); [3] «30 лет флагу Европы» 2015 → KM# 84 (web-верификация из не-Numista источников: KM#84 + тираж 1,000,000 EXACT; Subject в SCOWC = опечатка Krause); [4] «Пасхальное восстание» 2016 → KM# 88 («100th Anniversary - Easter Rising», 4,555,000 ≈ 4.5M rounded).
- **Monaco +4**: [0]→KM# 186, [1]→KM# 196, [2]→KM# 199 (тираж 100,000 EXACT), [3]→KM# 200.
- **Cyprus +3**: [0]→KM# 89, [1]→KM# 97 (1,000,000 EXACT), [2]→KM# 102 (сумма тиражей 336K+6K+8K = 350,000 EXACT).
- **Netherlands +5**: [0]→KM# 273 (6,333,000 EXACT), [1]→KM# 282 (5,300,000 EXACT), [3]→KM# 315, [4]→KM# 332 (твин закоммиченного [9]), [5]→KM# 324a (твин закоммиченного [6]).
- **Austria +6**: [1]→KM# 3150 («50th Anniversary - Treaty of Rome», 8,905,000 EXACT); [2]→KM# 3175 («10th Anniversary - European Monetary Union», 4,910,000 EXACT); [3] «10 лет наличному обращению евро» 2012 → KM# 3205 (Subject SCOWC «Euro Coinage, 10th Anniversary» EXACT + позиция между KM#3175/2009 и KM#3247/2015; `dates=[]` — артефакт извлечения: таблица Date/Mintage утрачена из-за интерливинга колонтитулов PDF, повторный зонд `_probe_r13n.py` подтвердил Subject «Euro symbol on globe»; тираж 11,300,000 из DB локально не сверяем (таблица утрачена) — two-euro.com подтверждает существование монеты); [4]→KM# 3247 («30th Anniversary - European Union Flag», 2,500,000 = note закоммиченного [9] EXACT); [5]→KM# 3248; [6]→KM# 3275.

**Исправления годов (Austria, 2):** [5] years 2015→**2016**, [6] 2017→**2018** — ru-годы были неверны; raw-текст SCOWC «2016 16,000,000» (KM#3248 «200th Anniversary - National Bank of Austria») и «2018» (KM#3275 «100th Anniversary - Founding of Austrian Republic») + закоммиченные en-твины [7]/[8] доказывают 2016/2018.

**Очистка Belgium (`_r13_belgium.py`; −2 филла + 1 переназначение):**
- [12]/[29] «150 лет Бельгийскому красному кресту» (ru/en-твины) 'KM# 338'→'' — **загрязнение подтверждено**: SCOWC KM#338 = regular circulating монета (бюст Филиппа, без Subject, тираж 97,000; zwei-euro.com lists её как отдельный circulation-выпуск 2014); Красный Крест €2 2014 реален (EC OJ 2014/C 262/02; выпущена 18.09.2014; тираж 287,500 = note DB в [29] EXACT; дизайн — крест с «150» по EC OJ + 2euros.org), но в SCOWC **отсутствует** (единственное упоминание — медали 2004 MS23.1/MS23.2 на p203) → верифицируемого номера Krause для темы нет → очистка.
- [30] en «200th anniversary of Louis Braille's birth» KM# 282→**KM# 288**: строка цитировала EMU-реф (SCOWC KM#282 = «EMU, 10th Anniversary»); верный номер = KM# 288 («Louis Braille, 200th Anniversary of Birth», raw-текст SCOWC; ru-твин [5] уже имеет KM# 288).

**Подозрения BE [0]/[1] разрешены — KEEP (evidence `_probe_r13k.py` + zwei-euro.com):**
- [1] «Атомиум» 2006 → KM# 241: raw-текст SCOWC KM#241 Obv = «Atomic model» (= дизайн Атомума), тираж 4,977,000 (two-euro.com: 5,023,000) — реф верен; извлечение SCOWC просто не пометило монету как commemorative (нет строки Subject → записана как regular €2).
- [0] «Экономический союз Бельгии и Люксембурга» 2005 → KM# 240: raw-текст SCOWC Obv = «Albert II of Belgium and Henri of Luxembourg» (две королевские головы — дизайн совпадает со страницей two-euro.com «Economic Union with Luxembourg», тиражи 6,023,000 vs SCOWC 5,977,000); строка Subject у SCOWC гласит «Schengen Agreement» — **расхождение тематической метки** (Krause vs two-euro/DB), но номер рефа остаётся валидным: реальная €2 2005 г., тот же дизайн/год. Консервативно — не изменено, задокументировано.
- BE [2]–[11]: все Subject совпадают с SCOWC (верифицировано OK).

**Открытие об артефактах извлечения (важно для будущих раундов):** в SCOWC JSON **880** памятных записей с `dates=[]` по всем странам — извлечение PDF-таблиц теряет строки Date/Mintage, когда колонтитулы страницы интерливингуются с текстом записи (примеры: AT KM#3205, NL KM#324/KM#245/246). Верификация таких записей опирается на Subject + позицию номера внутри раздела; cross-check тиража недоступен.

**Фантомы/блоки подтверждены (документировано только — НЕ изменено):**
- **BE [13]–[16]** (флаг ЕС 2015, «European Year for Development» 2015, Child Focus 2016, Рио-2016): темы реальны по zwei-euro.com, но SCOWC опускает все бельгийские €2 2015–2016 (раздел BELGIUM заканчивается p203, p204=BENIN; zero hits «Year for Development»/«Child Focus»; 2015 = только KM#347 2½ EURO Waterloo + серебро/золото, 2016 = KM#358–361 серебро/золото incl. KM#360 Рио 10 EURO тираж 10,000) → верифицируемого номера Krause нет. **Молчание SCOWC ≠ доказательство отсутствия для BE** — tiebreakers two-euro.com/2euros.org/EUR-Lex.
- **FI [18]–[21]**: флаг ЕС 2015 (SCOWC FI 2015 €2 = только KM#230 Gallen-Kallela, заполнен как #17 + KM#233 Sibelius, #16); Лейно/фон Врайта 2016 (SCOWC 2016 = спортивная серия KM#238/243–246 5 EURO + Fazer/Cygnaeus KM#231/232 20 EURO — таких тем нет); 2017 (памятных FI в SCOWC вообще нет) → фантомы, оставлены пустыми.
- **MT [0]** («самоуправление 1921»): цитируемый KM#155 = золотой picciolo Жана де ла Валетта — фантом; **[2]** флаг ЕС 2015 заблокирован (SCOWC KM#167 2015 Subject = «Constitution History»).
- **USA (остаток 12)**: SCOWC UNITED STATES max date 2017W, zero записей ≥2019 → все пробелы = женские кварталы 2021–2023 + агрегат National Park «2014—2021» — заблокировано (источника нет).

### App-валидация
- `_coverage.py`: **1990/2682 = 74%**, integrity issues: 0 (все JSON парсятся; numista отсутствует). russia/sssr 100%, usa 95%.
- xaml-smoke: `ReferenceWindow OK countries=39 entries=2682 errors=0` — справочник загружается в приложении чисто. Прогон завершается SMOKE-FAIL на шаге find-similar (InvalidOperationException Visibility окна после «no similar candidates» + карточка закрыта посреди теста) — проблема harness/UI-flow, не связанная с reference-данными (backend live, краулер параллельно пишет в catalog.db).

### Crawler / OCR
- Commons crawler: единственный инстанс работает (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); проверка tasklist — python-процессы активны; второй инстанс не запускался.

## Completed This Round (round 12)

### ✅ Round 12: тематическая верификация по raw-тексту SCOWC + очистка загрязнений → **1969/2682 (73%)**, integrity 0
Раунд 11 исчерпывающе подтвердил ноль филлов из локальных источников → раунд 12 = систематический аудит/очистка загрязнённых авто-филов. **Метод:** в SCOWC JSON НЕТ поля темы, поэтому соответствие KM#→тема устанавливается по описаниям `Subject:` в raw-тексте `scowc_2001_p.txt` (маркеры страниц `===== PAGE n =====`); рефы нормализуются удалением пробелов (SCOWC `KM#1043` vs reference `KM# 1043`); межстрановые коллизии рефов = норма (разные нацкаталоги) — важны только совпадения в пределах одной страны. Зонды `_probe_r12.py`–`_probe_r12f.py` + `_r12_cleanup.py` (выводы `r12_out.txt`, `r12b–f_out.txt`, `r12_coverage.txt` — остаются локально по .gitignore).

**Ключевое открытие — тема «30 лет флагу ЕС» НЕ ограничена Germany/Portugal (как утверждал раунд 11):** raw-текст подтверждает реальные €2 с флагом ЕС: **France KM#2192** (2015 «30th Anniversary - European Flag»), **Latvia KM#172** (2015 «30 Years - European Unity Flag»), **Portugal KM#863** (2015), **Germany KM#339** (раунд 11). Фантомы (нет записи SCOWC для страны) = Belgium, Finland, Malta, Lithuania — ошибочная атрибуция базы OpenNumismat std_comm_ememorative_eu.db. Netherlands KM#356 (2014) имеет subject «30 years of European flag», но дизайн противоречит (две королевские головы) — см. пропуски.

**Применённые правки (21 в 8 файлах; `_r12_cleanup.py --apply`; round-trip байт-идентичен для каждого файла — отступ определён авто: FR/IT/SK/LU = 2 пробела, MT/LV/LT/NL = 1 пробел; git diff = ровно 21 строка, без форматированного шума):**

Переназначения на верифицированно-верный номер SCOWC (11):
- **FR**: #16 «50 лет Франко-германскому союзу» (en) KM#2102→**KM#2094** (расхождение ru/en-пары: #7 ru = KM#2094 «French-German Friendship 50th»; KM#2102 = Coubertin → #8/#10); #21 «Europe building peace and security since 1945» дамп 'KM#2192; KM#2227; KM#2256'→**KM#2256** («70 Years of Peace in Europe», 1945+70=2015, реверс-голубь; KM#2192 = флаг ЕС → #15, KM#2227 = портрет Республики).
- **IT**: #31 Plautus KM#393→**KM#392** (raw: KM#392 «Death of Titus Maccius Plautus», KM#393 «Donatello» → #18/#35).
- **SK**: #16 «Day of fight for freedom and democracy» KM#103→**KM#107** (raw: KM#107 «Freedom, 17 November 1989, 20th Anniversary», реверс — звон свободы; KM#103 = EMU → #1/#18).
- **MT**: #16 «10 лет Экономическому и валютному союзу» 'KM#132; KM#134'→**KM#134** (raw: KM#134 «E.M.U., 10th Anniversary»; KM#132 = circulating-тип); #17 «10 лет евро» 'KM#132; KM#139; KM#145'→**KM#139** (raw: KM#139 «Euro Coinage, 10th Anniversary»; KM#145 = Majority representation → #8).
- **LV**: #2 флаг ЕС 'KM#171; KM#172; KM#173'→**KM#172** («30 Years - European Unity Flag»); #3 Black Stork →**KM#171** («Stork»); #8 сельское хозяйство 'KM#175; KM#176'→**KM#175** («Latvian Farming and Countryside»; KM#176 = Vidzeme → #11).
- **NL**: #6 Kingdom-200 'KM#272; KM#324a; KM#332'→**KM#324a** («Kingdom, 200th Anniversary»; KM#272 = circulating-тип, KM#332 = Abdication → #9); #9 Change-of-Throne-Announcement 'KM#272; KM#324a; KM#332'→**KM#332** («Abdication of Queen Beatrix», 2013).

Очистка фантомов/ошибочной атрибуции (10; цитируемые номера принадлежат другим реальным монетам, для темы нет записи SCOWC):
- **FR**: #11 UEFA Euro 2016 (цитировал KM#2281 = Mitterrand → #22); #12 Fête de la Fédération 2015 (KM#2192 = флаг ЕС → #15); #28 World AIDS Day 2014 (KM#1414 = circulating-тип, KM#2174 = D-Day → #18).
- **IT**: #41 Titus Livius 2017 (KM#411 = San Marco; раунд 8 уже установил «no Livius €2 in raw text»).
- **MT**: #2 флаг ЕС 2015 (KM#167 = «Constitution History»); #6 First flight from Malta 2015 (такой монеты нет).
- **LV**: #12 Zemgale 2018 (KM#195 = Baltic-100 → #0; монеты Zemgale в разделе нет — региональная серия Kurzeme=KM#190 / Latgale=KM#191 обе 2017).
- **LT**: #1 флаг ЕС 2015 (цитировал KM#212 circulating + KM#213 язык; литовского €2 с флагом ЕС нет — как FI#35 в раунде 8); #4 Song and Dance celebration 2018 (KM#235 = Baltic-100 → #0).
- **LU**: #28 «50 лет восшествия на престол Жана» 2014 (KM#129 = «175th Anniversary» независимости → #14/#21; монеты Жана в разделе нет, 2014 = только KM#129).

Покрытие: 1979 → **1969/2682 = 73%** (−10 от очисток; переназначения не меняют число филлов). Integrity 0 (все JSON парсятся, numista нет); xaml-smoke `ReferenceWindow OK countries=39 entries=2682 errors=0`.

**Консервативно пропущено (неоднозначно, задокументировано — НЕ изменено):**
- **MT #7** «Independence - 1964» 'KM#132; KM#149; KM#150; KM#151': две монеты 2014 «Constitutional History» (KM#149 карта+жители, KM#150 женщина+флаг) на одну запись Independence — не разграничить.
- **MT #13** «Proclamation of the Republic 1974» → KM#167 («Constitution History»): тематическая связь правдоподобна, но год 2015 не юбилейный и точная веха непроверяема.
- **NL #7** флаг ЕС 2015 'KM#351; KM#357' и **#8** Change-of-Throne 2014 'KM#351; KM#356': противоречивые данные SCOWC (KM#356 2014 subject = флаг ЕС, но дизайн = две королевские головы; KM#357 2015 comm=None «people around flag»; год #8 не совпадает со сменой трона 2013).
- **PT #28** Presidency 'KM#747; KM#771; KM#772' годы 2007,2021: чистого одиночного соответствия нет.
- **Russia «Кон.»-кластеры + Георгий Победоносец мульти-рефы** (#184–#190 «Кон.58/9» ×7 городов 2000; #493/#494 Калуга + #505/#506 Великий Новгород «Кон.56.2/62»; #555 Ненецкий АО / #569 Чеченская Респ «Кон.56.2/73»; #577 65-летие Победы / #590 Эмблема Игр «Кон.55.01/1»; #596 Курск / #630 Талисманы «Кон.55.01/3»; #384 Белгород / #627 Эмблема Игр цвет «Кон.55.01/2»; #361/#394/#663 Георгий Победоносец '5216-0060' и др.): provenance импорт из локальной монетной БД (поля mints + DB-формат номеров), локального источника для верификации numbering «Кон.» НЕТ → только задокументировано, не изменено.

**Разрешены подозрения раунда 11:**
- **MT #4 KM#144 «несовпадение тиража» = ложная тревога**: SCOWC 375,000 + Special Unc 50,000 + PF 5,000 = 430,000 = точное значение reference. Запись верна (KM#144 «First Elected Representatives of 1849»), оставлена.
- **LV Kurzeme/Latgale подтверждены**: raw-текст KM#190 «Kurzeme», KM#191 «Latgale» — записи #4/#5 верны, оставлены.

### Crawler / OCR
- Commons crawler: единственный инстанс продолжает работу (gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0); второй инстанс не запускался.
- OCR batch (UWC 625p + COEATUK 128p) ещё в фоне (shell `sh_25a5032b4001g1SoEPj57Ibi6O`); UWC = Unusual World Coins (фэнтези/микронации) европейские пробелы не закроет; COEATUK («43 Edition») будет разобран по уведомлению о завершении.

## Completed This Round (round 11)

### ✅ Round 11: исчерпывающий аудит всех оставшихся пробелов → **ноль филлов** (покрытие осталось 1979/2682 = 73%, integrity 0)
Все 703 оставшихся пробела сверены с raw-текстом локальных источников; ни один не заполняется консервативно. Зонды `_probe_gaps19.py`–`_probe_gaps29.py` (выводы `gaps19.txt`–`gaps29.txt`, остаются локально по .gitignore).

**Годы окончания разделов SCOWC 2001+ (верифицировано):** BELGIUM 2001–2016, MALTA 2001–2015, FRANCE 2001–2016, SPAIN →2015 (KM#1375 датирован 2015), GREECE 2002–2016, ITALY 1946–2017, FINLAND 2001–2016, CANADA 2001–2016, POLAND 2001–2018, UKRAINE 2001–2016, RUSSIA 2001–2015; GERMANY — метка JSON **«GERMANY - FEDERAL REPUBLIC»** (стр. 586–603, 192 записей; фильтр «GERMANY» давал 0 из-за суффикса), €2-серия заканчивается KM#367 (Berlin 2018 Est.), последние памятные = KM#368/369 (серебро 2018, Est.) → раздел заканчивается **2018**.

- **Germany (все 15 пробелов)** — заблокированы: все 2019–2026 (Бранденбург 2020, Саксония-Анхальт 2021, Тюрингия 2022, Берлинская стена 2019, Бундесрат 2019, «коленопреклонение в Варшаве» 2020, Эразмус 2022, Карл Великий 2023, Паульскирхе 2024, единство 2025, Аденауэр 2026 + en-дубли). Бонус-верификация существующих филлов по raw-тексту: KM#347 «German States - Saxony, Dresden» (#10), KM#356 «Rheinland-Pfalz» (#11), KM#367 «Berlin» (#12), KM#337 «25th Anniversary of German Unity» (#20), **KM#339 «30th Anniversary of the European Flag» (€2 2015, тиражи 6.0–7.2M) — РЕАЛЬНАЯ монета** (#21/#33), KM#366 «100th Birthday - Helmut Schmidt» (#22/#31).
- **Poland (все 10 пробелов)** — пропуск: circulating-записи reference = агрегаты по номиналам (списки годов = объединение по типам, включая современные годы вроде 2004–2012 у «алюминиевых» 2 zł); списки годов противоречат circulating-типам SCOWC (10 zł содержит 1964 — отсутствует; 20 zł содержит 1978/1980/1988 — это памятные; противоречия по металлам). Ни один Y# не верифицируем. Корень проблемы матчера: SCOWC печатает «ZàOTY» (мохибаке Ł→à), а UNIT_MAP['poland'] ожидает 'ZLOTY'/'ZLOTO'. Даже прежние филлы приблизительны (#0 «Y# 8a» пропускает 1949 = Y#39).
- **Finland (#18/#19/#20/#28/#35)** — пропуск: €2 SCOWC FINLAND заканчивается 2015 (KM#230 Gallen-Kallela, KM#233 Sibelius); тем «EU flag»/Лейно/фон Врайта в разделе НЕТ; 2016 = только серебряные спортивные (KM#238–246).
- **Italy** — пропуск/блок: раздел заканчивается 2017; #21 — искажённый фрагмент («…лет со дня смерти Тита Ливия», years=2000); #22/#23 (2018), #24 Леонардо 2019 — заблокированы. SCOWC «Leonardo da Vinci» = KM#216/250 circulating €1 + KM#285 10€ серебро 2006 — НЕ €2 2019.
- **Canada** — заблокирован: кандидаты #46/#57/#58/#59/#62/#63 = специфические продукты RCM 2018–2025 (тиражи 1–5K); поиски ключевых слов в nacap_28.txt + scowc_2001_p.txt = 0 попаданий (hit «Winnie» L58308 — советская монета Союзмультфильма, не Канада); оба источника заканчиваются 2016. Плюс 7 незаполненных без series (#82/#83/#85/#95–#98) = агрегаты RCM по номиналам ($5/$10/$3 spanning 2001–2026, тиражи 139—1 000 000; «$1250, тираж 10») — не один KM#, пропуск.
- **Belgium** — фантомы + блок: €2 памятные SCOWC BELGIUM заканчиваются KM#345 (2014); бельгийских €2 в 2015/2016 НЕТ (только серебро/золото KM#347–361; KM#360 = 10€ серебро Рио 2016, тираж **10 000** ≠ 375K из reference). Пробелы #13–#16 + en-дубли #34/#40/#41/#44 (2015–2016) = фантомы из OpenNumismat std_comm_ememorative_eu.db → пропуск; #17+ (2017–2022) заблокированы окончанием раздела 2016.
- **Malta** — фантом + блок: €2 SCOWC MALTA = KM#132 (circ), 134 (2009, 7M), 144 (2011, 375K), 139 (2012, 500K), 145 (2012, 400K), 149 (2014, 500K), 150 (2014, 400K), 151 (2014, 300K), 167 (2015, тираж пуст) — €2 в 2013 НЕТ → пробел #0 (2013 «Собственное правительство 1921 года», тираж 500K) фантом/пропуск (500K совпадает с KM#139/2012 или KM#149/2014, но год+тема не совпадают); #3/#5/#9–#12/#14/#15/#18 (2016–2020) заблокированы окончанием раздела 2015.
- **Ukraine (296 пробелов)** — заблокировано: commemorative=564, unfilled=296; у незаполненных НЕТ поля темы (только год/номинал/металл); в notes содержатся номера НБУ «КМ.x.y» — иная система каталогизации, чем конвенция Krause «KM#» поля; локального кроссовка NBU↔Krause нет. Пример неоднозначности: 4 разных 5 гривен 2007 года (КМ.5.57/5.58/5.62/5.63) — сопоставление по год+номинал+металл ненадёжно. Ожидается источник.
- **USA (остаток 12)** — нет локального источника: #92 композитный стаб «National Park» 2014–2021, #94 Washington Crossing the Delaware 2021, #95–104 женские кварталы 2022–23 (NACAP заканчивается 2018).
- **Прочие европейские пробелы** — заблокированы годами окончания разделов: andorra 26 (только коллекционные токены centim/diner), greece 19 (2017+), luxembourg 17, sanmarino 16, vatican 15, slovenia 12, estonia 12, slovakia 11, monaco 11, france en-дубли 9 (2017+), spain 8 (2017+), croatia 8 (reference = € монеты 2023–24 только, источника нет). Canada series-записи (65) = семейства продуктов RCM, требующие мульти-KM списков — консервативный пропуск.

### 🔎 Идентификация фантомных монет (важно для качества данных)
- Тема «30 лет флагу ЕС» (2015) в Krause существует как **Germany KM#339** (€2, тиражи 6.0–7.2M) и **Portugal KM#863** (€2, scowc_2001_p L162615). Reference-записи belgium.json (#14/#34, тираж 400K) и finland.json (#18/#35, тираж 500K) с той же темой не имеют counterparts в SCOWC для этих стран = **ошибочная атрибуция базы OpenNumismat std_comm_ememorative_eu.db**. germany.json #21/#33 (KM#339) — корректна. France KM#1435 (10€ золото 2005 «50th Anniversary - Flag of Europe», L75215) = другая монета, не relates.
- **Подозрительные прежние филлы Malta** (задокументировано, НЕ изменены — консервативно): #2/#6/#13 все заполнены «KM# 167» для трёх разных тем («30 лет флагу ЕС» 300K, «Первый полёт с Мальты» 325K, «Провозглашение Республики Мальта 1974» 400K); #4 KM#144 несовпадение тиража (reference 430K vs SCOWC 375K); #7/#16/#17 мульти-рефы с несовпадениями тиражей. Не менять без жёсткой верификации.
- **cwc_1901_p.json — старый мировой каталог** (13 369 записей, 181 стран, в основном 1901–2008) — бесполезен для современных пробелов; аномалии атрибуции парсера (ITALY годы 1982–1982, THAILAND 1992–1992, SAN MARINO 1972–1980, VATICAN 1938–1978).

### Crawler / OCR
- Commons crawler: единственный инстанс продолжает работу (gentle mode); второй инстанс не запускался.
- OCR batch (UWC 625p + COEATUK 128p) ещё в фоне; по раунду 9 UWC = Unusual World Coins (фэнтези/микронации) — европейские пробелы не закроет; COEATUK («43 Edition») будет разобран по уведомлению о завершении.

## Completed This Round (round 10)

### ✅ Round 10: USA (+31) и SSSR (+16, все пробелы) → **1979/2682 (73%)**, integrity 0
- **SSSR → 177/177 = 100%**. Все 16 пробелов закрыты из раздела RUSSIA тома SCOWC 1901–2000 (46 изд.), каждая запись сверена с raw-текстом:
  - circulating#17 «полтинник 1924–1927» = **Y# 89.1; Y# 89.2** — ТОЧНОЕ объединение годов (1924 / 1925–27); реверс «Blacksmith at anvil» = reference «реверс — кузнец»; серебро 900; монетные дворы LMD+Лондон (ɉɅ/ɌɊ) = mints reference. Конвенция пары как у заполненного circulating#18 «Y# 90.1; Y# 90.2» (рубль 1924).
  - commemorative#4 «50 копеек 1967, 50 лет Советской власти» = **Y# 139** (ND(1967), «50th Anniversary of Revolution», реверс — Ленин; тираж 49,789,000). Парсер не извлёк год из «ND (1967)» — сверено по raw text.
  - commemorative#6 «1 рубль 1970, 100 лет Ленина» = **Y# 141** (ND(1970), «Centennial of Lenin's Birth», тираж 99,889,000).
  - commemorative#17 «1 рубль 1982, 60 лет образования СССР» = **Y# 190.1; Y# 190.2** (ND(1982), «60th Anniversary of the Soviet Union», тираж 1,921,000; .2 — proof restrike 1988.N.).
  - Кластер 1991: Навои=**Y# 260** («550th Anniversary - Birth of Alisher Navoi»), Лебедев=**Y# 261** («P. N. Lebedev»), Прокофьев=**Y# 263.1; Y# 263.2** («Sergey Prokofiev»; .2 — разновидность с ошибкой «death date 1952», Rare), Махтумкули=**Y# 283** («Turkman Poet Makhtumkuli»), Иванов=**Y# 282** (в SCOWC опечатка «K.B. Ivanov» вместо «К. В.» — идентичность подтверждена внешними источниками: чувашский поэт К. В. Иванов, 100 лет со дня рождения, тираж 3,150,000), Низами Гянджеви=**Y# 284** («850th Anniversary - Birth of Nizami Gyanzhevi» — reference «Н. Гянджеви» = Низами Гянджеви).
  - Олимпиада-Барселона 1992 (6 proof-монет, 250,000): Бег=**Y# 302** (Runners), Прыжки в длину=**Y# 300** (Broad jumpers), Борьба=**Y# 289** (Wrestlers), Штанга=**Y# 299** (Weight lifters), Велосипед=**Y# 291** (Cyclist and charioteer), Метание копья=**Y# 290** (Javelin throwers) — все 6 реверсов однозначно сопоставлены.
- **USA → 243/255 = 95%** (+31; commemorative 132/132 полностью). Источник NACAP, тиражи перекрёстно сверены с notes reference (OpenNumismat):
  - Кварталы штатов: North Dakota=**KM# 385**, South Dakota=**KM# 386** (продолжение заполненной последовательности Nevada=382/Nebraska=383/Colorado=384; раунд 7 их пропустил).
  - ATB-парки circulating: USVI=KM# 449 (41M ТОЧНО), Hot Springs=**KM# 469** (parsed subject испорчен заголовком секции → «America the Beautiful»; raw text p121 «Hot Springs, Ark.» + тиражи 35.6M/34.0M = ТОЧНО с reference), Grand Canyon=KM# 472 (34.8–35.4M ТОЧНО), Mount Hood=KM# 473 (34.4M ТОЧНО), Glacier=KM# 495, Olympic=KM# 496, El Yunque=KM# 519, Acadia=KM# 521, Denali=KM# 523, Perry's=KM# 543 (107.8–131.6M ТОЧНО), Great Basin=KM# 544, Fort McHenry=KM# 545 (120–151.4M ТОЧНО), Shenandoah=KM# 567, Arches=KM# 568, Sand Dunes=KM# 569.
  - **Ellis Island=KM# 656** (2017P/D/S; NACAP p128 + usmint.gov: 39-й квартал ATB-программы, релиз 30.08.2017) — матчер пропустил из-за испорченного заголовка страницы («DRAPED BUST HALF DOLLAR» running header в самой книге).
  - Commemorative (RU-серии OpenNumismat): USVI=KM# 449, Hot Springs=KM# 469, Yellowstone=KM# 470 (33.6–34.8M ТОЧНО), Yosemite=KM# 471 (34.8–35.2M ТОЧНО), Grand Canyon=KM# 472, Mount Hood=KM# 473, Hawaii Volcanoes=KM# 522 (46.2–78.6M ТОЧНО), Perry's=KM# 543, Fort McHenry=KM# 545, Shenandoah=KM# 567, Arches=KM# 568, Sand Dunes=KM# 569, Everglades=KM# 570. Для парков 2014 тиражи NACAP расходятся с OpenNumismat на ~390K (различие источников), но имя+год уникальны.
- **_apply_manual.py**: нормализация дат кандидатов через date_years ('2006P'→'2006', ND-токены нейтральны) — ложные годовые предупреждения устранены; dry-run чистый (47/47 без предупреждений).
- Осталось пробелов USA (12): #92 композитный стаб «National Park» 2014–2021, #94 Washington Crossing the Delaware 2021, #95–104 женские кварталы 2022–23 — нет локальных источников (NACAP заканчивается 2018; в SCOWC 2001+ USA-кварталов после 2019 нет).
- Aудит перетеканий раунда 9 подтвердил: в разделе RUSSIA scowc_1901_2000 подозрительных записей НЕТ (аудит прошёл чисто) — все филлы раунда 10 опираются на верифицированные записи.

## Completed This Round (round 9)

### ✅ Round 9: SCOWC 1801–1900 volume — pre-1900 gap fills (+8) → **1932/2682 (72%)**, integrity 0
- **Новый источник**: `SCOWC_1801-1900_08.pdf` (1298 стр., ЕСТЬ текстовый слой — OCR не нужен). Извлечён `_extract_pdf.py` (~0.7 мин) → распарсен `_parse_scowc.py` → `scowc_1801_1900.json` (19,079 записей / 151 стран; 18,774 после очистки артефактов). Добавлен в VOLUMES матчера.
- **Филлы** (`_manual_map.py`; все проверены: ТОЧНОЕ объединение годов кандидатов + ТОЧНЫЕ тиражи по raw-тексту обоих томов):
  - **bulgaria +6**: #3 «2 стотинки» 1881/1901/1912 = KM#1 (новый том, тираж 4,996,345 = точная нижняя граница диапазона reference) + KM#23.1/KM#23.2 (старый том); #4 «2,5 стотинки» 1888 = KM#8 (тираж 11,646,666 — ТОЧНОЕ совпадение); #6 5 стотинок = KM#2+KM#9 (новый) + KM#24/KM#24a (старый); #8 10 стотинок = KM#3+KM#10 + KM#25/KM#25a; #10 20 стотинок = KM#11 (типа 1881 НЕТ — точно соответствует годам записи) + KM#26/KM#26a; #12 50 стотинок = KM#6+KM#12 + KM#27/KM#30/KM#46.
  - **canada +1**: #4 «½ цента» 1861/1864 = композит ДВУХ провинций: New Brunswick KM#5 (1861 бронза, 222,800 = точная нижняя граница) + Nova Scotia KM#7 (1861+1864, 400,000 = точная верхняя граница); NACAP подтверждает независимо. Третий HALF CENT в томе — США Draped Bust (не наш случай).
  - **algeria +1**: #0 «5 asper» 1839 = KM#85 «5 ASPER/KHARUBA» (биллон; даты AH1250–1257 включают AH1255; подраздел FRENCH COLONIAL/Abdel Kader совпадает с image reference «5_Asper_-_Abdel_Kader_-_1255_(1839)»; KM#71 регентство исключён — нет AH1255).
- **UNIT_MAP fix** (`_match_krause.py`): тома используют мн.ч. «STOTINKI» (добавлено к STOTINKA/STOTINCI) — иначе integrity-check помечал бы стотиночные записи.
- Годовые предупреждения `_apply_manual.py` по этим филлам = известные ложные срабатывания: монеты Бурунди («KM#1 5 FRANCS 1962») и Буркино-Фасо («KM#8 1000 FRANCS CFA 2013»), протекавшие в ключ BULGARIA (исправлены ниже), + коллизии номеров старого тома.

### ✅ Round 9: ocrpdf — авто-даунскейл больших страниц + повторный batch
- `Program.cs`: при ошибке Windows OCR «Image dimensions are too large» — уменьшение scale вдвое и повтор (≤4 попыток) + knownGood-кэш; лимит OCR находится автоматически (страницы UWC 1400×1832 pt теперь успешны при scale ~1.50). `_run_all.py`: `errors="replace"` у reader'а подпроцесса (OEM-байты консоли роняли его).
- **UWC discovery**: `SCOWC_UWC_05E.pdf` = «Unusual World Coins» 5-е изд. (2007) — companion-том фэнтези/микронаций/эмигрантских королевских монет, НЕ апдейт SCOWC → европейские пробелы 2015+ им не закрыть; полностью OCR-ится/парсится по директиве.
- OCR batch перезапущен с исправленным exe: UWC 625p + COEATUK 128p (в работе на момент коммита; старые неудачные выводы удалены). SKMRU/Konros/DengiRU OCR завершены, но для филлов бесполезны (KM#=0 — аукционный каталог имперской ЮНОНА-МОНЕТЫ «Деньги России»).

### ✅ Round 9: систематический аудит перетеканий + верифицированные переносы стран (`_audit_spill.py`, `_fix_spill3.py`)
- **Причина** (парсер `_parse_scowc.py`): (a) секции на ОДНОЙ странице — running-заголовок встречается 1 раз → отбрасывается правилом `count>=2` → записи наследуют ПРЕДЫДУЩУЮ страну; (b) хвосты — хвост предыдущей секции лежит под running-заголовком НОВОГО раздела («BULGARIA 277» над хвостом Brunei).
- **Аудит** всех трёх томов: ~850 записей с неверной страной. Верифицировано и исправлено (raw-текст + COUNTRY INDEX; PDF = стр. книги + 1):
  - `scowc_1901_2000`: BRUNEI +4 (хвост p278, Sultan Hassanal Bolkiah), BURUNDI +14 (p295, заголовок «294 BURUNDI» в raw-тексте, Mwambutsa IV Kingdom+Republic).
  - `scowc_2001_p`: BURKINA FASO +10 (p239 серебро CFA, index=238), BURUNDI +11 (p240 франки, index=239 — интро на стр.), CAMEROON +33 (p243–244 франки, index=242; хвост Cambodia = 4 RIELS корректно остались под CAMBODIA).
  - Во всех трёх томах удалено **1434 артефакта** заголовков таблиц дат (ref='KM#Date' / denom 'Mintage…': 938+191+305) — инертны для матчинга, но мусор.
- Покрытие/integrity после фиксов не изменились: 1932/2682, 0 issues. Итоговые объёмы: 36,156 / 27,837 / 18,774 записей.
- **Backlog** (задокументировано, не исправляется): остальные ~800 перетеканий — секции без reference-каталогов в проекте (SWISS CANTONS→SWEDEN, ANGOLA→ALGERIA ALGIERS, штаты INDIA→неверные родители, ARUBA→ARMENIA, DAHOMEY→CZECHOSLOVAKIA и т.п.); на текущие пробелы влияния НЕТ (russia=100%, canada-пробелы = композитные стабы, Hawaii-under-US для USA корректен). Причина в парсере НЕ исправлена — регенерация вернёт баг; только хирургические фиксы + аудит-инструмент.

### ✅ Round 9: minor / заблокированное (перенос из раунда 8)
- Euphrosyne-зонд: p196 BELARUS KM#171 «1000 ROUBLES» — легитимная запись хвоста Беларуси (перенесена из BELGIUM в раунде 8); информационно, влияния нет.
- Ukraine (300 пробелов): у записей reference НЕТ поля subject/person; локального кроссовка NBU↔Krause нет → заблокировано, ожидается источник.
- Европейские пробелы 2015+/2018+: локального апдейт-тома SCOWC нет; UWC оказался Unusual World Coins. Andorra: SCOWC не содержит НИ ОДНОЙ €2 памятной → 26 пробелов не заполнимы из SCOWC.
- Commons crawler: единственный инстанс продолжает работу (gentle mode, не перезапущен).

## Completed This Round (round 8)

### ✅ Round 8: manual validated fills — total 1751 → **1924/2682 (71%)**, integrity 0
Manual mappings (`_manual_map.py`, apply via `_apply_manual.py --dry` then apply; each pair checked: year ∩ candidate years, theme ↔ SCOWC subject / DB / raw text / web):
- **BE +13, LU +15, FI +19, DE +20, GR +14** (earlier sessions, committed here): eurozone €2 commemoratives through SCOWC coverage end.
- **IT +21, SM +12, VA +12**: San Marino KM#294–296 numbering anomaly is REAL in SCOWC (web-verified; scowc_1901_2000 holds LIRA KM#294-296 1993 vs scowc_2001_p EURO KM#294-296 2013-2014 — real Krause fork); year warnings vs ['1993'] are false positives. Italy #19 years='2200' / #21 years='2000' = corrupted reference data (Plautus «2200 лет»); #21 Livy NOT fillable (no Livius €2 in raw text). Cross-country ref collisions normal (Italy KM#358=Boccaccio AND Vatican KM#358=75th Founding; Italy KM#411=St.Mark's AND Vatican KM#411=DINER).
- **SI +8**: KM#106 (Rome Treaty 2007) / 80 (Trubar 2008, «Tubar» ligature artifact) / 82 (EMU 2009) / 94 (Botanical Gardens 2010) / 100 (Rozman-Stane 2011, «Razman») / 107 (Euro coinage 2012) / 112 (Postojna Cave 2013) / 117 (Barbara of Celje coronation 600th, raw text «Obv: Barbara von Celje»). Slovenia [3 EURO]/[30 EURO]/[100 EURO] SCOWC groups = catalog oddity (no such € denominations exist; subjects never intersect reference themes — never map).
- **PT +12**: commemoratives KM#771/772/784/**786→#3, 785→#4** (order swapped vs ref!) /796/804/813/812/848; circulating €0.01→KM#740, €0.02→KM#741 (single design type 2002–2014+; mint sets MS32 2002 «KM#740-747», PS51 2008 «KM#740-742, 763-767»).
- **ES +13**: KM#1063 (Don Quixote, mintage 8,000,000 = notes EXACT) / 1130 (Rome Treaty 7.935M≈8M) / **1142.1** (EMU — main «Small Stars» variant; .2 «Large Stars» rare, not main type) / 1152 (Cordoba) / 1184 (Alhambra ~7.9M≈8M) / 1252 (Euro coinage) / 1254 (Burgos) / 1305 (Escorial) / 1306 (Park Güell) / 1325 (abdication, two heads, 12M) / 1338 (EU flag) / 1337 (Altamira bison, 8M) / **1375 (Segovia — SCOWC dates it 2015 but web-verified = 2016: eurocoinscatalog «KM#1375 = Segovia = 2016», mintage 3,400,000 = notes EXACT; BOE announcement Sept 2015 explains SCOWC's year; year warning is a false positive)**. KM#1328 (Felipe VI head) = circulating type, not commemorative. Spain €2 coverage ends KM#1375 → #13–18 + en dupes unfillable.
- **SK +6**: KM#107 (Velvet Revolution 20th) / 103 (EMU) / 114 (Visegrad 20th) / 120 (Euro coinage) / **128** (Cyrillic & Methodius, empty subject in JSON — raw text «Obv: Saints Cyril and Methodius», 1M) / **134** («Slovakia's entry into the European Union, 10th Anniversary» — raw text; ref wording «10 лет со дня вхождения Словакии в ЕС» = same subject). KM#102 = circulating type.
- **FR +9**: KM#1460 (Rome Treaty) / 1459 (EU Presidency; KM#1542 «5th Republic 50th» = second 2008 coin, not our theme) / 1590 (EMU) / 1676 (June 18th Appeal 70th) / 1789 (Music Day 30th) / 1894 (Abbé Pierre) / 1846 (Euro coinage) / 2094 (French-German Friendship 50th) / 2102 (Coubertin 150th). France anomalous denoms ('10 EURO' x330, '1-1/2 EURO' x108) = silver/gold parse artifacts, do not affect €2 matching. Coverage ends KM#2281 (2016).

### ✅ Round 8: Portugal spillover fix (`_fix_pt_spill.py`, applied to `scowc_2001_p.json`)
7 entries moved POLAND→PORTUGAL (KM#631a, KM#634.1, KM#733, KM#733a, KM#734, KM#740, KM#741); KM#741 dates restored to full 2002–2014. Root cause: PORTUGAL section starts mid-page with intro text only (no all-caps header) → first detected header is «PORTUGAL 1129» (PDF p.1130), everything before leaked to POLAND. Parser root cause NOT fixed (regeneration would reintroduce the bug) — surgical JSON fix only; poland.json verified uncontaminated (no hits for those refs).

### ✅ Round 8: polluted multi-ref cleanup — batches 1–2 (66 entries corrected, 0 skipped)
Auto-matcher had dumped ALL same-year candidates into `catalog_numbers` for en-dupe/series entries. Resolved via verified mappings / direct subject matches / elimination (exact year's commemorative count minus already-assigned):
- Batch 1 (+3): france#9→KM#1894 (Abbé Pierre), portugal#11→KM#873 (Brandão), portugal#12→KM#850 (Red Cross).
- Batch 2 (+63): BE #29/39/45/46; FI #26/27/30/31/32/33/34/36/42/43 + **#35 CLEARED** (EU-flag 2015: Finland has NO SCOWC record — only FR/DE/GR/IT/ES; coin is real per web check, KM# awaited from UWC OCR); FR #18→KM#2174 (D-Day), #26→KM#1846; DE #31/32/33/39/44/45/46/47; GR #26/27/30/32/33/36; IT #25/28/29/30/32/34/37/39/42/44/45; LU #31→KM#95, **#32→KM#106 & #33→KM#121 (elimination: KM#93 = regular type 2007-2013; 2009 has exactly two €2 — EMU=107→#34; 2012 has three — 119→#35, wedding=120→#37)**, #34/35/37; PT #15/16/18/20/25/29/30/31; SM #20→KM#296 (Bramante), #28→KM#295 (Puccini); SK #18→KM#103; ES #22→KM#1337, #23→KM#1325, #24→KM#1306, #26→KM#1252.
- Coverage effect: −1 (finland#35 cleared as unvalidated garbage). Integrity re-check: 0 issues; all Krause refs resolve in volumes.

### ✅ Round 8: OCR batch (running) + crawler
- OCR batch over 6 scans (UWC 625p, COEATUK 128p, Konros 80p, DengiRU 50p, SKMRU_1 545p, SKMRU_2 520p) → `E:\ai_tmpCat\ocr_out\*.txt`; resumable (sentinel «=== OCR COMPLETE ===», skip logic, orphan-PID kill before rebuild). RedBook_63 OCR'd = price guide with ZERO KM# tokens → skipped.
- Commons crawler: single instance still running (not restarted, no second instance).

## Completed This Round (round 7)

### ✅ Round 7: NACAP 2019 (North American Coins & Prices) — USA catalog_numbers fill
- **Source**: `NACAP_28.pdf` (802 pp, HAS text layer) — Krause-based KM# numbering for USA/Canada/Mexico, identical to SCOWC. Parsed with `_parse_nacap.py` → `nacap_2019.json` (5320 entries: USA 1116, Canada 2504, Mexico 1457+242 revolutionary).
- **Parser** (`_parse_nacap.py`): country/series from page header «COUNTRY • SERIES pageno»; denom from standalone CAPS section (CENT/25 CENTS/…) or series name (plural-normalised QUARTERS→QUARTER); dates from date-table rows; `commemorative` only via reliable markers («Subject:» or COMMEMORATIVE series — CAPS type-name is NOT a trigger, prevents circulating coins with type names being mis-flagged); **subject captured from the name-line printed BEFORE the KM#** (state quarters «Delaware», America-the-Beautiful parks) — this line often appears while the previous entry is still open, so it is intercepted unconditionally.
- **Matcher** (`_match_krause.py`): NACAP added to VOLUMES; **dedup candidates by `ref`** (one KM#/Y# = one Krause record regardless of SCOWC/NACAP volume — merges dates instead of creating false ties); **subject disambiguation** (when a reference entry has a series and >1 candidate, narrow to those whose subject matches the series; conservative — only if ≥1 subject match found). USA EXACT 15→151, AMBIG 229→81.
- **Apply** (`_apply_krause.py`): `--catalog` filter; **dup_ref per-group** (the same coin listed in both circulating AND commemorative — e.g. a state quarter — is two valid entries for one KM#, not dropped).
- **Validation**: 137 USA assignments — 136 strong (subject↔series token overlap) + 1 weak verified against raw NACAP text (Indian Head nickel → KM#134, Fraser bison reverse). State quarters sequential (Delaware→KM#293 … Hawaii→KM#425), America-the-Beautiful parks spot-checked (Gettysburg 494, Glacier 495, Olympic 496, Vicksburg 497, Chickasaw 498). Canada's 2 candidate matches were broad multi-year/multi-metal type entries → **skipped** (conservative, single KM# incomplete).
- **Result**: usa catalog_numbers 75/255 (30%) → **212/255 (83%)**; total 1614→**1751/2682 (65%)**. Integrity clean (no numista, all JSON parse). xaml-smoke `ReferenceWindow OK countries=39 entries=2682 errors=0`.

### ✅ Round 7: OCR tooling for 7 scanned PDFs (`tools/ocrpdf/`)
- 7 coin-catalog PDFs have NO text layer (pure scans): SCOWC_UWC_05E (625p), RedBook_63 (436p), COEATUK_43 (128p), Konros_MRU (80p), DengiRU (50p), SKMRU_1 (545p), SKMRU_2 (520p) — ~2384 pages total.
- **C# OCR tool** (`tools/ocrpdf/`): renders pages via `Windows.Data.Pdf` (RenderToStreamAsync → InMemoryRandomAccessStream) and recognises text via built-in `Windows.Media.Ocr` (en-US + ru both available on this machine). Built against `Microsoft.Windows.SDK.NET.Ref` from nuget.org (TFM net8.0-windows10.0.19041.0); direct winmd references blocked by NETSDK1130, PowerShell WinRT interop abandoned (overload-resolution failures). Verified clean Cyrillic + English output on test pages.
- Batch runner `_run_all.py` processes all 7 sequentially (no CPU contention with the running crawler). OCR was running at commit time; parsed reference data from these scans is future work.

### ✅ Round 7: Commons crawl (continuing)
- Single-instance gentle crawler (PID 24396 parent / 20932 child) still running over all country categories; not restarted, no second instance.

## Completed This Round (round 6)

### ✅ Round 6: multilingual reference catalogs (ru default + en, Numista-free)
- **Schema**: entry-level `_en` sibling fields (`nominal_en`, `series_en`, `mints_en`, `metal_en`, `notes_en`) in all reference JSONs. C# `ReferenceEntry` got paired properties + ru-fallback selectors (`NominalText(en)`, `SeriesText(en)`, `MetalText(en)`, `NotesText(en)`, `MintsText(en)`); `ReferenceCatalogService` parses the new keys; `ReferenceWindow` displays and searches in both languages (query matches ru AND en fields); `BindReference`/`PickFromReference` create coin cards in the current UI language. Missing en → ru fallback everywhere.
- **Data population** (`tools/catpdfs/_fill_en.py`; English sourced from Krause SCOWC + dictionary translation, Numista NOT used):
  - `nominal_en` — 2310/2682: ru nominal translated WITH number preserved (unit dictionary with singular/plural selection by value; euro forms «€0,05»→«5 euro cents»; fractions «½ cent»→singular; multi_nominal listing artifacts skipped → ru fallback).
  - `metal_en` — 1457/2682: ru→en dictionary (simple terms + compound types like cupronickel/copper-plated steel); `;`/`,` lists translated per-part only when ALL parts known; complex bimetallic/plating/fineness descriptions fall back to ru.
  - `series_en` — 48: Krause English subjects with a strict validation gate (manual spot-check of all 48 passed): numeric anniversary overlap between ru series and cleaned en subject, or exact normalized-string equality; subjects cleaned from `Subject:`/`Obv:`/`Rev:` tails; parser fragments («50th», «Year of», «The») rejected. Unverifiable matches discarded (ru fallback) — e.g. Ukraine «Духовні скарби» vs Krause «Ancient» rejected, russia Sputnik-50 vs Academy-250 mismatch rejected.
  - Coverage: 2374/2682 entries (88%) have ≥1 en field; rest display ru.
- **Parser spillover fix** (`_parse_scowc.py`): VATICAN CITY + VATU denoms were Vanuatu page-spillover → reassigned to VANUATU via targeted `SPILLOVER_FIX` map (general currency-dominance heuristic rejected: hundreds of false positives from shared historical currencies); `scowc_2001_p` re-parsed.
- **Numista**: confirmed no Numista data anywhere — reference JSONs have zero `numista_url`/ucoin links, DB numista columns empty; nothing to clean. The app's live Numista lookup feature is untouched but Numista is not a data source.
- **Tests**: Release build clean (0 errors); xaml-smoke `ReferenceWindow OK countries=39 entries=2682 errors=0 en: nominal=2310 series=48 metal=1457` (en-mode window construction exercises ru-fallback selectors for all entries); integrity check — no Cyrillic in any `_en` field, no numista_url introduced, all 39 JSONs parse.

### ✅ Round 6: Krause catalog numbers (`tools/catpdfs/`)
- **Sources**: three SCOWC volumes (Standard Catalog of World Coins) extracted to page-by-page text — `scowc_1801_1900`, `scowc_1901_2000`, `scowc_2001_p` (~84k entries, 530 countries). CWC volume parsed but EXCLUDED from matching (unreliable date tables — era-predecessor years for euro denominations).
- **Parser** (`_parse_scowc.py`): multi-prefix refs preserved as-is (KM# Krause, C# Craig pre-reform Russian, Y# Yakushkin Russian Empire); country attribution via repeated-header detection; denomination from standalone CAPS section headers (USA CENT/DIME/QUARTER/HALF DOLLAR/DOLLAR); `commemorative` flag from literal "Subject:"/"Series:" token (Krause marks thematic series); design-description denoms (ObvDesc:/Reverse:) rejected.
- **Matcher** (`_match_krause.py`): group-aware (circulating entries search only non-Subject catalog records; commemoratives search all), per-(volume,ref) dedup (same KM#/Y# across volumes = different coins, dates not merged), strict USA denom-section cent-value matching, exact unit-lookup priority, bare-unit denom=1.0, commemorative broad-span guard (bullion/type coins like Silver Eagle excluded from specific-issue matching).
- **Apply** (`_apply_krause.py`): only EXACT matches (unique candidate with year overlap); multi-nominal garbage and duplicate-ref collisions dropped (need manual design review). Format: `catalog_numbers` string appended, source prefix preserved ("KM# 997", "Y# 303", "C# 151.3").
- **Result**: 279 catalog numbers applied across 34 catalogs (euro circulating series + Russia/SSSR/Ukraine Y#/KM# refs verified with year overlap). Manual spot-validation via raw PDF text probes (russia Y#833 copper-nickel circ vs Y#760 silver commem; sssr 50 копеек→50 KOPEKS not KOPEK; usa 10 центов→DIME not CENT; Presidential $1 mismatch excluded). dup_ref collisions deferred (russia Y#834 ×7, ukraine KM#789 ×25, etc.).
- **Tests**: Release build clean (0 errors); xaml-smoke `ReferenceWindow OK countries=39 entries=2896 errors=0`; all 39 reference JSONs pass integrity check.

### ✅ Round 6: full-country Commons crawl (in progress)
- Single-instance crawler (`tools/refcrawl/commons_images.py`, gentle mode CRAWL_WORKERS=1, MIN_GAP=4.0) processing all ~308 country categories under `Category:Coins by country of origin`; incremental per-country validation; cache `_commons_cache.json` reusable.

## Completed This Round (round 5)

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
- Reference JSON schema per `ReferenceCatalogService.Parse`: top-level `issuer`, `issuer_ru`, `issuer_en`, `sources[]`, `catalog_number_structure`, `unstructured_notes`, `circulating[]`, `commemorative[]`; entry keys `nominal`, `series`, `years`, `mints[]`, `metal`, `catalog_numbers`, `notes`, `numista_url` + optional `_en` siblings (`nominal_en`, `series_en`, `mints_en`, `metal_en`, `notes_en`; absent → ru fallback).
- Runtime scan picks up user-droppable files in `references\` next to exe.
- Extraction scripts live in `tools/refcrawl/`; DBs in `tools/opennumismat_catalogs/`.

---

**Current HEAD:** round 11 (см. git log): исчерпывающий аудит всех 703 оставшихся пробелов → ноль филлов (все заблокированы годами окончания разделов SCOWC / фантомными записями OpenNumismat / агрегированными reference-данными); покрытие осталось 1979/2682 (73%), integrity 0; идентифицированы фантомы «EU flag» (реальные: Germany KM#339, Portugal KM#863)  
**Backend status:** running (health OK: cuda, vit-h-plus-16)  