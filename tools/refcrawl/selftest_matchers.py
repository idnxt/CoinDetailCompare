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