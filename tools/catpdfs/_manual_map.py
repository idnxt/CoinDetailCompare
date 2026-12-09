# -*- coding: utf-8 -*-
"""Ручные привязки catalog_numbers (валидированы вручную: год+страна+номинал+тема).

Формат: (каталог, группа, индекс) -> строка catalog_numbers.
Применение: python _apply_manual.py [--dry]
Каждая пара проверена: год записи пересекается с годами кандидата SCOWC/NACAP,
тема reference-серии соответствует subject кандидата / DB-теме / веб-проверке.
"""

MANUAL = {
    # === BELGIUM (2-euro纪念ные; SCOWC покрывает до 2014) ===
    # 2005 BLEU: тема подтверждена веб-поиском (2euros.org, coin-database);
    # subject SCOWC KM#240 'Schengen Agreement' — артефакт парсинга
    # (реальная тема Schengen = LUX KM#114 2010).
    ("belgium", "commemorative", 0): "KM# 240",
    # 2006 Atomium: единственный кандидат 2006; DB=Atomium
    ("belgium", "commemorative", 1): "KM# 241",
    # 2007 Римский договор 50 лет: KM#247 '50th Anniversary Treaty of'
    ("belgium", "commemorative", 2): "KM# 247",
    # 2008 ВСППЧ 60 лет: KM#248 'Universal Declaration of'
    ("belgium", "commemorative", 3): "KM# 248",
    # 2009 «10 лет евро»: KM#282 '10th Anniversary of EMU'
    ("belgium", "commemorative", 4): "KM# 282",
    # 2009 Луи Брайль 200 лет: KM#288 'Louis Braille, 200th'
    ("belgium", "commemorative", 5): "KM# 288",
    # 2010 Председательство в ЕС: KM#289 'EU Council Presidency'
    ("belgium", "commemorative", 6): "KM# 289",
    # 2011 Международный женский день 100 лет: KM#308 'International Women's'
    ("belgium", "commemorative", 7): "KM# 308",
    # 2012 конкурс имени Елизаветы 75 лет: KM#317 'Queen Elizabeth'
    ("belgium", "commemorative", 8): "KM# 317",
    # 2012 «10 лет наличному обращению евро»: KM#315 'Euro coinage, 10th'
    ("belgium", "commemorative", 9): "KM# 315",
    # 2013 Королевский метеорологический институт 100 лет: KM#323 'Meteorological'
    ("belgium", "commemorative", 10): "KM# 323",
    # 2014 Первой мировой 100 лет: KM#345 '100th'
    ("belgium", "commemorative", 11): "KM# 345",
    # 2014 Бельгийский Красный Крест 150 лет: KM#338 (elimination: единственный
    # второй кандидат 2014; DB подтверждает две монеты 2014: WWI + Red Cross)
    ("belgium", "commemorative", 12): "KM# 338",

    # === LUXEMBOURG (2-euro纪念ные; SCOWC до 2014) ===
    # 2004 портрет/монограмма Анри: KM#85 (единственный одиночный кандидат 2004;
    # KM#82 — regular type, уже в circulating#7)
    ("luxembourg", "commemorative", 0): "KM# 85",
    # 2005 Анри/Адольф: KM#87 (единственный кандидат 2005)
    ("luxembourg", "commemorative", 1): "KM# 87",
    # 2006 25-летие принца Гийома: KM#88 (единственный кандидат 2006)
    ("luxembourg", "commemorative", 2): "KM# 88",
    # 2007 Дворец Великих герцогов: KM#95 (elimination: KM#94=Римский договор,
    # KM#93=regular; DB подтверждает две монеты 2007)
    ("luxembourg", "commemorative", 3): "KM# 95",
    # 2007 Римский договор: KM#94 (дублирует заполненную #27 — та же монета)
    ("luxembourg", "commemorative", 4): "KM# 94",
    # 2008 Замок Берг: KM#96 (единственный кандидат 2008; DB='Château de Berg')
    ("luxembourg", "commemorative", 5): "KM# 96",
    # 2009 Шарлотта 90 лет на престоле: KM#106 '90th Anniversary of Grand...'
    ("luxembourg", "commemorative", 6): "KM# 106",
    # 2009 «10 лет ЭВС»: KM#107 'European Monetary Union'
    ("luxembourg", "commemorative", 7): "KM# 107",
    # 2010 Герб Великого герцога: KM#115 (единственный кандидат 2010)
    ("luxembourg", "commemorative", 8): "KM# 115",
    # 2011 Жан — 50 лет титула: KM#116 'Jean of Luxembourg'
    ("luxembourg", "commemorative", 9): "KM# 116",
    # 2012 смерть Вильгельма IV 100 лет: KM#121 '100th anniversary of the death
    # of William' — точное совпадение темы
    ("luxembourg", "commemorative", 10): "KM# 121",
    # 2012 «10 лет наличному обращению евро»: KM#119 'Euro coinage, 10th'
    ("luxembourg", "commemorative", 11): "KM# 119",
    # 2012 свадьба Гийома и Стефани: KM#120 'Royal Wedding'
    ("luxembourg", "commemorative", 12): "KM# 120",
    # 2013 Гимн Люксембурга: KM#125 (единственный кандидат 2013; DB='National Anthem')
    ("luxembourg", "commemorative", 13): "KM# 125",
    # 2014 175 лет независимости: KM#129 '175th Anniversary' (дублирует #21)
    ("luxembourg", "commemorative", 14): "KM# 129",

    # === FINLAND ===
    # оборотный €2: regular-типы KM#105 (2001-2006, двор M) и KM#130
    # (2006-2014, двор FI) — один дизайн «два цветка морошки», проверено по
    # исходному тексту SCOWC стр. 526-527
    ("finland", "circulating", 7): "KM# 105; KM# 130",
    # памятные €2 (SCOWC стр. 527-529; subject сверен с исходным текстом):
    # 2004 Расширение ЕС: KM#114 'EU Expansion'
    ("finland", "commemorative", 0): "KM# 114",
    # 2005 ООН 60 лет: KM#119 '60th Anniversary - Finland - UN'
    ("finland", "commemorative", 1): "KM# 119",
    # 2006 избирательное право 100 лет: KM#125 'Centennial of Universal Suffrage'
    ("finland", "commemorative", 2): "KM# 125",
    # 2007 Римский договор: KM#138 '50th Anniversary Treaty of Rome'
    ("finland", "commemorative", 3): "KM# 138",
    # 2007 независимость 90 лет: KM#139 '90th Anniversary of Independence'
    ("finland", "commemorative", 4): "KM# 139",
    # 2008 ВДПЧ 60 лет: KM#143 'Universal Declaration of Human Rights'
    ("finland", "commemorative", 5): "KM# 143",
    # 2009 автономия 200 лет (первый сейм 1809): KM#149 'Finnish Autonomy, 200th'
    ("finland", "commemorative", 6): "KM# 149",
    # 2009 10 лет ЭВС/евро: KM#144 'EMU 10th Anniversary'
    ("finland", "commemorative", 7): "KM# 144",
    # 2010 финская валюта 150 лет (указ 1860): KM#154 'Finnish Currency, 150th'
    ("finland", "commemorative", 8): "KM# 154",
    # 2011 Банк Финляндии 200 лет: KM#163 'Bank of Finland, 200th Anniversary'
    ("finland", "commemorative", 9): "KM# 163",
    # 2012 10 лет наличному обращению евро: KM#178 'Euro coinage, 10th'
    ("finland", "commemorative", 10): "KM# 178",
    # 2012 Хелена Шерфбек 150 лет: KM#182 'Helene Schjerfbeck, 150th'
    ("finland", "commemorative", 11): "KM# 182",
    # 2013 сейм 1863 150 лет: KM#190 'Parliament, 150th Anniversary'
    ("finland", "commemorative", 12): "KM# 190",
    # 2013 Силланпяя 125 лет: KM#193 'Frans Eemil Sillanpää, 125th'
    ("finland", "commemorative", 13): "KM# 193",
    # 2014 Туве Янссон 100 лет: KM#194 'Tove Jansson, 100th Anniversary of Birth'
    ("finland", "commemorative", 14): "KM# 194",
    # 2014 Илмари Тапиоваара 100 лет: KM#212 'Ilmari Tapiovaara, 100th'
    ("finland", "commemorative", 15): "KM# 212",
    # 2015 Яан Сибелиус 150 лет: KM#233 'Birth of Jean Sibelius'
    ("finland", "commemorative", 16): "KM# 233",
    # 2015 Аксели Галлен-Каллела 150 лет: KM#230 'Birth of Akseli Gallen-Kallela'
    ("finland", "commemorative", 17): "KM# 230",
    # НЕ заполнены (нет источника с KM#):
    #  #18/#35 «30 лет флагу Европы» 2015 — совместный выпуск, SCOWC 2001-P не
    #    содержит финскую запись (есть только FR/DE/GR/IT/ES); монета реальна
    #    (проверено веб-поиском), но KM# неизвестен из локальных источников.
    #  #19 Лейно 2016, #20/#28 фон Райт 2016, #21-22 2017, #23-24 2018,
    #    #25 2019, #38-39 2018 — SCOWC по Финляндии заканчивается 2015
    #    (€2: KM#230/233; €20 серебро 2016: KM#231/232 — другие монеты).
    #    Ожидание OCR UWC.

    # === GERMANY (страна в SCOWC: "GERMANY - FEDERAL REPUBLIC") ===
    # Земли (серия «German States», subject сверен с исходным текстом стр. 592-594):
    # 2006 Шлезвиг-Гольштейн: KM#253 'Obv: Schleswig Holstein castle'
    ("germany", "commemorative", 0): "KM# 253",
    # 2007 Мекленбург — Передняя Померания: KM#260 'Schwerin Castle, MECKLENBURG-VORPOMMERN'
    ("germany", "commemorative", 1): "KM# 260",
    # 2008 Гамбург: KM#261 'Obv. Inscription: HAMBURG' (KM#A261 — разновидность
    # «мule» со старой обратной стороной, не основной тип)
    ("germany", "commemorative", 2): "KM# 261",
    # 2009 Саар: KM#276 'Obv: Building in Saarland'
    ("germany", "commemorative", 3): "KM# 276",
    # 2010 Бремен: KM#285 'Obv: Bremen town hall'
    ("germany", "commemorative", 4): "KM# 285",
    # 2011 Северный Рейн-Вестфалия: KM#293 'Cologne Cathedral, NORDRHEIN-WESTFALEN'
    ("germany", "commemorative", 5): "KM# 293",
    # 2012 Бавария: KM#305 'German States Subject: Bavaria'
    ("germany", "commemorative", 6): "KM# 305",
    # 2013 Баден-Вюртемберг: KM#314 'German States Subject: Baden[-Württemberg]'
    ("germany", "commemorative", 7): "KM# 314",
    # 2014 Нижняя Саксония: KM#334 'German States Subject: Lower Saxony'
    ("germany", "commemorative", 8): "KM# 334",
    # 2015 Гессен: KM#336 'German States Subject: Hessen'
    ("germany", "commemorative", 9): "KM# 336",
    # 2016 Саксония: KM#347 'German States - Saxony, Dresden'
    ("germany", "commemorative", 10): "KM# 347",
    # 2017 Рейнланд-Пфальц: KM#356 'German States - Rheinland-Pfalz'
    ("germany", "commemorative", 11): "KM# 356",
    # 2018 Берлин: KM#367 'German States - Berlin' (DB подтверждает две монеты
    # 2018: Берлин + Шмидт)
    ("germany", "commemorative", 12): "KM# 367",
    # Тематические:
    # 2007 Римский договор: KM#259 '50th Anniversary Treaty of Rome'
    ("germany", "commemorative", 16): "KM# 259",
    # 2009 10 лет ЭВС: KM#277 'EMU, 10th Anniversary'
    ("germany", "commemorative", 17): "KM# 277",
    # 2012 10 лет наличному обращению евро: KM#306 'Euro coinage, 10th'
    ("germany", "commemorative", 18): "KM# 306",
    # 2013 Елисейский договор 50 лет: KM#315 'Fiftieth Anniversary of the Elysée'
    ("germany", "commemorative", 19): "KM# 315",
    # 2015 объединение Германии 25 лет: KM#337 '25th Anniversary of German Unity'
    ("germany", "commemorative", 20): "KM# 337",
    # 2015 флаг ЕС 30 лет: KM#339 '30th Anniversary of the European Flag'
    ("germany", "commemorative", 21): "KM# 339",
    # 2018 Гельмут Шмидт 100 лет: KM#366 '100th Birthday - Helmut Schmidt'
    ("germany", "commemorative", 22): "KM# 366",
    # НЕ заполнены: #13 Бранденбург 2020, #14 Саксония-Анхальт 2021, #15 Тюрингия
    # 2022, #23-30 (2019-2026), #34/#35/#38/#42 (англ. дубликаты 2019-2020) —
    # SCOWC по Германии заканчивается 2018 (KM#367). Ожидание OCR UWC.

    # === GREECE ===
    # 2004 Олимпиада: KM#209 '2004 Olympics'
    ("greece", "commemorative", 0): "KM# 209",
    # 2007 Римский договор: KM#216 '50th Anniversary - Treaty of Rome'
    ("greece", "commemorative", 1): "KM# 216",
    # 2009 10 лет ЭВС: KM#227 'European Monetary Union, 10th'
    ("greece", "commemorative", 2): "KM# 227",
    # 2010 Марафон 2500 лет: KM#236 'Battle of Marathon, 2500th'
    ("greece", "commemorative", 3): "KM# 236",
    # 2011 Специальные Олимпийские игры: KM#239 'Special Olympics - Athens'
    ("greece", "commemorative", 4): "KM# 239",
    # 2012 10 лет наличному обращению евро: KM#245 'Euro coinage, 10th'
    ("greece", "commemorative", 5): "KM# 245",
    # 2013 Платоновская академия 2400 лет: KM#252 'Obv: Plato, head left'
    # (прямое совпадение: Платон на аверсе)
    ("greece", "commemorative", 6): "KM# 252",
    # 2013 Крит 100 лет: KM#253 'Subject: 1913 Revolution' — elimination:
    # единственная вторая монета 2013 (тираж 750 000), воссоединение Крита = 1913
    ("greece", "commemorative", 7): "KM# 253",
    # 2014 Эль Греко 400 лет: KM#259 'Obv: Dominikos Theotokopoulos'
    # (полное имя Эль Греко; компактная запись SCOWC без тиража)
    ("greece", "commemorative", 8): "KM# 259",
    # 2014 Ионические острова 150 лет: KM#269 'Incorporation of Ionian Islands
    # the Heptanese' (web-проверка: eurocoinscatalog/coinsbook = KM#269, тираж
    # 750 000; KM#260 в SCOWC — дублирующая аномалия compact-списка)
    ("greece", "commemorative", 9): "KM# 269",
    # 2015 Спиридон Луис 75 лет: KM#271 'Death of Spyridon Louis'
    ("greece", "commemorative", 10): "KM# 271",
    # 2015 флаг ЕС 30 лет: KM#272 '30th Anniversary - European Flag'
    ("greece", "commemorative", 11): "KM# 272",
    # 2016 Митропулос 120 лет: KM#280 'Birth of Dimitri Mitropoulos'
    ("greece", "commemorative", 12): "KM# 280",
    # 2016 монастырь Аркади 150 лет: KM#281 'Siege of Monastery of Arkadi'
    ("greece", "commemorative", 13): "KM# 281",
    # НЕ заполнены: #14-24 (2017-2022) и англ. дубликаты #25/#31/#34/#35/#37-40 —
    # SCOWC по Греции заканчивается 2016 (KM#281). Ожидание OCR UWC.

    # === ITALY (€2; SCOWC стр. 748-750; тиражи сверены с notes reference) ===
    # 2004 ВПП: KM#237 'World Food Program globe', тираж 16,000,000 = notes ✓
    ("italy", "commemorative", 0): "KM# 237",
    # 2005 Конституция ЕС (1 год): KM#245 'Europa holding open book on bull', 18,000,000 ✓
    ("italy", "commemorative", 1): "KM# 245",
    # 2006 Турин: KM#246 'Torino Winter Olympics, Skier', 40,000,000 ✓
    ("italy", "commemorative", 2): "KM# 246",
    # 2007 Римский договор: KM#311 'Open treaty', 5,000,000 ✓
    ("italy", "commemorative", 3): "KM# 311",
    # 2008 Права человека: KM#301 'Declaration of Rights, nude figures';
    # расхождение тиража: reference 2.5M vs SCOWC 5M — тема/год уникальны
    ("italy", "commemorative", 4): "KM# 301",
    # 2009 Брайль: KM#310 'Hand reading book in braille font'
    ("italy", "commemorative", 5): "KM# 310",
    # 2009 ЭВС 10 лет: KM#312 'Stick figure and Euro symbol'
    ("italy", "commemorative", 6): "KM# 312",
    # 2010 Кавур: KM#328 'Camillo Benso Count of Cavour, Bust';
    # reference 3,941,000 vs SCOWC 4,000,000 (округление)
    ("italy", "commemorative", 7): "KM# 328",
    # 2011 Рисорджименто: KM#338 'Three banners', 10,000,000 ✓
    ("italy", "commemorative", 8): "KM# 338",
    # 2012 Пасколи: KM#355 'Giovanni Pascoli, 100th Anniversary of Death'
    ("italy", "commemorative", 9): "KM# 355",
    # 2012 наличные евро 10 лет: KM#350 'Eurocoinage, 10th'
    ("italy", "commemorative", 10): "KM# 350",
    # 2013 Верди: KM#357 'Verdi bust facing', 10,000,000
    ("italy", "commemorative", 11): "KM# 357",
    # 2013 Боккаччо: KM#358 'Boccaccio head facing', 10,000,000
    # (у Ватикана тоже есть KM#358 — межстрановая коллизия номеров нормальна)
    ("italy", "commemorative", 12): "KM# 358",
    # 2014 Карабиньери: KM#367 'Carabinieri'; в SCOWC '150th' — опечатка SCOWC,
    # фактически 1814-2014 = 200 лет (DB + англ. дубликат #28 подтверждают)
    ("italy", "commemorative", 13): "KM# 367",
    # 2014 Галилей: KM#377 'Obv: Galileo Galilei' (компактная запись без subject)
    ("italy", "commemorative", 14): "KM# 377",
    # 2015 EXPO Милан: KM#380 '2015 World Exhibition - Milan, Expo logo'
    ("italy", "commemorative", 15): "KM# 380",
    # 2015 Данте: KM#381 '750th Anniversary - Birth of Dante Alighieri'
    ("italy", "commemorative", 16): "KM# 381",
    # 2015 флаг ЕС: KM#382 'European Flag as symbol of Union'
    ("italy", "commemorative", 17): "KM# 382",
    # 2016 Донателло: KM#393 '550th - Death of Donatello Bardi, head of David'
    ("italy", "commemorative", 18): "KM# 393",
    # 2016 Плавт: KM#392 '2200th Anniversay - Death of Titus Maccius Plautus';
    # years='2200' в reference — порча '2200 лет' (Плавт умер 184 до н.э.);
    # предупреждение о годах ожидаемо и не блокирует
    ("italy", "commemorative", 19): "KM# 392",
    # 2017 Собор Святого Марка: KM#411 '400th Anniversary of Completion of
    # St. Mark's Basilica in Venice' (стр. 750 ITALY; не путать с Vatican DINER KM#411)
    ("italy", "commemorative", 20): "KM# 411",
    # НЕ заполнены: #21 Ливий (в SCOWC нет €2 Ливия — совпадения 'Livi' ложные,
    # из 'Living' в JE-таблице Израиля), #22-24 (2018-2019), англ. дубликаты
    # #26/#27/#36/#38/#40/#43 — SCOWC по Италии заканчивается 2017 (KM#411).

    # === SAN MARINO (€2; SCOWC стр. 1228-1230; тиражи сверены) ===
    # 2004 Боргези: KM#467 'Rev: Bartolomeo Borghesi', 110,000 ✓
    ("sanmarino", "commemorative", 0): "KM# 467",
    # 2005 Галилей: KM#469 'Galileo Galilei at telescope', 130,000 ✓
    # (DB-тема 'World Year of Physics 2005' — свободная формулировка; дизайн = Галилей)
    ("sanmarino", "commemorative", 1): "KM# 469",
    # 2006 Колумб: KM#478 'Christopher Columbus, 500th Anniversary of Death', 120,000 ✓
    ("sanmarino", "commemorative", 2): "KM# 478",
    # 2007 Гарибальди: KM#481 'Giuseppe Garibaldi, 200th Anniversary of Birth', 130,000 ✓
    ("sanmarino", "commemorative", 3): "KM# 481",
    # 2008: KM#487 'European Year of Intercultural Dialogue', 130,000 = notes ✓;
    # series reference 'Европейский день языков' — неточность DB-лейбла;
    # тираж/год/страна однозначно (единственный €2 Сан-Марино 2008)
    ("sanmarino", "commemorative", 4): "KM# 487",
    # 2009 творчество и инновации: KM#490 'Chemical flasks and book'
    ("sanmarino", "commemorative", 5): "KM# 490",
    # 2010 Боттичелли: KM#494 'Sandra [Sandro] Botticeli, 500th of Death', 130,000 ✓
    ("sanmarino", "commemorative", 6): "KM# 494",
    # 2011 Вазари: KM#500 'Hgiorgio [Giorgio] Vasari, 500th of Birth', 130,000 ✓
    ("sanmarino", "commemorative", 7): "KM# 500",
    # 2012 наличные евро 10 лет: KM#519 'Obv: Euro symbol', 125,000 ✓
    ("sanmarino", "commemorative", 8): "KM# 519",
    # 2013 Пинтуриккьо: KM#294 'Obv: Building' — аномалия нумерации SCOWC
    # (после KM#519); web-проверка (Foronum; перекрёст Schön#522/KM#294) +
    # elimination: единственный €2 Сан-Марино 2013; notes reference 115,000
    ("sanmarino", "commemorative", 9): "KM# 294",
    # 2014 Брамантино: KM#296 'Obv: Donato Bramante' (прямое совпадение дизайна)
    ("sanmarino", "commemorative", 10): "KM# 296",
    # 2014 Пуччини: KM#295 'Obv: Giacomo Puccini' (прямое совпадение дизайна)
    ("sanmarino", "commemorative", 11): "KM# 295",
    # НЕ заполнены: #12-15 (2015-2016), англ. дубликаты #16-29 —
    # SCOWC по Сан-Марино заканчивается 2014 (KM#296).

    # === VATICAN CITY (€2; SCOWC стр. 1475-1480) ===
    # 2004 75 лет государства: KM#358 '75th Anniversary of the Founding of the
    # Vatican City State, St. Peter's Square 1929-2004', 85,000 ✓
    # (у Италии тоже KM#358 = Боккаччо — межстрановая коллизия нормальна)
    ("vatican", "commemorative", 0): "KM# 358",
    # 2005 WYD Кёльн (20-й): KM#374 'World Youth Day, Cologne Cathedral' (компакт.)
    ("vatican", "commemorative", 1): "KM# 374",
    # 2006 швейцарская гвардия: KM#394 'Swiss guards, 500th', ND(2006) 100,000 ✓
    ("vatican", "commemorative", 2): "KM# 394",
    # 2007 Бенедикт XVI 80 лет: KM#399 'Pope Benedict's 80th Birthday', 100,000 ✓
    ("vatican", "commemorative", 3): "KM# 399",
    # 2008 апостол Павел: KM#404 'St. Paul being blinded on rearing horse',
    # ND(2008) 106,084 ✓ (DB: 'The Year of Saint Paul')
    ("vatican", "commemorative", 4): "KM# 404",
    # 2009 астрономия: KM#410 'International Year of Astronomy', 100,000;
    # notes reference '106,084' — копия от #4 (ошибка DB), тема прямая
    ("vatican", "commemorative", 5): "KM# 410",
    # 2010 год священника: KM#420 'Year of the Priest', 115,000 ✓
    ("vatican", "commemorative", 6): "KM# 420",
    # 2011 WYD Мадрид (26-й): KM#426 '26th World Youth Day', 98,000 ✓
    ("vatican", "commemorative", 7): "KM# 426",
    # 2012 VII встреча семей: KM#435 '7th World Meeting of Families';
    # тираж reference 115,000 vs SCOWC 89,000 — тема прямая и уникальна
    ("vatican", "commemorative", 8): "KM# 435",
    # 2013 Sede Vacante: KM#447 'Arms of Cardinal Tarciscio Bertone' (прямое)
    ("vatican", "commemorative", 9): "KM# 447",
    # 2013 WYD Рио (28-й): KM#446 'World Youth Day - Rio, 5 youth below Christ'
    ("vatican", "commemorative", 10): "KM# 446",
    # 2014 Берлинская стена: KM#463 'Fall of the Berlin Wall, 25th' (компакт.)
    ("vatican", "commemorative", 11): "KM# 463",
    # НЕ заполнены: #12-16 (2015-2017), англ. дубликаты #17-28 —
    # SCOWC по Ватикану заканчивается 2014 (KM#463). Ожидание OCR UWC.

    # === SLOVENIA (€2; SCOWC [2 EURO] x9; subjects сверены с JSON/raw text/DB) ===
    # 2007 Римский договор: KM#106 'Treaty of Rome, 50th Anniversary'
    ("slovenia", "commemorative", 0): "KM# 106",
    # 2008 Трубар 500 лет: KM#80 '500th Anniversary Birth of Primoz Tubar'
    # (Tubar = Trubar — артефакт лигатуры в извлечении)
    ("slovenia", "commemorative", 1): "KM# 80",
    # 2009 ЭВС 10 лет: KM#82 'European Monetary Union, 10th'
    ("slovenia", "commemorative", 2): "KM# 82",
    # 2010 Ботанический сад Любляны 200 лет: KM#94 'Ljubljana Botanical Gardens, 200th'
    ("slovenia", "commemorative", 3): "KM# 94",
    # 2011 Франц Розман-Стане 100 лет: KM#100 'Franc Razman, 100th Anniversary of Birth'
    # (Razman = Rozman; DB: 'Franc Rozman-Stane')
    ("slovenia", "commemorative", 4): "KM# 100",
    # 2012 наличные евро 10 лет: KM#107 'Euro Coinage, 10th Anniversary'
    ("slovenia", "commemorative", 5): "KM# 107",
    # 2013 Постойна-Яма 800 лет: KM#112 '800th Anniversary of Postojna Cave'
    ("slovenia", "commemorative", 6): "KM# 112",
    # 2014 Барбара Цилле́ 600 лет коронации: KM#117 (пустой subject в JSON; raw text
    # 'Obv: Barbara von Celje' — коронация Барбары Цилле́; единственный €2 Словении 2014)
    ("slovenia", "commemorative", 7): "KM# 117",
    # НЕ заполнены: #8-17 (2015-2022) + англ. дубликаты #18/#19 — SCOWC по Словении
    # заканчивается 2014 (KM#117). Группы [3 EURO]/[30 EURO]/[100 EURO] — аномалия
    # каталога (у Словении нет таких номиналов памятных €), темы не пересекаются.

    # === PORTUGAL (€2; SCOWC [2 EURO] x22; spillover POLAND->PORTUGAL исправлен) ===
    # оборотные копейки: KM#740 = 1 cent, KM#741 = 2 cents — один дизайн типа
    # 2002-2014+ (mint sets MS32 2002 'KM#740-747', PS51 2008 'KM#740-742, 763-767')
    ("portugal", "circulating", 0): "KM# 740",
    ("portugal", "circulating", 1): "KM# 741",
    # 2007 Римский договор: KM#771 '50th Anniversary Treaty of Rome'
    ("portugal", "commemorative", 0): "KM# 771",
    # 2007 Председательство Португалии в ЕС: KM#772 'European Union President'
    ("portugal", "commemorative", 1): "KM# 772",
    # 2008 Права человека 60 лет: KM#784 'Declaration of Human Rights, 60th'
    ("portugal", "commemorative", 2): "KM# 784",
    # 2009 Португалоязычные игры: KM#786 'Lusofonia Games' (порядок важен:
    # reference #3 -> 786, #4 -> 785 — не по порядку номеров!)
    ("portugal", "commemorative", 3): "KM# 786",
    # 2009 ЭВС 10 лет: KM#785 'European Monetary Union, 10th'
    ("portugal", "commemorative", 4): "KM# 785",
    # 2010 Португальская Республика 100 лет: KM#796 'Portuguese Republic, 100th'
    ("portugal", "commemorative", 5): "KM# 796",
    # 2011 Фернан Мендеш Пинту 500 лет: KM#804 'Fernão Mendes Pinto, 500th'
    ("portugal", "commemorative", 6): "KM# 804",
    # 2012 Гимарайнш — культурная столица Европы: KM#813 'Guimarães, European Cultural Capital'
    ("portugal", "commemorative", 7): "KM# 813",
    # 2012 наличные евро 10 лет: KM#812 'Euro circulation, 10th Anniversary'
    ("portugal", "commemorative", 8): "KM# 812",
    # 2013 Башня Клеригуш 250 лет: KM#848 '250th Anniversary of Clerigos Tower'
    ("portugal", "commemorative", 9): "KM# 848",
    # НЕ заполнены: англ. дубликаты #13/14/19/22/23/24/27 (2018-2021) — SCOWC по
    # Португалии заканчивается 2017 (KM#873). #10-12 уже заполнены авто-матчером.

    # === SPAIN (€2; SCOWC [2 EURO] x19; raw text сверен для всех спорных) ===
    # 2005 Дон Кихот 400 лет: KM#1063 'Stylized figure of Don Quixote', тираж
    # 8,000,000 = notes reference ТОЧНО ✓
    ("spain", "commemorative", 0): "KM# 1063",
    # 2007 Римский договор: KM#1130 '50th Anniversary Treaty of Rome', 7,935,000 ≈ 8M ✓
    ("spain", "commemorative", 1): "KM# 1130",
    # 2009 ЭВС 10 лет: KM#1142.1 'European Monetary Unit, 10th Anniversary' — основной
    # вариант «Small Stars» (.2 «Large Stars» — редкая разновидность, не основной тип)
    ("spain", "commemorative", 2): "KM# 1142.1",
    # 2010 Кордова: KM#1152 'Cordoba - UNESCO'
    ("spain", "commemorative", 3): "KM# 1152",
    # 2011 Альгамбра/Хенералифе/Альбасин: KM#1184 'UNESCO Heritage', ~7.9M ≈ 8M ✓
    ("spain", "commemorative", 4): "KM# 1184",
    # 2012 наличные евро 10 лет: KM#1252 'Euro coinage, 10th'
    ("spain", "commemorative", 5): "KM# 1252",
    # 2012 Кафедральный собор Бургоса: KM#1254 'Burgos Cathedral'
    ("spain", "commemorative", 6): "KM# 1254",
    # 2013 Монастырь Эскориал: KM#1305 (raw text: San Lorenzo del Escorial)
    ("spain", "commemorative", 7): "KM# 1305",
    # 2014 Парк Гуэль (Гауди): KM#1306 (raw text: Park Güell / Gaudí)
    ("spain", "commemorative", 8): "KM# 1306",
    # 2014 передача трона Хуаном Карлосом I Филиппу VI: KM#1325 (raw text: головы
    # Хуана Карлоса и Филиппа, тираж 12,000,000)
    ("spain", "commemorative", 9): "KM# 1325",
    # 2015 флаг ЕС 30 лет: KM#1338 '30th Anniversary' (raw text: флаг ЕС)
    ("spain", "commemorative", 10): "KM# 1338",
    # 2015 Альтамира: KM#1337 'UNESCO World' (raw text: бизон пещерной росписи, 8M ✓)
    ("spain", "commemorative", 11): "KM# 1337",
    # 2016 Сеговия (древний город и акведук): KM#1375 'UNESCO World' — SCOWC датировал
    # 2015, но web-проверка (eurocoinscatalog: KM#1375 = Segovia = 2016; тираж
    # 3,400,000 = notes reference ТОЧНО) подтверждает 2016; предупреждение о годах —
    # ложное срабатывание (анонс BOE сентябрь 2015, чеканка 29.02.2016)
    ("spain", "commemorative", 12): "KM# 1375",
    # НЕ заполнены: #13-18 (2017-2021: Астурия, Филипп VI, Сантьяго, Авила, Арагон,
    # Толедо) + англ. дубликаты #20/#25 — SCOWC по Испании заканчивается KM#1375.

    # === SLOVAKIA (€2; SCOWC [2 EURO] x7; raw text сверен для KM#128/134) ===
    # 2009 Бархатная революция 20 лет: KM#107 'Freedom, 17 November 1989, 20th'
    ("slovakia", "commemorative", 0): "KM# 107",
    # 2009 ЭВС 10 лет: KM#103 'EMU 10th Anniversary'
    ("slovakia", "commemorative", 1): "KM# 103",
    # 2011 Вишеградская группа 20 лет: KM#114 'Visegrad Group, 20th Anniversary'
    ("slovakia", "commemorative", 2): "KM# 114",
    # 2012 наличные евро 10 лет: KM#120 'Euro coinage, 10th Anniversary'
    ("slovakia", "commemorative", 3): "KM# 120",
    # 2013 Кирилл и Мефодий 1150 лет: KM#128 (пустой subject в JSON; raw text
    # 'Obv: Saints Cyril and Methodius', 2013, тираж 1,000,000)
    ("slovakia", "commemorative", 4): "KM# 128",
    # 2014 вступление Словакии в ЕС 10 лет: KM#134 'Slovakia's entry into the European
    # Union, 10th Anniversary' (raw text; формулировка reference = тот же subject)
    ("slovakia", "commemorative", 5): "KM# 134",
    # НЕ заполнены: #6-14 (2015-2022) + англ. дубликаты #15/#17 — SCOWC по Словакии
    # заканчивается 2014 (KM#134). KM#102 (2009-2014, пустой subject) — оборотный тип.

    # === FRANCE (€2; SCOWC стр. 546; subjects сверены с JSON France '2 EURO' x18) ===
    # 2007 Римский договор: KM#1460 'Treaty of Rome 50th Anniversary'
    ("france", "commemorative", 0): "KM# 1460",
    # 2008 Председательство Франции в ЕС: KM#1459 'European Union Presidency'
    # (KM#1542 '5th Republic, 50th Anniversary' — вторая монета 2008, не наша тема)
    ("france", "commemorative", 1): "KM# 1459",
    # 2009 ЭВС 10 лет: KM#1590 'EMU 10th Anniversary'
    ("france", "commemorative", 2): "KM# 1590",
    # 2010 воззвание де Голля «Ко всем французам» 18 июня 70 лет:
    # KM#1676 '70th Anniversary, June 18th Appeal'
    ("france", "commemorative", 3): "KM# 1676",
    # 2011 День музыки во Франции 30 лет: KM#1789 'International Music Day, 30th'
    ("france", "commemorative", 4): "KM# 1789",
    # 2012 аббат Пьер 100 лет со дня рождения: KM#1894 'abbé Pierre, 100th anniversary of Birth'
    ("france", "commemorative", 5): "KM# 1894",
    # 2012 наличные евро 10 лет: KM#1846 'Euro coinage, 10th Anniversary'
    ("france", "commemorative", 6): "KM# 1846",
    # 2013 Франко-германская дружба 50 лет: KM#2094 'French-German Friendship, 50th'
    ("france", "commemorative", 7): "KM# 2094",
    # 2013 Пьер де Кубертен 150 лет со дня рождения: KM#2102 'Pierre de Coubertin 150th'
    ("france", "commemorative", 8): "KM# 2102",
    # НЕ заполнены: англ. дубликаты #13/14/17/19/20/23/24/25/27 (2017-2021) —
    # SCOWC по Франции заканчивается 2016 (KM#2281). #9-12 уже заполнены ранее.

    # === PRE-1900: новый том SCOWC 1801-1900 (распарсен в раунде 9) ===
    # Композитные типовые записи оборота: годы записи = ТОЧНОЕ объединение годов
    # кандидатов из обоих томов (1801-1900 + 1901-2000); тиражи сверены по raw text.
    # 2 стотинки 1881/1901/1912: KM#1 (1881, новый том, тираж 4,996,345 = точная
    # нижняя граница диапазона reference) + KM#23.1 (1901) + KM#23.2 (1912), старый том
    ("bulgaria", "circulating", 3): "KM# 1; KM# 23.1; KM# 23.2",
    # 2,5 стотинки 1888: KM#8 '2-1/2 STOTINKI' нейзильбер (Copper-Nickel),
    # тираж 11,646,666 = ТОЧНОЕ совпадение с reference
    ("bulgaria", "circulating", 4): "KM# 8",
    # 5 стотинок 1881/1888/1906/1912-13/1917: KM#2 (1881) + KM#9 (1888), новый том
    # + KM#24 (1906,1912,1913) + KM#24a (1917), старый том
    ("bulgaria", "circulating", 6): "KM# 2; KM# 9; KM# 24; KM# 24a",
    # 10 стотинок: KM#3 (1881) + KM#10 (1888), новый том + KM#25 + KM#25a, старый том
    ("bulgaria", "circulating", 8): "KM# 3; KM# 10; KM# 25; KM# 25a",
    # 20 стотинок 1888/1906/1912-13/1917: KM#11 (1888, новый том — типа 1881 НЕТ,
    # что точно соответствует годам записи) + KM#26 + KM#26a, старый том
    ("bulgaria", "circulating", 10): "KM# 11; KM# 26; KM# 26a",
    # 50 стотинок 1883/1891/1910/1912-13/1916/1937: KM#6 (1883) + KM#12 (1891),
    # новый том + KM#27 (1910) + KM#30 (1912,1913,1916) + KM#46 (1937), старый том
    ("bulgaria", "circulating", 12): "KM# 6; KM# 12; KM# 27; KM# 30; KM# 46",
    # CANADA ½ цента 1861/1864 = композит ДВУХ провинций (оба тиража точные):
    # New Brunswick KM#5 'HALF CENT' 1861 бронза, тираж 222,800 (точная нижняя
    # граница); Nova Scotia KM#7 'HALF CENT' 1861+1864 бронза, тиражи по 400,000
    # (точная верхняя граница). Третий HALF CENT в томе — США Draped Bust (не наш случай)
    ("canada", "circulating", 4): "KM# 5; KM# 7",
    # ALGERIA 5 asper 1839 = AH1255: KM#85 '5 ASPER/KHARUBA' (биллон), даты
    # AH1250-1257 включают AH1255; подраздел «FRENCH COLONIAL / Abdel Kader»
    # совпадает с image reference '5_Asper_-_Abdel_Kader_-_1255_(1839)'.
    # KM#71 '5 ASPER' (AH1237-1244, регентство) — НЕ подходит (нет AH1255)
    ("algeria", "circulating", 0): "KM# 85",

    # === ROUND 10: USA кварталы штатов / ATB-парки (NACAP; тиражи сверены с notes reference) ===
    # Кварталы штатов — продолжение заполненной последовательности
    # (Nevada=382, Nebraska=383, Colorado=384 → ND/SD):
    # North Dakota 2006: KM#385 (NACAP p118, 2006P/D/S)
    ("usa", "circulating", 50): "KM# 385",
    # South Dakota 2006: KM#386
    ("usa", "circulating", 51): "KM# 386",
    # U.S. Virgin Islands 2009: KM#449 (тиражи 41,000,000/41,000,000 = ТОЧНО с reference)
    ("usa", "circulating", 66): "KM# 449",
    # Hot Springs National Park 2010: KM#469 (raw text 'Hot Springs, Ark.' p121; parsed
    # subject испорчен заголовком секции; тиражи 35,600,000/34,000,000 = ТОЧНО с range 34.0-35.6M)
    ("usa", "circulating", 68): "KM# 469",
    # Grand Canyon 2010: KM#472 (34.8M/35.4M ТОЧНО); Mount Hood 2010: KM#473 (34.4M ТОЧНО;
    # в NACAP 'National Park' — тот же парк, что reference 'National Forest')
    ("usa", "circulating", 71): "KM# 472",
    ("usa", "circulating", 72): "KM# 473",
    # Glacier 2011: KM#495; Olympic 2011: KM#496
    ("usa", "circulating", 74): "KM# 495",
    ("usa", "circulating", 76): "KM# 496",
    # El Yunque 2012: KM#519; Acadia 2012: KM#521; Denali 2012: KM#523
    ("usa", "circulating", 78): "KM# 519",
    ("usa", "circulating", 80): "KM# 521",
    ("usa", "circulating", 82): "KM# 523",
    # Perry's Victory 2013: KM#543 (107.8M/131.6M ТОЧНО); Great Basin 2013: KM#544;
    # Fort McHenry 2013: KM#545 (120M/151.4M ТОЧНО)
    ("usa", "circulating", 84): "KM# 543",
    ("usa", "circulating", 85): "KM# 544",
    ("usa", "circulating", 86): "KM# 545",
    # Shenandoah 2014: KM#567; Arches 2014: KM#568; Great Sand Dunes 2014: KM#569
    ("usa", "circulating", 89): "KM# 567",
    ("usa", "circulating", 90): "KM# 568",
    ("usa", "circulating", 91): "KM# 569",
    # Ellis Island 2017: KM#656 'Ellis Island (Statue of Liberty National Monument)'
    # (NACAP p128, 2017P/D/S; usmint.gov: 39-й квартал ATB-программы, релиз 30.08.2017)
    ("usa", "circulating", 93): "KM# 656",
    # НЕ заполнены: #92 ('National Park' 2014-2021 — композитный стаб), #94
    # (Washington Crossing the Delaware 2021) и #95-104 (женские кварталы 2022-23) —
    # нет локальных источников (NACAP заканчивается 2018; в SCOWC 2001+ USA-кварталов
    # после 2019 нет).

    # USA commemorative (диапазоны тиражей OpenNumismat = тиражи P/D NACAP):
    ("usa", "commemorative", 74): "KM# 449",   # USVI 2009 (41M ТОЧНО)
    ("usa", "commemorative", 79): "KM# 469",   # Hot Springs 2010 (34.0-35.6M ТОЧНО)
    ("usa", "commemorative", 81): "KM# 470",   # Yellowstone 2010 (33.6-34.8M ТОЧНО)
    ("usa", "commemorative", 82): "KM# 471",   # Yosemite 2010 (34.8-35.2M ТОЧНО)
    ("usa", "commemorative", 84): "KM# 472",   # Grand Canyon 2010 (34.8-35.4M ТОЧНО)
    ("usa", "commemorative", 85): "KM# 473",   # Mount Hood 2010 (34.4M ТОЧНО)
    ("usa", "commemorative", 102): "KM# 522",  # Hawaii Volcanoes 2012 (46.2-78.6M ТОЧНО)
    ("usa", "commemorative", 111): "KM# 543",  # Perry's Victory 2013 (107.8-131.6M ТОЧНО)
    ("usa", "commemorative", 113): "KM# 545",  # Fort McHenry 2013 (120-151.4M ТОЧНО)
    # Shenandoah/Arches/Sand Dunes 2014: тиражи NACAP расходятся с OpenNumismat на ~390K
    # (различие источников), но имя+год уникальны и не неоднозначны:
    ("usa", "commemorative", 121): "KM# 567",  # Shenandoah 2014
    ("usa", "commemorative", 122): "KM# 568",  # Arches 2014
    ("usa", "commemorative", 123): "KM# 569",  # Great Sand Dunes 2014
    ("usa", "commemorative", 124): "KM# 570",  # Everglades 2014 (тиража в reference нет)

    # === ROUND 10: SSSR (SCOWC 1901-2000, раздел RUSSIA; raw text сверен полностью) ===
    # 50 копеек 1924-1927: Y#89.1 (1924, LMD+Лондон, 'Rev: Blacksmith at anvil' = reference
    # «реверс — кузнец», серебро 900, тиражи 26.5M/40M) + Y#89.2 (1925-1927 LMD) — ТОЧНОЕ
    # объединение годов; конвенция как у circulating#18 'Y# 90.1; Y# 90.2' (рубль 1924)
    ("sssr", "circulating", 17): "Y# 89.1; Y# 89.2",
    # 50 копеек 1967 «50 лет Советской власти»: Y#139 (ND(1967), '50th Anniversary of
    # Revolution', реверс — Ленин с поднятой рукой; тираж 49,789,000)
    ("sssr", "commemorative", 4): "Y# 139",
    # 1 рубль 1970 «100 лет со дня рождения В. И. Ленина»: Y#141 (ND(1970), 'Centennial of
    # Lenin's Birth', тираж 99,889,000)
    ("sssr", "commemorative", 6): "Y# 141",
    # 1 рубль 1982 «60 лет образования СССР»: Y#190.1 (ND(1982), '60th Anniversary of the
    # Soviet Union', тираж 1,921,000) + Y#190.2 (proof restrike, гурт 1988.N.)
    ("sssr", "commemorative", 17): "Y# 190.1; Y# 190.2",
    # А. Навои 550 лет со дня рождения: Y#260 ('550th Anniversary - Birth of Alisher Navoi',
    # 1991, тираж 2,150,000)
    ("sssr", "commemorative", 58): "Y# 260",
    # П. Н. Лебедев 125 лет со дня рождения: Y#261 ('125th Anniversary - Birth of P. N. Lebedev')
    ("sssr", "commemorative", 59): "Y# 261",
    # С. С. Прокофьев 100 лет со дня рождения: Y#263.1 ('100th Birthday of Sergey Prokofiev',
    # 2,150,000) + Y#263.2 (разновидность с ошибкой «death date 1952», Rare) — конвенция .1;.2
    ("sssr", "commemorative", 60): "Y# 263.1; Y# 263.2",
    # Махтумкули (туркменский поэт): Y#283 ('Turkman Poet Makhtumkuli', 1991, 2,150,000)
    ("sssr", "commemorative", 61): "Y# 283",
    # К. В. Иванов (чувашский поэт) 100 лет со дня рождения: Y#282 ('K.B. Ivanov' — опечатка
    # SCOWC, B вместо V; идентичность подтверждена внешними источниками: чувашский поэт
    # К. В. Иванов, 1991, тираж 3,150,000)
    ("sssr", "commemorative", 62): "Y# 282",
    # Низами Гянджеви 850 лет со дня рождения: Y#284 ('850th Anniversary - Birth of Nizami
    # Gyanzhevi - Poet', 1991, 2,200,000) — reference «Н. Гянджеви» = Низами Гянджеви
    ("sssr", "commemorative", 63): "Y# 284",
    # XXV Олимпиада Барселона 1992 (6 монет, proof 250,000; реверсы — виды спорта):
    # Бег → Y#302 'Runners'; Прыжки в длину → Y#300 'Broad jumpers'; Борьба → Y#289
    # 'Wrestlers'; Штанга → Y#299 'Weight lifters'; Велосипед → Y#291 'Cyclist and charioteer';
    # Метание копья → Y#290 'Javelin throwers'
    ("sssr", "commemorative", 64): "Y# 302",
    ("sssr", "commemorative", 65): "Y# 300",
    ("sssr", "commemorative", 66): "Y# 289",
    ("sssr", "commemorative", 67): "Y# 299",
    ("sssr", "commemorative", 68): "Y# 291",
    ("sssr", "commemorative", 69): "Y# 290",
}

# === ОТЛОЖЕННАЯ ОЧИСТКА (после заполнения; загрязнённые авто-мультирефы) ===
# italy #25 (Пасколи, англ.) 'KM# 251; KM# 350; KM# 355' -> 'KM# 355'
# italy #28 (Карабиньери, англ.) 'KM# 251; KM# 367; KM# 377' -> 'KM# 367'
# italy #29 (Брайль, англ.) 'KM# 251; KM# 310; KM# 312' -> 'KM# 310'
# italy #30 (Верди, англ.) 'KM# 251; KM# 357; KM# 358' -> 'KM# 357'
# sanmarino #20 (Брамантино, англ.) 'KM# 295; KM# 296' -> 'KM# 296'
# sanmarino #28 (Пуччини, англ.) 'KM# 295; KM# 296' -> 'KM# 295'
# vatican #20 (WYD Рио, англ.) 'KM# 389; KM# 446; KM# 447' -> 'KM# 446'
# vatican #26 (Sede vacante, англ.) 'KM# 389; KM# 446; KM# 447' -> 'KM# 447'
# + старые: finland #26/27/30-36/42/43, luxembourg #33, belgium ru/en дубли,
# finland circulating #3-6 (добавить KM#126/127/128/129).