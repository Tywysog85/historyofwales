"""Sources for turning money into pounds (Ifan, 15 Dec 2026: money on the site is always in pounds, never dollars).
Cite money-mw for a past dollar sum turned into pounds at that year's rate, money-wbppp for figures counted in
international dollars (the Maddison Project) turned into pounds at the 2011 purchasing-power rate for Britain.
Notes give the rates in words: the build stops on a dollar sign before a number (src/pounds_rule.py)."""
CITES = {}

CITES["money-mw"] = dict(short=("MeasuringWorth: dollar and pound", "MeasuringWorth: y ddoler a’r bunt"),
    t="Exchange Rate Between the United States Dollar and the British Pound, 1791–present",
    by=("Lawrence H. Officer, MeasuringWorth", "Lawrence H. Officer, MeasuringWorth"),
    note=("Yearly average number of United States dollars to the pound: 1792, 4.47; 1793, 4.51; 1881, 4.83; 1893, 4.86; "
          "1923, 4.58; 1954, 2.81; 1969, 2.39; 1978, 1.92; 1984, 1.34; 1991, 1.77; 1992, 1.77; 1993, 1.50; 1995, 1.58; "
          "2007, 2.00; 2008, 1.85; 2015, 1.53; 2016, 1.35; 2017, 1.29; 2018, 1.33. Each sum first paid in United States "
          "dollars is turned into pounds at the average for its year.",
          "Nifer cyfartalog doleri’r Unol Daleithiau i’r bunt bob blwyddyn: 1792, 4.47; 1793, 4.51; 1881, 4.83; 1893, 4.86; "
          "1923, 4.58; 1954, 2.81; 1969, 2.39; 1978, 1.92; 1984, 1.34; 1991, 1.77; 1992, 1.77; 1993, 1.50; 1995, 1.58; "
          "2007, 2.00; 2008, 1.85; 2015, 1.53; 2016, 1.35; 2017, 1.29; 2018, 1.33. Troir pob swm a dalwyd gyntaf mewn doleri’r "
          "Unol Daleithiau yn bunnoedd ar gyfartaledd ei flwyddyn."),
    url="https://www.measuringworth.com/datasets/exchangepound/", lang="en")

CITES["money-wbppp"] = dict(short=("World Bank: 2011 rate for Britain", "Banc y Byd: cyfradd 2011 Prydain"),
    t="PPP conversion factor, GDP (LCU per international $): United Kingdom, 2011",  # pounds-ok: the source’s own title
    by=("World Bank, World Development Indicators (International Comparison Program)", "Banc y Byd, Dangosyddion Datblygu’r Byd (Rhaglen Gymharu Ryngwladol)"),
    note=("The purchasing-power conversion factor for the United Kingdom in 2011 was 0.706052 pounds to the international dollar, about 71p (World Bank series PA.NUS.PPP, read 15 December 2026); the Maddison Project’s figures at 2011 prices are given in pounds at 2011 purchasing power with this factor.",
          "Ffactor trosi pŵer prynu’r Deyrnas Unedig yn 2011 oedd 0.706052 o bunnoedd i’r ddoler ryngwladol, tua 71c (cyfres Banc y Byd PA.NUS.PPP, darllenwyd 15 Rhagfyr 2026); rhoddir ffigurau Prosiect Maddison ar brisiau 2011 mewn punnoedd ar bŵer prynu 2011 gyda’r ffactor hwn."),
    url="https://data.worldbank.org/indicator/PA.NUS.PPP?locations=GB", lang="en")

CITES["money-moritz-cc"] = dict(short=("UK Fundraising, 2012", "UK Fundraising, 2012"),
    t="Venture capitalist to give £75 million to poorest students at Oxford University",
    by=("UK Fundraising (fundraising.co.uk), 12 July 2012", "UK Fundraising (fundraising.co.uk), 12 Gorffennaf 2012"),
    note=("Michael Moritz and his wife were already responsible for the largest single gift in recent history to Christ Church, Oxford, when in 2008 they gave 50 million dollars (over £25 million).",
          "Roedd Michael Moritz a’i wraig eisoes wedi rhoi’r rhodd sengl fwyaf yn hanes diweddar Christ Church, Rhydychen, pan roesant 50 miliwn o ddoleri (dros £25 miliwn) yn 2008."),
    url="https://fundraising.co.uk/2012/07/12/venture-capitalist-give-75m-poorest-students-oxford-university/", lang="en")

CITES["money-fred"] = dict(short=("Federal Reserve: Canadian dollar and pound", "Y Gronfa Ffederal: doler Canada a’r bunt"),
    t="Canadian dollars to one U.S. dollar (AEXCAUS) and U.S. dollars to one British pound (AEXUSUK), annual",
    by=("Board of Governors of the Federal Reserve System, via FRED, Federal Reserve Bank of St. Louis", "Bwrdd Llywodraethwyr System y Gronfa Ffederal, drwy FRED, Banc Cronfa Ffederal St. Louis"),
    note=("In 1972 one United States dollar bought 0.9907 Canadian dollars and one pound bought 2.5034 United States dollars, so a pound bought about 2.48 Canadian dollars: 4,000 Canadian dollars came to about £1,600.",
          "Yn 1972 prynai un o ddoleri’r Unol Daleithiau 0.9907 o ddoleri Canada, a phrynai punt 2.5034 o ddoleri’r Unol Daleithiau, felly prynai punt tua 2.48 o ddoleri Canada: daw 4,000 o ddoleri Canada i dua £1,600."),
    url="https://fred.stlouisfed.org/series/AEXCAUS", lang="en")

CITES["money-newton"] = dict(short=("Isaac Newton, Master of the Mint, 1711", "Isaac Newton, Meistr y Bathdy, 1711"),
    t="On the value of Mexican, Peruvian and Seville coins (Mint 19/2/205)",
    by=("Isaac Newton to the Lord High Treasurer, 10 June 1711; Newton and the Mint, University of Oxford", "Isaac Newton at yr Arglwydd Uchel Drysorydd, 10 Mehefin 1711; Newton and the Mint, Prifysgol Rhydychen"),
    note=("Newton reported that Mexico pieces of eight, unworn one with another, were worth 4s 6d sterling each in their silver, and old-plate Seville pieces the same: 800 pieces of eight at 4s 6d come to £180.",
          "Adroddodd Newton fod darnau wyth Mecsico, heb eu treulio, yn werth 4s 6c sterling yr un yn eu harian, a hen ddarnau Sevilla yr un fath: daw 800 o ddarnau wyth ar 4s 6c i £180."),
    url="https://newtonandthemint.history.ox.ac.uk/transcriptions/normalised/MINT00305", lang="en")

CITES["money-boe"] = dict(short=("Bank of England: krone and pound", "Banc Lloegr: y goron a’r bunt"),
    t="Spot exchange rate, Norwegian krone into sterling (XUDLNKS)",
    by=("Bank of England Database", "Cronfa Ddata Banc Lloegr"),
    note=("A pound bought 14.1975 Norwegian kroner on 6 December 2024 and 14.2296 on 31 December 2024: 20,000 billion kroner came to about £1.41 trillion, and 19,742 billion kroner to about £1.39 trillion.",
          "Prynai punt 14.1975 o goronau Norwy ar 6 Rhagfyr 2024 a 14.2296 ar 31 Rhagfyr 2024: daw 20,000 biliwn coron i dua £1.41 triliwn, a 19,742 biliwn coron i dua £1.39 triliwn."),
    url="https://www.bankofengland.co.uk/boeapps/database/", lang="en")

CITES["money-boe-eur"] = dict(short=("Bank of England: euro and pound", "Banc Lloegr: yr ewro a’r bunt"),
    t="Annual average spot exchange rate, euro into sterling (XUALERS)",
    by=("Bank of England Database", "Cronfa Ddata Banc Lloegr"),
    note=("Yearly average number of euros to the pound: 2017, 1.127; 2018, 1.115; 2019, 1.177; 2020, 1.112; 2021, 1.191; 2022, 1.128; 2023, 1.154; 2024, 1.210; 2025, 1.145. So 1 billion euros came to between £826 million and £900 million in these years, and 5.9 million euros to about £5 million.",
          "Nifer cyfartalog yr ewros i’r bunt bob blwyddyn: 2017, 1.127; 2018, 1.115; 2019, 1.177; 2020, 1.112; 2021, 1.191; 2022, 1.128; 2023, 1.154; 2024, 1.210; 2025, 1.145. Felly roedd 1 biliwn ewro rhwng £826 miliwn a £900 miliwn yn y blynyddoedd hyn, a 5.9 miliwn ewro tua £5 miliwn."),
    url="https://www.bankofengland.co.uk/boeapps/database/", lang="en")
