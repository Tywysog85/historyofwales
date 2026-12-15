"""Sources for turning money into pounds (Ifan, 15 Dec 2026: money on the site is always in pounds, never dollars).
Cite money-mw for a past dollar sum turned into pounds at that year's rate, money-wbppp for figures counted in
international dollars (the Maddison Project) turned into pounds at the 2011 purchasing-power rate for Britain.
Notes give the rates in words: the build stops on a dollar sign before a number (src/pounds_rule.py)."""
CITES = {}

CITES["money-mw"] = dict(short=("MeasuringWorth: dollar and pound", "MeasuringWorth: y ddoler a’r bunt"),
    t="Exchange Rate Between the United States Dollar and the British Pound, 1791–present",
    by=("Lawrence H. Officer, MeasuringWorth", "Lawrence H. Officer, MeasuringWorth"),
    note=("Yearly average number of United States dollars to the pound: 1792, 4.47; 1793, 4.51; 1881, 4.83; 1893, 4.86; "
          "1923, 4.58; 1954, 2.81; 1969, 2.39; 1972, 2.50; 1978, 1.92; 1984, 1.34; 1991, 1.77; 1992, 1.77; 1993, 1.50; "
          "2000, 1.52; 2007, 2.00; 2015, 1.53; 2016, 1.35; 2017, 1.29. (The Canadian dollar stood close to the United States "
          "dollar in 1972. A Spanish silver dollar, the piece of eight, passed in Britain for about 4s 6d in the early "
          "eighteenth century.)",
          "Nifer cyfartalog doleri’r Unol Daleithiau i’r bunt bob blwyddyn: 1792, 4.47; 1793, 4.51; 1881, 4.83; 1893, 4.86; "
          "1923, 4.58; 1954, 2.81; 1969, 2.39; 1972, 2.50; 1978, 1.92; 1984, 1.34; 1991, 1.77; 1992, 1.77; 1993, 1.50; "
          "2000, 1.52; 2007, 2.00; 2015, 1.53; 2016, 1.35; 2017, 1.29. (Roedd doler Canada yn agos at ddoler yr Unol "
          "Daleithiau yn 1972. Âi doler arian Sbaen, y darn wyth, ym Mhrydain am tua 4s 6c ar ddechrau’r ddeunawfed ganrif.)"),
    url="https://www.measuringworth.com/datasets/exchangepound/", lang="en")

CITES["money-wbppp"] = dict(short=("World Bank: 2011 rate for Britain", "Banc y Byd: cyfradd 2011 Prydain"),
    t="PPP conversion factor, GDP (LCU per international $): United Kingdom, 2011",  # pounds-ok: the source’s own title
    by=("World Bank, World Development Indicators (International Comparison Program)", "Banc y Byd, Dangosyddion Datblygu’r Byd (Rhaglen Gymharu Ryngwladol)"),
    note=("In 2011 one international dollar was worth £0.706 in the United Kingdom, about 71p; the Maddison Project’s figures at 2011 prices are turned into pounds at this rate.",
          "Yn 2011 roedd un ddoler ryngwladol yn werth £0.706 yn y Deyrnas Unedig, tua 71c; troir ffigurau Prosiect Maddison ar brisiau 2011 yn bunnoedd ar y gyfradd hon."),
    url="https://data.worldbank.org/indicator/PA.NUS.PPP?locations=GB", lang="en")

CITES["money-moritz-cc"] = dict(short=("UK Fundraising, 2012", "UK Fundraising, 2012"),
    t="Venture capitalist to give £75 million to poorest students at Oxford University",
    by=("UK Fundraising (fundraising.co.uk), 12 July 2012", "UK Fundraising (fundraising.co.uk), 12 Gorffennaf 2012"),
    note=("Michael Moritz and his wife were already responsible for the largest single gift in recent history to Christ Church, Oxford, when in 2008 they gave 50 million dollars (over £25 million).",
          "Roedd Michael Moritz a’i wraig eisoes wedi rhoi’r rhodd sengl fwyaf yn hanes diweddar Christ Church, Rhydychen, pan roesant 50 miliwn o ddoleri (dros £25 miliwn) yn 2008."),
    url="https://fundraising.co.uk/2012/07/12/venture-capitalist-give-75m-poorest-students-oxford-university/", lang="en")
