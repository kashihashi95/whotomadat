"""Builds data/topics/high-inflation.json: why US prices rose so fast, 2020 - Dec 2026.

Every node is one reason (or a step in one), with what happened, why it pushed prices up,
who was involved, and where the information comes from. Children break a node down further;
there is no depth limit. A node with no children is a leaf: its branch line is its sources.

Run:  python tools/topic_high_inflation.py
Format: see README ("Topic format").
"""
import json, re, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "topics" / "high-inflation.json"
_ids = set()


def S(outlet, title, url, date=None):
    s = {"outlet": outlet, "title": title, "url": url}
    if date:
        s["date"] = date
    return s


def W(name, role):
    return {"name": name, "role": role}


def N(date, title, kind, summary, why=None, who=(), sources=(), children=(), id=None, end=None):
    nid = id or re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40].strip("-")
    assert nid not in _ids, "duplicate id " + nid
    _ids.add(nid)
    n = {"id": nid, "date": date, "title": title, "kind": kind, "summary": summary}
    if end: n["end"] = end
    if why: n["why"] = why
    if who: n["who"] = list(who)
    n["sources"] = list(sources)
    assert n["sources"], "every node needs a source: " + title
    if children: n["children"] = list(children)
    return n


# ---------- shared sources ----------
BLS_CPI = S("U.S. Bureau of Labor Statistics", "Consumer Price Index", "https://www.bls.gov/cpi/")
FRED_CPI = S("FRED, St. Louis Fed", "Consumer Price Index for All Urban Consumers", "https://fred.stlouisfed.org/series/CPIAUCSL")
BB = S("Brookings / PIIE", "What caused the U.S. pandemic-era inflation? (Bernanke & Blanchard)",
       "https://www.brookings.edu/articles/what-caused-the-u-s-pandemic-era-inflation/", "2023-05-23")
SFFED = S("San Francisco Fed", "Why Is U.S. Inflation Higher than in Other Countries?",
          "https://www.frbsf.org/research-and-insights/publications/economic-letter/2022/03/why-is-us-inflation-higher-than-in-other-countries/", "2022-03-28")
GSCPI = S("New York Fed", "Global Supply Chain Pressure Index", "https://www.newyorkfed.org/research/policy/gscpi")
CPI_JUN21 = S("U.S. Bureau of Labor Statistics", "CPI, June 2021: used cars and trucks up 45.2% in a year",
              "https://www.bls.gov/news.release/archives/cpi_07132021.htm", "2021-07-13")
CPI_JUN22 = S("U.S. Bureau of Labor Statistics", "CPI, June 2022: all items up 9.1% in a year",
              "https://www.bls.gov/news.release/archives/cpi_07132022.htm", "2022-07-13")
CPI_OCT26 = S("U.S. Bureau of Labor Statistics", "CPI, October 2026 (no 12-month figures after the 2025 shutdown gap)",
              "https://www.bls.gov/news.release/archives/cpi_11102026.htm", "2026-11-10")
YALE = S("Yale Budget Lab", "Tariff tracking and estimates", "https://budgetlab.yale.edu/topics/trade")
PIIE_WHO = S("PIIE", "Who pays tariffs? Insights from recent research",
             "https://www.piie.com/blogs/realtime-economics/2026/who-pays-tariffs-insights-recent-research", "2026-08-03")
CFR_SCOTUS = S("Council on Foreign Relations", "The Supreme Court clipped Trump's tariff powers and opened new trade battle fronts",
               "https://www.cfr.org/articles/the-supreme-court-clipped-trumps-tariff-powers-and-opened-new-trade-battle-fronts", "2026-02")
IEMED = S("IEMed", "The Iran War and How the World Sleepwalked into an Energy Crisis",
          "https://www.iemed.org/publication/the-iran-war-and-how-the-world-sleepwalked-into-an-energy-crisis/", "2026-03")
PBS_MAR26 = S("PBS NewsHour", "Soaring gas prices lead to biggest monthly inflation spike in four years in March",
              "https://www.pbs.org/newshour/economy/soaring-gas-prices-leads-to-biggest-monthly-inflation-spike-in-four-years-in-march", "2026-04-10")
PBS_LABOR = S("PBS NewsHour", "Gas prices in U.S. hit record Labor Day high thanks to Iran war and refinery issues",
              "https://pbs.org/newshour/nation/gas-prices-in-u-s-hit-record-labor-day-high-thanks-to-iran-war-and-refinery-issues", "2026-09")
CNN_OCT = S("CNN Business (via KRDO)", "If the Strait of Hormuz is open, why are gas and diesel so expensive?",
            "https://krdo.com/money/cnn-business-consumer/2026/10/09/if-the-strait-of-hormuz-is-open-why-are-gas-and-diesel-so-expensive/", "2026-10-09")
AJ_JUL = S("Al Jazeera", "Oil prices jump as US and Iran trade attacks over Strait of Hormuz",
           "https://www.aljazeera.com/news/2026/7/13/oil-prices-jump-as-us-and-iran-trade-attacks-over-strait-of-hormuz", "2026-07-13")

# ---------- 1. pandemic supply shock ----------
supply = N("2020-03-11", "Pandemic breaks supply chains", "cause",
    "COVID-19 shut factories, ports and warehouses around the world just as Americans switched from buying services to buying goods. "
    "Too much demand chased too few goods, and shipping costs soared.",
    why="When goods can't be made or moved fast enough, sellers raise prices. Bernanke and Blanchard find these supply shocks drove most of the early surge.",
    who=[W("Factory and port workers worldwide", "Sent home by lockdowns"), W("China's government", "Zero-COVID lockdowns of factory cities and ports"),
         W("Shipping lines", "Rationed containers and raised freight rates"), W("US households", "Bought far more goods than usual")],
    sources=[GSCPI, BB],
    children=[
        N("2020-03-15", "Factories and ports shut down", "event",
          "Lockdowns closed plants across Asia, Europe and North America in spring 2020, and rolling closures in China kept hitting output into 2022.",
          why="Less output for the same or higher demand means higher prices.",
          who=[W("China's government", "Ran zero-COVID lockdowns into 2022"), W("Manufacturers", "Cut or paused output"), W("Port operators", "Ran short of staff")],
          sources=[GSCPI, BB]),
        N("2020-06-01", "Spending shifts from services to goods", "mechanism",
          "Stuck at home, people stopped spending on travel, restaurants and concerts and bought furniture, electronics and exercise gear instead.",
          why="Goods supply chains are built for steady demand. A sudden jump overwhelmed them, so goods prices rose fast while services prices stalled.",
          who=[W("US households", "Moved spending to goods"), W("Online retailers", "Order volumes jumped")],
          sources=[BB, SFFED]),
        N("2021-01-15", "Chip shortage hits car supply", "event",
          "Automakers cancelled chip orders early in the pandemic, then could not get them back when demand returned. New car output fell and buyers turned to used cars.",
          why="With few new cars, used car prices jumped 45.2% in the year to June 2021, a big single driver of early CPI gains.",
          who=[W("Automakers", "Cut output for lack of chips"), W("Chipmakers", "Prioritised electronics customers"), W("Used car dealers", "Raised prices on scarce stock")],
          sources=[CPI_JUN21]),
        N("2021-10-15", "Ships pile up off US ports", "event",
          "Container ships queued for weeks off Los Angeles and Long Beach in late 2021. The New York Fed's supply chain pressure index hit a record around the end of 2021.",
          why="Delays and record freight rates added to the cost of nearly every imported good.",
          who=[W("Ports of Los Angeles and Long Beach", "Main entry for Asian imports, badly backed up"), W("Shipping lines", "Charged record freight rates"),
               W("Biden administration", "Pushed ports to run around the clock")],
          sources=[GSCPI]),
    ])

# ---------- 2. stimulus ----------
stimulus = N("2020-03-27", "Washington pours in relief money", "policy",
    "Congress passed about $5 trillion of pandemic relief in a year: the CARES Act, the December 2020 relief bill and the American Rescue Plan. "
    "It included stimulus checks, extra unemployment pay and business loans.",
    why="The money kept households afloat, but it also gave them savings to spend when supply was short. The San Francisco Fed estimated US fiscal support added about 3 percentage points to inflation by the end of 2021.",
    who=[W("Congress", "Wrote and passed the bills"), W("Donald Trump", "Signed the 2020 bills"), W("Joe Biden", "Signed the American Rescue Plan"),
         W("US households", "Received checks and benefits")],
    sources=[SFFED, BB],
    children=[
        N("2020-03-27", "CARES Act ($2.2 trillion)", "policy",
          "The first big relief law: $1,200 checks, $600 a week in extra unemployment pay, and forgivable small business loans (PPP).",
          who=[W("Congress", "Passed it almost unanimously"), W("Donald Trump", "Signed it"), W("Small businesses", "Received PPP loans")],
          sources=[S("Congress.gov", "H.R.748, CARES Act", "https://www.congress.gov/bill/116th-congress/house-bill/748", "2020-03-27")]),
        N("2020-12-27", "December 2020 relief ($900 billion)", "policy",
          "Part of the Consolidated Appropriations Act, 2021: $600 checks and extended unemployment aid.",
          who=[W("Congress", "Passed it with the year-end spending bill"), W("Donald Trump", "Signed it")],
          sources=[S("Congress.gov", "H.R.133, Consolidated Appropriations Act, 2021", "https://www.congress.gov/bill/116th-congress/house-bill/133", "2020-12-27")]),
        N("2021-03-11", "American Rescue Plan ($1.9 trillion)", "policy",
          "$1,400 checks, a bigger child tax credit and aid to states, passed on a party-line vote while the economy was already recovering.",
          why="It landed on top of a recovering economy, so critics argued it pushed demand past what supply could deliver.",
          who=[W("Joe Biden", "Proposed and signed it"), W("Congressional Democrats", "Passed it without Republican votes"), W("State and local governments", "Got $350 billion")],
          sources=[S("Congress.gov", "H.R.1319, American Rescue Plan Act of 2021", "https://www.congress.gov/bill/117th-congress/house-bill/1319", "2021-03-11"), SFFED],
          children=[
              N("2021-02-04", "Summers warns of overheating", "debate",
                "Former Treasury Secretary Larry Summers warned that a package this size could set off inflation not seen in a generation. Most officials disagreed at the time.",
                who=[W("Larry Summers", "Former Treasury Secretary, Democrat"), W("Biden White House", "Rejected the warning")],
                sources=[S("TIME", "Larry Summers' warning on Biden's stimulus", "https://time.com/5937432/larry-summers-joe-biden/", "2021-02"),
                         S("Axios", "The stimulus debate: Is it too big?", "https://www.axios.com/2021/02/11/stimulus-inflation-stocks", "2021-02-11")]),
              N("2022-03-28", "SF Fed: relief added about 3 points", "debate",
                "Economists at the San Francisco Fed compared the US with other rich countries and found US fiscal support may have raised inflation by about 3 percentage points by the end of 2021.",
                who=[W("San Francisco Fed researchers", "Wrote the study")],
                sources=[SFFED]),
          ]),
        N("2021-06-01", "Households sit on extra savings", "mechanism",
          "With checks arriving and little to spend on, households built up roughly $2 trillion in savings beyond normal by 2021, then spent it down through 2022 and 2023.",
          why="Savings let people keep buying even as prices rose, so firms could keep raising prices.",
          who=[W("US households", "Saved, then spent the extra")],
          sources=[S("Federal Reserve Board", "Excess Savings during the COVID-19 Pandemic (FEDS Notes)",
                     "https://www.federalreserve.gov/econres/notes/feds-notes/excess-savings-during-the-covid-19-pandemic-20221021.html", "2022-10-21")]),
    ])

# ---------- 3. Fed easy money ----------
fed_easy = N("2020-03-15", "Fed cuts rates to zero", "policy",
    "The Federal Reserve cut its rate to near zero and began buying hundreds of billions of dollars of bonds to keep markets working. It kept rates there for two years.",
    why="Cheap borrowing boosts spending and asset prices. Keeping it in place while inflation climbed through 2021 let demand run hot.",
    who=[W("Federal Reserve (FOMC)", "Sets interest rates"), W("Jerome Powell", "Fed chair, 2018-2026")],
    sources=[S("Federal Reserve", "Federal Reserve issues FOMC statement (rate cut to 0-0.25%)",
               "https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm", "2020-03-15")],
    children=[
        N("2020-08-27", "New rule: let inflation run above 2%", "policy",
          "The Fed changed its strategy to aim for inflation that averages 2% over time, meaning it would let inflation run 'moderately above 2 percent for some time' after periods below it.",
          why="It made the Fed slower to react when prices started rising in 2021.",
          who=[W("Federal Reserve (FOMC)", "Adopted the new framework")],
          sources=[S("Federal Reserve", "FOMC approves updates to its Statement on Longer-Run Goals",
                     "https://www.federalreserve.gov/newsevents/pressreleases/monetary20200827a.htm", "2020-08-27")]),
        N("2021-11-30", "Fed drops the word 'transitory'", "event",
          "Through most of 2021 the Fed called inflation 'transitory'. On November 30, 2021, Powell told the Senate it was time to retire the word.",
          why="Waiting gave inflation time to spread from cars and goods to services and wages.",
          who=[W("Jerome Powell", "Fed chair"), W("Senate Banking Committee", "Questioned him")],
          sources=[S("Yahoo Finance", "Fed Chairman Jerome Powell retires the word 'transitory' in describing inflation",
                     "https://news.yahoo.com/fed-chairman-jerome-powell-retires-the-word-transitory-in-describing-inflation-162510896.html", "2021-11-30")]),
    ])

# ---------- 4. labor market ----------
labor = N("2021-04-01", "Hiring boom pushes up wages", "mechanism",
    "As the economy reopened, employers could not hire fast enough. Job openings hit about two per unemployed person and workers quit at record rates for better pay.",
    why="Bernanke and Blanchard find the tight labor market played a small part at first but became the main thing keeping inflation high later, through wages in services.",
    who=[W("Employers", "Raised pay to hire and keep staff"), W("Workers", "Switched jobs for higher wages")],
    sources=[BB],
    children=[
        N("2021-11-30", "Record 4.5 million quits", "event",
          "In November 2021, 4.5 million workers quit their jobs, a record, in what became known as the Great Resignation.",
          who=[W("Workers", "Quit for better offers"), W("Employers", "Competed with higher pay")],
          sources=[S("U.S. Bureau of Labor Statistics", "Job Openings and Labor Turnover, November 2021",
                     "https://www.bls.gov/news.release/archives/jolts_01042022.htm", "2022-01-04")]),
    ])

# ---------- 5. bird flu ----------
eggs = N("2022-02-08", "Bird flu wipes out egg-laying hens", "cause",
    "A highly pathogenic bird flu outbreak that began in US flocks in February 2022 has led to the culling of well over 100 million birds. Egg prices hit a record average of $6.23 a dozen in March 2025.",
    why="Infected flocks must be destroyed, so the supply of eggs falls sharply and takes months to rebuild.",
    who=[W("USDA (APHIS)", "Tracks outbreaks and pays for culling"), W("Egg producers", "Lost whole flocks"), W("Wild birds", "Spread the virus")],
    sources=[S("USDA APHIS", "Confirmations of HPAI in commercial and backyard flocks",
               "https://www.aphis.usda.gov/livestock-poultry-disease/avian/avian-influenza/hpai-detections/commercial-backyard-flocks"),
             S("FRED, St. Louis Fed", "Average price: eggs, grade A, large, per dozen", "https://fred.stlouisfed.org/series/APU0000708111")],
    children=[
        N("2025-02-26", "USDA's $1 billion egg plan", "response",
          "Agriculture Secretary Brooke Rollins announced up to $1 billion for biosecurity, farmer relief, vaccine research and egg imports. Prices fell back through spring 2025.",
          who=[W("Brooke Rollins", "Agriculture Secretary"), W("USDA", "Runs the program")],
          sources=[S("USDA APHIS", "USDA Invests Up To $1 Billion to Combat Avian Flu and Reduce Egg Prices",
                     "https://www.aphis.usda.gov/news/agency-announcements/usda-invests-1-billion-combat-avian-flu-reduce-egg-prices", "2025-02-26")]),
    ])

# ---------- 6. Russia / Ukraine ----------
ukraine = N("2022-02-24", "Russia invades Ukraine", "event",
    "Russia's full-scale invasion of Ukraine set off what the World Bank called the largest commodity shock since the 1970s, in oil, gas, wheat and fertilizer.",
    why="Russia is a top exporter of oil, gas and fertilizer, and Russia and Ukraine together grow a big share of the world's wheat. Sanctions and fighting cut supply.",
    who=[W("Russia (Vladimir Putin)", "Launched the invasion"), W("Ukraine", "Defending; a major grain exporter"),
         W("US, EU and allies", "Imposed sanctions on Russian energy")],
    sources=[S("World Bank", "Food and Energy Price Shocks from Ukraine War Could Last for Years",
               "https://www.worldbank.org/en/news/press-release/2022/04/26/food-and-energy-price-shocks-from-ukraine-war", "2022-04-26")],
    children=[
        N("2022-06-14", "Gas hits a record $5.02", "effect",
          "The US average price of regular gasoline hit an all-time high of $5.02 a gallon in June 2022.",
          why="Gasoline is a big, visible part of household spending, and fuel costs feed into shipping and food prices.",
          who=[W("Oil producers and OPEC+", "Did not raise output enough to offset Russian losses"), W("Drivers", "Paid record prices")],
          sources=[PBS_LABOR, S("U.S. Energy Information Administration", "Gasoline and diesel fuel update", "https://www.eia.gov/petroleum/gasdiesel/")]),
        N("2022-03-15", "Grain and fertilizer prices jump", "effect",
          "Black Sea grain shipments stopped in the first months of the war, and fertilizer prices spiked because Russia and Belarus are major suppliers.",
          why="Higher grain and fertilizer costs raise food prices worldwide.",
          who=[W("Russia", "Blockaded Ukrainian ports"), W("Ukraine", "Grain exports cut off"), W("Farmers", "Paid more for fertilizer")],
          sources=[S("World Bank", "Food and Energy Price Shocks from Ukraine War Could Last for Years",
                     "https://www.worldbank.org/en/news/press-release/2022/04/26/food-and-energy-price-shocks-from-ukraine-war", "2022-04-26")]),
    ])

# ---------- 7. profits ----------
profits = N("2021-12-01", "Companies widen profit margins", "debate",
    "Corporate profits hit records during the surge. Kansas City Fed economists found rising markups contributed a lot to inflation in 2021 but little in 2022. Economists still disagree on how much this mattered.",
    why="When demand is strong and everyone expects price rises, firms can raise prices by more than their own costs went up.",
    who=[W("Large companies", "Raised prices"), W("Kansas City Fed researchers", "Measured the effect")],
    sources=[S("Kansas City Fed", "Corporate profits contributed a lot to inflation in 2021 but little in 2022",
               "https://kansascityfed.org/research/economic-bulletin/corporate-profits-contributed-a-lot-to-inflation-in-2021-but-little-in-2022"),
             S("Kansas City Fed", "How Much Have Record Corporate Profits Contributed to Recent Inflation?",
               "https://www.kansascityfed.org/research/economic-review/how-much-have-record-corporate-profits-contributed-to-recent-inflation/")])

# ---------- 8. peak ----------
peak = N("2022-06-30", "Inflation peaks at 9.1%", "effect",
    "Consumer prices rose 9.1% in the year to June 2022, the fastest in about 40 years, led by gasoline, food and shelter.",
    who=[W("U.S. Bureau of Labor Statistics", "Measures the CPI")],
    sources=[CPI_JUN22, FRED_CPI])

# ---------- 9. Fed hikes ----------
fed_hikes = N("2022-03-16", "Fed raises rates fast", "response",
    "The Fed raised rates 11 times in 16 months, from near zero to 5.25-5.5%, the fastest tightening in decades. Inflation fell to about 3% by mid-2023 without a recession, and the Fed began cutting in September 2024.",
    why="Higher rates make borrowing costly, cooling spending and hiring so prices rise more slowly.",
    who=[W("Federal Reserve (FOMC)", "Raised rates"), W("Jerome Powell", "Fed chair"), W("Borrowers", "Paid more for mortgages, cars and credit cards")],
    sources=[S("Federal Reserve", "FOMC statement, March 16, 2022 (first hike)", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm", "2022-03-16")],
    children=[
        N("2022-06-15", "Biggest hike since 1994", "response",
          "After the hot May 2022 CPI report, the Fed raised rates by three-quarters of a point at once.",
          who=[W("Federal Reserve (FOMC)", "Voted for the hike")],
          sources=[S("Federal Reserve", "FOMC statement, June 15, 2022", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20220615a.htm", "2022-06-15")]),
        N("2023-07-26", "Rates top out at 5.25-5.5%", "response",
          "The last hike of the cycle. Rates stayed at this level for over a year.",
          who=[W("Federal Reserve (FOMC)", "Voted for the hike")],
          sources=[S("Federal Reserve", "FOMC statement, July 26, 2023", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20230726a.htm", "2023-07-26")]),
        N("2024-09-18", "Fed starts cutting", "response",
          "With inflation near 2.5%, the Fed cut by half a point, its first cut since 2020.",
          who=[W("Federal Reserve (FOMC)", "Voted for the cut")],
          sources=[S("Federal Reserve", "FOMC statement, September 18, 2024", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20240918a.htm", "2024-09-18")]),
    ])

# ---------- 10. housing ----------
housing = N("2022-09-01", "Rents and housing costs climb", "mechanism",
    "Shelter is about a third of the CPI. Rents jumped in 2021-22 and, because leases reset slowly, kept pushing measured inflation up long after other prices cooled.",
    why="The US has built too few homes for years, and high mortgage rates after 2022 kept owners from selling, so supply stayed tight.",
    who=[W("Renters", "Faced big increases at renewal"), W("Landlords", "Raised rents"), W("Homeowners with cheap mortgages", "Stayed put instead of selling")],
    sources=[BLS_CPI, BB],
    children=[
        N("2023-10-26", "Mortgage rates near 8%", "effect",
          "The average 30-year mortgage rate reached 7.79% in late October 2023, the highest since 2000.",
          why="Owners locked into 3% loans would not sell, which froze the supply of homes for sale.",
          who=[W("Freddie Mac", "Publishes the weekly rate survey"), W("Homebuyers", "Priced out")],
          sources=[S("Freddie Mac", "Primary Mortgage Market Survey", "https://www.freddiemac.com/pmms")]),
    ])

# ---------- 11. electricity ----------
power = N("2024-07-30", "Electricity bills rise faster than prices", "cause",
    "Power prices have outpaced overall inflation since 2024. Fast-growing demand from AI data centers, costly grid upgrades and higher natural gas prices are all part of it.",
    why="Utilities pass the cost of new plants, transmission lines and capacity payments on to every customer's bill.",
    who=[W("Data center builders (AI companies)", "Driving most new demand"), W("PJM Interconnection", "Runs the grid for 13 states and DC; its capacity auctions raised prices"),
         W("Utilities", "Pass costs to customers"), W("State regulators", "Approve rate increases")],
    sources=[S("Columbia Center on Global Energy Policy", "The effects of load growth on electricity prices in the United States: a literature review",
               "https://www.energypolicy.columbia.edu/publications/the-effects-of-load-growth-on-electricity-prices-in-the-united-states-a-literature-review/"),
             S("Fortune", "Electricity bills are surging, and it's not just data centers", "https://fortune.com/2026/05/20/electricity-bills-surging-not-just-data-centers/", "2026-05-20"),
             S("USAFacts", "Are AI data centers driving up your electric bill?", "https://usafacts.org/articles/are-ai-data-centers-driving-up-your-electric-bill/")],
    children=[
        N("2025-01-01", "Grid auction costs jump", "mechanism",
          "PJM, the largest US grid operator, saw capacity auction prices soar as data center demand grew faster than new power plants. Its own market monitor tied much of the increase to data centers.",
          who=[W("PJM Interconnection", "Runs the auction"), W("Data centers", "New demand"), W("Households in PJM states", "Pay higher bills")],
          sources=[S("Fast Company", "AI data centers driving electricity bills higher, PJM report says", "https://fastcompany.com/91574300/ai-data-centers-driving-electricity-bills-higher-pjm-report")]),
    ])

# ---------- 12. TARIFFS (deepest branch) ----------
tariffs = N("2025-02-01", "Tariffs on imports", "policy",
    "From February 2025 the Trump administration raised tariffs on almost every trading partner, pushing the average US tariff to its highest level in about a century. "
    "The Supreme Court struck down the emergency tariffs in February 2026, but most were rebuilt under other laws by July 2026.",
    why="A tariff is a tax paid by the US company that imports the good. Research summarised by PIIE finds US buyers bore about 90% of the 2025 tariffs, and one study puts the added inflation at about 0.8 points by early 2026.",
    who=[W("Donald Trump", "Ordered the tariffs"), W("Howard Lutnick", "Commerce Secretary; runs Section 232 cases"),
         W("Scott Bessent", "Treasury Secretary; led China talks"), W("Jamieson Greer", "US Trade Representative; runs Section 301 cases"),
         W("US Customs and Border Protection", "Collects the duties"), W("US importers and retailers", "Pay the tariff, then raise prices"),
         W("US consumers", "Pay most of the cost in the end"), W("Trading partners", "Canada, Mexico, China, EU, Japan and others")],
    sources=[YALE, PIIE_WHO],
    children=[
        N("2025-02-01", "'Fentanyl' tariffs on Canada, Mexico, China", "policy",
          "Using the International Emergency Economic Powers Act (IEEPA), Trump ordered 25% tariffs on Canada and Mexico and 10% on China, citing fentanyl and migration. "
          "China's rate was doubled to 20% in March; goods that meet the USMCA trade deal rules were later exempted.",
          why="Canada, Mexico and China are the three biggest sources of US imports, so the tariffs touched cars, produce, lumber and electronics.",
          who=[W("Donald Trump", "Declared the emergency"), W("Canada", "Hit back with its own tariffs"), W("Mexico (Claudia Sheinbaum)", "Negotiated delays"),
               W("China", "Retaliated against US goods")],
          sources=[S("The White House", "Fact Sheet: President Trump Imposes Tariffs on Imports from Canada, Mexico and China",
                     "https://www.whitehouse.gov/fact-sheets/2025/02/fact-sheet-president-donald-j-trump-imposes-tariffs-on-imports-from-canada-mexico-and-china/", "2025-02-01"),
                   S("The White House", "Fact Sheet: President Trump Proceeds with Tariffs on Imports from Canada and Mexico",
                     "https://www.whitehouse.gov/fact-sheets/2025/03/fact-sheet-president-donald-j-trump-proceeds-with-tariffs-on-imports-from-canada-and-mexico/", "2025-03")],
          children=[
              N("2025-03-06", "Carve-out for USMCA goods", "response",
                "After automakers warned of disruption, goods that qualify under the USMCA were exempted, which covered most trade with Canada and Mexico.",
                who=[W("Automakers", "Lobbied for relief"), W("Donald Trump", "Granted the exemption")],
                sources=[S("The White House", "Fact Sheet: President Trump Adjusts Tariffs on Canada and Mexico to Minimize Disruption to the Automotive Industry",
                           "https://www.whitehouse.gov/fact-sheets/2025/03/fact-sheet-president-donald-j-trump-adjusts-tariffs-on-canada-and-mexico-to-minimize-disruption-to-the-automotive-industry/", "2025-03")]),
              N("2026-07-20", "New 50% tariffs on Canadian goods", "policy",
                "Under Section 338 of the Tariff Act of 1930, Trump ordered an extra 50% tariff on Canadian goods such as wine, hockey sticks and cement, citing Canada's car, alcohol and dairy rules. Energy and potash were excluded.",
                who=[W("Donald Trump", "Signed three proclamations"), W("Canada", "Target; its provinces had banned US alcohol")],
                sources=[S("The White House", "Fact Sheet: President Trump Imposes Additional Tariffs on Canada",
                           "https://www.whitehouse.gov/fact-sheets/2026/07/fact-sheet-president-donald-j-trump-imposes-additional-tariffs-on-canada/", "2026-07-20")]),
          ]),
        N("2025-03-12", "Steel, aluminum and copper tariffs", "policy",
          "Under Section 232 (national security), steel and aluminum tariffs went to 25% in March 2025 and 50% in June; copper was added at 50% in July. "
          "An April 2026 overhaul taxes the full value of metal-heavy products.",
          why="Metals go into cars, appliances, cans, tools and buildings, so the cost spreads well beyond the metals themselves. US steelmakers also gain room to raise their own prices.",
          who=[W("Donald Trump", "Signed the proclamations"), W("Commerce Department", "Ran the Section 232 investigations"),
               W("US steel and aluminum makers", "Protected from imports"), W("Manufacturers that use metal", "Pay more for inputs"), W("Canada", "Largest supplier of US steel and aluminum")],
          sources=[S("The White House", "Adjusting Imports of Aluminum and Steel into the United States (50%)",
                     "https://www.whitehouse.gov/presidential-actions/2025/06/adjusting-imports-of-aluminum-and-steel-into-the-united-states/", "2025-06-03")],
          children=[
              N("2026-04-02", "Metal tariffs cover full product value", "policy",
                "Products made almost entirely of steel, aluminum or copper pay 50% of their full value, other metal-heavy products 25%, and products with 15% or less metal content are dropped.",
                who=[W("Donald Trump", "Signed the proclamation"), W("Importers of metal goods", "Pay on full value")],
                sources=[S("The White House", "Fact Sheet: President Trump Strengthens Tariffs on Steel, Aluminum, and Copper Imports",
                           "https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/", "2026-04-02")]),
          ]),
        N("2025-04-02", "'Liberation Day' tariffs on every country", "policy",
          "Trump declared trade deficits a national emergency and set a 10% tariff on almost all imports, with higher 'reciprocal' rates for about 60 countries.",
          why="It was the broadest tariff increase in modern US history, reaching goods that domestic factories don't make at all, like coffee and bananas.",
          who=[W("Donald Trump", "Announced it in the Rose Garden"), W("Peter Navarro", "Trade adviser behind the plan"), W("Almost every US trading partner", "Hit with new rates")],
          sources=[S("The White House", "Fact Sheet: President Trump Declares National Emergency to Increase our Competitive Edge",
                     "https://www.whitehouse.gov/fact-sheets/2025/04/fact-sheet-president-donald-j-trump-declares-national-emergency-to-increase-our-competitive-edge-protect-our-sovereignty-and-strengthen-our-national-and-economic-security/", "2025-04-02"),
                   S("The White House", "Regulating Imports with a Reciprocal Tariff (executive order)",
                     "https://www.whitehouse.gov/presidential-actions/2025/04/regulating-imports-with-a-reciprocal-tariff-to-rectify-trade-practices-that-contribute-to-large-and-persistent-annual-united-states-goods-trade-deficits/", "2025-04-02")],
          children=[
              N("2025-04-09", "US and China escalate to 145%", "event",
                "Each side raised tariffs in turns until US tariffs on Chinese goods reached 145% and China's on US goods 125%, nearly halting trade between them.",
                who=[W("Donald Trump", "Raised US rates"), W("China (Xi Jinping)", "Matched each increase")],
                sources=[S("The White House", "Joint Statement on U.S.-China Economic and Trade Meeting in Geneva",
                           "https://www.whitehouse.gov/briefings-statements/2025/05/joint-statement-on-u-s-china-economic-and-trade-meeting-in-geneva/", "2025-05-12")],
                children=[
                    N("2025-05-12", "Geneva truce cuts rates", "response",
                      "After talks in Geneva, both sides cut their extra tariffs by 115 points for 90 days, leaving US tariffs on China around 30%.",
                      who=[W("Scott Bessent", "Led the US side"), W("Jamieson Greer", "US Trade Representative"), W("He Lifeng", "China's vice premier")],
                      sources=[S("The White House", "Joint Statement on U.S.-China Economic and Trade Meeting in Geneva",
                                 "https://www.whitehouse.gov/briefings-statements/2025/05/joint-statement-on-u-s-china-economic-and-trade-meeting-in-geneva/", "2025-05-12")]),
                    N("2025-11-01", "Trump-Xi deal halves fentanyl tariff", "response",
                      "After Trump and Xi met in South Korea, the US cut the fentanyl tariff on China from 20% to 10% and China paused new export controls on rare earths and resumed buying US soybeans.",
                      who=[W("Donald Trump", "Met Xi in Busan"), W("Xi Jinping", "China's leader"), W("US soybean farmers", "Regained Chinese buyers")],
                      sources=[S("The White House", "Fact Sheet: President Trump Strikes Deal on Economic and Trade Relations with China",
                                 "https://www.whitehouse.gov/fact-sheets/2025/11/fact-sheet-president-donald-j-trump-strikes-deal-on-economic-and-trade-relations-with-china/", "2025-11-01")]),
                ]),
              N("2025-07-31", "Country rates and trade deals", "policy",
                "After a pause, the higher country rates took effect in August 2025, adjusted by deals: about 15% for the EU and Japan, 10% for the UK, and higher for countries without deals.",
                who=[W("Donald Trump", "Set the final rates"), W("EU, Japan, UK, Vietnam and others", "Signed framework deals")],
                sources=[S("The White House", "Further Modifying the Reciprocal Tariff Rates",
                           "https://www.whitehouse.gov/presidential-actions/2025/07/further-modifying-the-reciprocal-tariff-rates/", "2025-07-31"), YALE]),
              N("2025-11-14", "Tariffs lifted on beef, coffee, bananas", "response",
                "Facing voter anger over grocery prices, the White House exempted a list of farm goods the US can't grow enough of, including coffee, tea, bananas, beef and some fertilizers.",
                why="An admission that the tariffs were raising food prices.",
                who=[W("Donald Trump", "Signed the order"), W("Grocery shoppers", "Paying record beef and coffee prices")],
                sources=[S("The White House", "Fact Sheet: President Trump Modifies the Scope of the Reciprocal Tariffs with Respect to Certain Agricultural Products",
                           "https://www.whitehouse.gov/fact-sheets/2025/11/fact-sheet-following-trade-deal-announcements-president-donald-j-trump-modifies-the-scope-of-the-reciprocal-tariffs-with-respect-to-certain-agricultural-products/", "2025-11-14")]),
          ]),
        N("2025-07-30", "Duty-free small parcels end", "policy",
          "The 'de minimis' rule let packages under $800 enter tax-free. It ended for China in May 2025 and for every country on August 29, 2025.",
          why="Cheap online orders from sites like Shein and Temu now pay tariffs and fees, so those prices rose.",
          who=[W("Donald Trump", "Ordered the change"), W("Shein, Temu and other online sellers", "Lost the tax-free route"),
               W("US Customs and Border Protection", "Now inspects and taxes millions of parcels")],
          sources=[S("The White House", "Suspending Duty-Free De Minimis Treatment for All Countries",
                     "https://www.whitehouse.gov/presidential-actions/2025/07/suspending-duty-free-de-minimis-treatment-for-all-countries/", "2025-07-30")]),
        N("2025-05-15", "Who ends up paying", "mechanism",
          "The importer pays the tariff at the border. The question is how much of it reaches shelf prices. Evidence through 2026 says most of it.",
          who=[W("Importers", "Pay the duty"), W("Retailers", "Decide how much to pass on"), W("Consumers", "Pay the rest"), W("Economists", "Measured the split")],
          sources=[PIIE_WHO],
          children=[
              N("2025-05-15", "Walmart warns of price rises", "event",
                "Walmart said tariffs were too big to absorb and prices would rise. Trump replied that Walmart should 'eat the tariffs'.",
                who=[W("Walmart (Doug McMillon)", "Largest US retailer"), W("Donald Trump", "Told Walmart not to pass costs on")],
                sources=[S("PBS NewsHour", "Walmart will raise prices due to tariff costs", "https://www.pbs.org/newshour/economy/walmart-will-raise-prices-due-to-tariff-costs", "2025-05-15"),
                         S("Axios", "Trump threatens Walmart, demands it 'eat the tariffs'", "https://www.axios.com/2025/05/17/trump-walmart-tariffs", "2025-05-17")]),
              N("2026-08-03", "Studies: US buyers paid about 90%", "debate",
                "Several 2026 studies find US buyers (firms and consumers) bore about 90% of the 2025 tariffs. One finds full pass-through to consumer prices after about seven months; another finds about 0.8 points added to the CPI by early 2026.",
                who=[W("Kimberly Clausing and Maurice Obstfeld (PIIE)", "Reviewed the research"), W("Alberto Cavallo and coauthors", "Tracked prices online"),
                     W("Mary Amiti and coauthors", "Measured pass-through")],
                sources=[PIIE_WHO]),
              N("2026-08-03", "Shrinkflation hides part of it", "mechanism",
                "One study finds retailers replaced products with smaller or cheaper versions, so price indexes understate how much tariffs raised costs.",
                who=[W("Retailers and brands", "Changed products"), W("Bai, Jaccard and Stumpner", "Authors of the study")],
                sources=[PIIE_WHO]),
          ]),
        N("2026-02-20", "Supreme Court strikes down emergency tariffs", "event",
          "In Learning Resources v. Trump, the Court ruled 6-3 that IEEPA does not let the president impose tariffs, voiding the fentanyl and 'Liberation Day' tariffs. Section 232 metal and car tariffs were not affected.",
          why="The ruling cut the average tariff rate sharply on paper, but the administration replaced most of it within days and months.",
          who=[W("Chief Justice John Roberts", "Wrote the majority opinion"), W("Learning Resources and hand2mind", "Toy makers that sued"),
               W("V.O.S. Selections and 11 other plaintiffs", "Small businesses and 12 states that sued"), W("Donald Trump", "Ended IEEPA collections the same day")],
          sources=[CFR_SCOTUS, S("SCOTUSblog", "A breakdown of the court's tariff decision", "https://www.scotusblog.com/2026/02/a-breakdown-of-the-courts-tariff-decision/", "2026-02"),
                   S("The White House", "Ending Certain Tariff Actions", "https://www.whitehouse.gov/presidential-actions/2026/02/ending-certain-tariff-actions/", "2026-02-20")],
          children=[
              N("2026-02-24", "10% 'bridge' tariff for 150 days", "policy",
                "Trump used Section 122 of the Trade Act of 1974, which allows a tariff of up to 15% for 150 days, to put a 10% duty on most imports through July 24, 2026.",
                who=[W("Donald Trump", "Imposed it"), W("Congress", "Did not extend it")],
                sources=[S("The White House", "Fact Sheet: President Trump Imposes a Temporary Import Duty to Address Fundamental International Payment Problems",
                           "https://www.whitehouse.gov/fact-sheets/2026/02/fact-sheet-president-donald-j-trump-imposes-a-temporary-import-duty-to-address-fundamental-international-payment-problems/", "2026-02"),
                         CFR_SCOTUS]),
              N("2026-02-21", "Importers chase refunds", "event",
                "Importers are owed refunds with interest on IEEPA duties they paid. The cases went back to the Court of International Trade, and customs refunds are expected to be slow.",
                why="Refunds go to importers, not to shoppers who already paid higher prices.",
                who=[W("US Customs and Border Protection", "Processes refunds"), W("Court of International Trade", "Oversees the remanded cases"), W("Importers", "Filing claims")],
                sources=[CFR_SCOTUS]),
              N("2026-07-24", "Tariffs rebuilt under Section 301", "policy",
                "USTR opened a Section 301 case against 60 trading partners in March, citing failure to ban forced-labor goods. From July 24, 2026 most of their goods pay 10% or 12.5%, covering about 99% of imports from them.",
                why="It restored a broad tariff wall almost as the 150-day bridge expired, so import costs did not fall back.",
                who=[W("USTR (Jamieson Greer)", "Ran the investigation"), W("60 trading partners", "Including the EU, Japan, India, Mexico, Canada"),
                     W("Burlap and Barrel, Collective Horology", "Filed a class action"), W("Learning Resources and others", "Sued again")],
                sources=[S("Morgan Lewis", "US administration rebuilds global tariff program under Section 301",
                           "https://www.morganlewis.com/pubs/2026/07/us-administration-rebuilds-global-tariff-program-under-section-301", "2026-07"),
                         S("Holland & Knight", "New Section 301 forced-labor tariffs imposed on 60 countries",
                           "https://www.hklaw.com/en/insights/publications/2026/07/and-the-tariff-beat-goes-on", "2026-07")]),
          ]),
    ])

# ---------- 13. Iran war ----------
iran = N("2026-02-28", "War with Iran shuts Hormuz", "event",
    "On February 28, 2026 the US and Israel launched strikes on Iran. Iran's Revolutionary Guard attacked shipping and Gulf energy sites, and traffic through the Strait of Hormuz, which normally carries about a fifth of the world's oil, nearly stopped. "
    "The IEA called it the largest supply disruption in the history of the oil market.",
    why="Oil passed $100 a barrel within days. US gasoline went from $2.98 the day before the war to $4.15 by April, and the March 2026 CPI jumped 0.9% in a single month.",
    who=[W("United States and Israel", "Launched the strikes"), W("Iran (IRGC)", "Closed the strait and hit shipping and energy sites"),
         W("Gulf producers (Saudi Arabia, Qatar, UAE, Iraq, Kuwait)", "Cut output"), W("Shipping insurers", "Pulled cover"), W("International Energy Agency", "Released emergency stocks")],
    sources=[IEMED, PBS_MAR26,
             S("Al Jazeera", "How US-Israel attacks on Iran threaten the Strait of Hormuz, oil markets", "https://www.aljazeera.com/news/2026/3/1/how-us-israel-attacks-on-iran-threaten-the-strait-of-hormuz-oil-markets", "2026-03-01")],
    children=[
        N("2026-03-01", "Strait of Hormuz closes", "event",
          "The IRGC declared the strait closed and enforced it with drone and missile attacks. Insurers withdrew cover and traffic fell from about 130 ships a day to almost none.",
          who=[W("Iran (IRGC)", "Attacked ships"), W("P&I insurance clubs", "Withdrew or repriced cover"), W("Saudi Arabia and UAE", "Bypass pipelines carry only about 30% of normal flows")],
          sources=[IEMED, AJ_JUL]),
        N("2026-03-18", "Gulf gas and oil plants hit", "event",
          "QatarEnergy halted LNG exports, then Iran struck Ras Laffan after Israel hit Iran's South Pars field, crippling about 17% of Qatar's LNG capacity for years. Saudi, UAE and Iraqi sites were also targeted.",
          why="Damaged plants keep supply short even after the shooting stops.",
          who=[W("Israel", "Struck South Pars"), W("Iran", "Struck Ras Laffan and Gulf oil fields"), W("QatarEnergy", "Supplies about 18% of world LNG"), W("Saudi Aramco", "Ras Tanura refinery targeted")],
          sources=[IEMED]),
        N("2026-03-11", "IEA releases emergency oil", "response",
          "The International Energy Agency coordinated a release of strategic reserves, only the sixth in its history.",
          why="Reserves soften a shock but run down. By autumn, low stocks left the world with few buffers.",
          who=[W("International Energy Agency", "Coordinated the release"), W("Member governments", "Released stocks")],
          sources=[IEMED]),
        N("2026-06-17", "Truce, then fighting resumes", "event",
          "The US and Iran signed a memorandum on ending the war on June 17 and oil fell back. In July, the two traded strikes again over control of the strait and traffic dropped.",
          who=[W("United States (CENTCOM)", "Struck Iranian targets"), W("Iran", "Attacked ships and Gulf states")],
          sources=[AJ_JUL]),
        N("2026-09-05", "Why pump prices stayed high", "mechanism",
          "Even after Hormuz partly reopened, gasoline hit a record Labor Day average of $4.14 and diesel a record $5.85, and gasoline was up 37% in a year by October.",
          who=[W("AAA", "Tracks pump prices"), W("Chris Wright", "Energy Secretary")],
          sources=[PBS_LABOR, CNN_OCT, CPI_OCT26],
          children=[
              N("2026-09-06", "Shipping and insurance costs soar", "mechanism",
                "Hiring a supertanker from the Gulf to China rose from about $65,000 a day to $1.6 million, and moving a barrel out of the Gulf from about $2 to $33.",
                who=[W("Tanker owners", "Charge war-risk rates"), W("Insurers", "Charge $30-40 million per round trip"), W("Crews", "Paid up to $25,000 a trip")],
                sources=[CNN_OCT]),
              N("2026-09-07", "US refineries maxed out", "mechanism",
                "US refineries ran at about 98% of capacity in late summer, leaving no room to make more fuel, and seasonal maintenance and hurricane risk cut into output.",
                who=[W("US refiners", "Running flat out")],
                sources=[PBS_LABOR, CNN_OCT]),
              N("2026-09-08", "Russian and Chinese fuel exports cut", "mechanism",
                "Ukrainian drones keep hitting Russian refineries and Russia limited fuel exports. China also restricted its fuel exports.",
                why="Less diesel and gasoline on the world market raises the global price the US pays.",
                who=[W("Ukraine", "Drone strikes on refineries"), W("Russia", "Limited exports"), W("China", "Restricted exports")],
                sources=[PBS_LABOR, CNN_OCT]),
              N("2026-09-09", "Red Sea attacks", "event",
                "Houthi drone and missile attacks disrupted the Bab al-Mandeb strait, the other key Middle East shipping chokepoint.",
                who=[W("Houthis (Yemen)", "Attacked ships")],
                sources=[CNN_OCT]),
              N("2026-09-10", "Stockpiles run low", "mechanism",
                "Commercial and emergency stocks were drawn down heavily after the spring release, so traders pay a premium for scarce barrels.",
                who=[W("IEA members", "Already used reserves"), W("Traders", "Pay up for physical oil")],
                sources=[CNN_OCT]),
          ]),
    ])

# ---------- 14. Fed under Warsh ----------
warsh = N("2026-09-16", "Fed starts raising rates again", "response",
    "Kevin Warsh replaced Jerome Powell as Fed chair in May 2026. With inflation rising again, the Fed raised rates on September 16, 2026, held at 3.75-4% on October 28, and meets again December 9-10.",
    why="Warsh said inflation was 'too high' and had been for a long time, and that recent readings showed no real improvement in the underlying trend.",
    who=[W("Kevin Warsh", "Fed chair since May 2026"), W("Federal Reserve (FOMC)", "Votes on rates"),
         W("Lisa Cook and Beth Hammack", "Voted for another hike in October"), W("Donald Trump", "Has pressed the Fed for lower rates")],
    sources=[S("IBTimes", "Warsh strikes hawkish tone after delivering rate hike", "https://www.ibtimes.com/warsh-strikes-hawkish-tone-after-delivering-rate-hike-readings-do-not-tell-me-underlying-trends-3807535", "2026-09-16"),
             S("Stock Analysis", "Fed holds rates steady at 3.75% to 4.00% in a 10-2 vote", "https://stockanalysis.com/news/fed-holds-rates-steady-oct-2026/", "2026-10-28")],
    children=[
        N("2026-05-13", "Warsh confirmed as Fed chair", "event",
          "The Senate confirmed Trump's pick Kevin Warsh to succeed Powell, whose term as chair ended in May. Powell said he would stay on the Fed board.",
          who=[W("Kevin Warsh", "New chair"), W("Senate", "Confirmed him"), W("Jerome Powell", "Stayed on as a governor"), W("Donald Trump", "Nominated Warsh")],
          sources=[S("OPB / NPR", "Senate confirms Kevin Warsh as next chair of the Federal Reserve", "https://www.opb.org/article/2026/05/13/senate-confirms-kevin-warsh-as-next-chair-of-the-federal-reserve/", "2026-05-13"),
                   S("PBS NewsHour", "Powell says he will stay on Fed board after chair term ends", "https://pbs.org/newshour/show/powell-says-he-will-stay-on-fed-board-after-chair-term-ends-addressing-trumps-attacks")]),
    ])

# ---------- 15. now ----------
now = N("2026-09-30", "Inflation back up to 3.7%", "effect",
    "After falling to 2.4% in February 2026, inflation rose to 3.3% in March and 3.7% in September, its highest since May. Energy alone added about 1.3 points. "
    "Prices rose another 0.4% in October; BLS can't publish a 12-month rate for October because the 2025 government shutdown stopped data collection a year earlier.",
    who=[W("U.S. Bureau of Labor Statistics", "Measures the CPI")],
    sources=[CPI_OCT26, PBS_MAR26,
             S("Omni Calculator", "US inflation hit 3.7% in September. Here's the one category behind a third of it",
               "https://www.omnicalculator.com/insights/finance/gas-prices-are-pushing-us-inflation-up-more-than-rent", "2026-10-16")])

topic = {
    "id": "high-inflation",
    "title": "High inflation",
    "place": "United States",
    "question": "Why have prices risen so fast since 2021?",
    "summary": "US consumer prices rose 9.1% in the year to June 2022, the fastest in 40 years. Inflation cooled to about 2.4% by early 2026, then climbed back to 3.7% in September 2026 as an oil shock landed on top of new tariffs. Each station is one reason; tap it to break it down.",
    "color": "#e0352b",
    "asOf": "2026-12-09",
    "status": "ongoing",
    "sources": [BLS_CPI, FRED_CPI, BB],
    "children": [supply, stimulus, fed_easy, labor, eggs, ukraine, profits, peak, fed_hikes, housing, power, tariffs, iran, warsh, now],
}


def count(n, d=1):
    kids = n.get("children", [])
    return 1 + sum(count(k, d + 1)[0] for k in kids), max([d] + [count(k, d + 1)[1] for k in kids])


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(topic, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    nodes = sum(count(c)[0] for c in topic["children"])
    depth = max(count(c)[1] for c in topic["children"])
    print(f"wrote {OUT} - {nodes} nodes, depth {depth}")
