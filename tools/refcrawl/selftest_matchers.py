# -*- coding: utf-8 -*-
"""Оффлайн-тесты парсеров commons_images.py (без API). Вывод — в UTF-8 файл."""
import io
import sys

sys.path.insert(0, r"E:\CoinDetailCompare\tools\refcrawl")
import commons_images as ci

out = io.StringIO()


def check(label, got, want):
    ok = "OK " if got == want else "FAIL"
    out.write(f"{ok} {label}: got={got!r} want={want!r}\n")


# words_to_number
check("words twenty five", ci.words_to_number("twenty five"), 25.0)
check("words fifty", ci.words_to_number("fifty"), 50.0)
check("words one", ci.words_to_number("one"), 1.0)
check("words half-penny (no nums)", ci.words_to_number("half penny"), None)

# parse_nominal
check("nominal 5 гривен", ci.parse_nominal("5 гривен"), (5.0, "hryvnia"))
check("nominal 1 гривна", ci.parse_nominal("1 гривна"), (1.0, "hryvnia"))
check("nominal 2 гривны", ci.parse_nominal("2 гривны"), (2.0, "hryvnia"))
check("nominal 50 копеек", ci.parse_nominal("50 копеек"), (50.0, "kopek"))
check("nominal 1 копейка", ci.parse_nominal("1 копейка"), (1.0, "kopek"))
check("nominal 25 центов", ci.parse_nominal("25 центов"), (25.0, "cent"))
check("nominal 1 цент", ci.parse_nominal("1 цент"), (1.0, "cent"))
check("nominal 1 доллар", ci.parse_nominal("1 доллар"), (1.0, "dollar"))
check("nominal euro 0,50", ci.parse_nominal("€0,50"), (0.5, "euro"))
check("nominal euro 2,00", ci.parse_nominal("€2,00"), (2.0, "euro"))
check("nominal 1 Złoty", ci.parse_nominal("1 Złoty"), (1.0, "zloty"))
check("nominal 1 rublей", ci.parse_nominal("1 рублей"), (1.0, "ruble"))

# parse_nominal — раунд 6: обратный евро, дроби, скобочные подсказки, лев/стотинка
check("nominal euro rev 0,01 €", ci.parse_nominal("0,01 €"), (0.01, "euro"))
check("nominal euro rev 2,00 €", ci.parse_nominal("2,00 €"), (2.0, "euro"))
check("nominal frac 1/2 копейки", ci.parse_nominal("1/2 копейки"), (0.5, "kopek"))
check("nominal paren poltinnik", ci.parse_nominal("1 полтинник (50 копеек)"), (50.0, "kopek"))
check("nominal paren chervonets", ci.parse_nominal("1 червонец (10 рублей)"), (10.0, "ruble"))
check("nominal lev 1 лев", ci.parse_nominal("1 лев"), (1.0, "lev"))
check("nominal lev 2 лева", ci.parse_nominal("2 лева"), (2.0, "lev"))
check("nominal lev 5 левов", ci.parse_nominal("5 левов"), (5.0, "lev"))
check("nominal stotinka 1 стотинка", ci.parse_nominal("1 стотинка"), (1.0, "stotinka"))
check("nominal stotinka 2,5 стотинки", ci.parse_nominal("2,5 стотинки"), (2.5, "stotinka"))
check("nominal stotinka 50 стотинок", ci.parse_nominal("50 стотинок"), (50.0, "stotinka"))
check("nominal 2 EUR", ci.parse_nominal("2 EUR"), (2.0, "euro"))
check("nominal karbovanets", ci.parse_nominal("200000 карбованцев"), (200000.0, "karbovanets"))

# denom_from_category — болгарские/евро категории
check("cat 1 lev coins", ci.denom_from_category("Category:1 lev coins"), (1.0, "lev"))
check("cat 50 stotinki coins", ci.denom_from_category("Category:50 stotinki coins"), (50.0, "stotinka"))

# canon_key — евро-канонизация (раунд 6)
check("canon 0,05 euro -> 5 cent", ci.canon_key(0.05, "euro"), (5, "cent"))
check("canon 0,01 euro -> 1 cent", ci.canon_key(0.01, "euro"), (1, "cent"))
check("canon 2 euro stays", ci.canon_key(2.0, "euro"), (2.0, "euro"))
check("canon 5 cent stays", ci.canon_key(5.0, "cent"), (5.0, "cent"))
check("canon 50 kopek stays", ci.canon_key(50.0, "kopek"), (50.0, "kopek"))

# normalize_years — years может быть списком (sssr)
check("norm years str", ci.normalize_years("1992-1993"), "1992-1993")
check("norm years list", ci.normalize_years([1992, 1993]), "1992, 1993")
check("norm years none", ci.normalize_years(None), "")

# loose-units (раунд 6): passthrough для неизвестных валют + не-год приоритет
check("loose cat 1 Apsar coins", ci.denom_from_category("Category:1 Apsar coins"), (1.0, "apsar"))
check("loose fname apsar", ci.denom_from_filename("Abkhazia 1 apsar Steel 2016 Bedia Cathedral b.png"), (1.0, "apsar"))
check("loose fname lek obverse", ci.denom_from_filename("1 lek of Albania in 2008 Obverse.png"), (1.0, "lek"))
check("loose year-only no unit", ci.denom_from_category("Category:Coins of X 1998"), (1998.0, None))
check("non-year preferred over year", ci.denom_from_category("Category:1992 100 rubles"), (100.0, "ruble"))
check("known unit wins over loose", ci.denom_from_category("Category:50 Stotinki coins"), (50.0, "stotinka"))
check("loose stopword rejected", ci.denom_from_filename("X 5 commemorative.png"), (5.0, None))

# даты AH/AD/BC — не номиналы (баг Algeria: '498 ad' из 'AH 498 (AD 1104-1105)')
check("AH/AD dates rejected", ci.denom_from_filename(
    "Dinar of Yusuf b. Tashufin, AH 498 (AD 1104-1105).jpg"), (1105.0, None))
check("AH stopword in loose unit", ci.denom_from_filename("Coin AH 3 abc.png"), (None, None))

# denom_from_category
check("cat 1 Hryvnia coins", ci.denom_from_category("Category:1 Hryvnia coins"), (1.0, "hryvnia"))
check("cat 50 kopeks coins", ci.denom_from_category("Category:50 kopeks coins"), (50.0, "kopek"))
check("cat Fifty-cent coins of Canada",
      ci.denom_from_category("Category:Fifty-cent coins of Canada"), (50.0, "cent"))
check("cat 1 penny coins", ci.denom_from_category("Category:1 penny coins"), (1.0, "penny"))
check("cat 2 Canadian dollars", ci.denom_from_category("Category:2 Canadian dollars"), (2.0, "dollar"))

# detect_side
check("side аверс", ci.detect_side("Монета 1 гривна аверс.jpg"), "obverse")
check("side реверс", ci.detect_side("Монета 1 гривна реверс.jpg"), "reverse")
check("side obverse en", ci.detect_side("2_hryvna_obverse_2021.jpg"), "obverse")
check("side reverse en", ci.detect_side("coin_reverse.jpg"), "reverse")
check("side obv short", ci.detect_side("1943_1_ruble_obv.jpg"), "obverse")
check("side none", ci.detect_side("ukraine_coin.jpg"), None)
check("side both markers -> None", ci.detect_side("Camada 1920 5 cents George V Obv and Rev1.jpg"), None)
check("side аверс и реверс -> None", ci.detect_side("монета аверс и реверс.jpg"), None)

# is_non_coin
check("noncoin giant toonie", ci.is_non_coin("Giant Toonie Monument Obverse Side.jpg"), True)
check("noncoin monument", ci.is_non_coin("1 Hryvnia monument in Donetsk.jpg"), True)
check("noncoin plain coin", ci.is_non_coin("1 Russian Ruble Obverse 2016.png"), False)

# extract_year
check("year 2021", ci.extract_year("coin_2021_obverse.jpg"), 2021)
check("year 1897", ci.extract_year(" nickel 1897 reverse.jpg"), 1897)
check("year none", ci.extract_year("ukraine_coin.jpg"), None)

# years_set
check("years range", sorted(ci.years_set("2018—2024")), list(range(2018, 2025)))
check("years list", sorted(ci.years_set("1991, 1996, 2003")), [1991, 1996, 2003])
check("years long range 1896—2026", sorted(ci.years_set("1896—2026"))[:2] + sorted(ci.years_set("1896—2026"))[-2:], [1896, 1897, 2025, 2026])
check("years range cap 200 (endpoints only)", sorted(ci.years_set("1700—2026")), [1700, 2026])

# is_commemorative (RR-guard + маркеры)
check("commem RR prefix", ci.is_commemorative("RR5009-0001 BU.png"), True)
check("commem RR lowercase", ci.is_commemorative("rr5109-0004 1 рубль серебро 1993 аверс.png"), True)
check("commem marker commemorative", ci.is_commemorative("1 hryvnia-Ukraine-(65 years of victory in WW2 commemorative).png"), True)
check("commem marker юбилейн", ci.is_commemorative("1 гривна 70 років Перемоги.jpg"), False)
check("plain coin not commem", ci.is_commemorative("1 Russian Ruble Obverse 2016.png"), False)

# denom_from_filename (RU by-side cats)
check("fname 1 Russian Ruble Obverse 2016", ci.denom_from_filename("1 Russian Ruble Obverse 2016.png"), (1.0, "ruble"))
check("fname 10 копеек России 2003 аверс", ci.denom_from_filename("10 копеек России, 2003, аверс.jpg"), (10.0, "kopek"))
check("fname RR guard", ci.denom_from_filename("RR5009-0012 1 рубль 1999 медно-никелевый аверс.gif"), (None, None))
check("fname File: prefix RR guard", ci.denom_from_filename("File:RR5009-0012 1 рубль 1999 медно-никелевый аверс.gif"), (None, None))
check("fname no unit", ci.denom_from_filename("World Coins - Russia 10 rubles.jpg"), (10.0, "ruble"))

# is_commemorative с File: префиксом
check("commem File: RR prefix", ci.is_commemorative("File:RR5009-0001 BU.png"), True)

with open(r"E:\CoinDetailCompare\tools\refcrawl\selftest_matchers.txt", "w",
          encoding="utf-8") as f:
    f.write(out.getvalue())
print("done")