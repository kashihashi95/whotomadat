"""Builds data/events.json from real news, Nov 29 - Dec 5, 2026.

Headlines are the outlets' own where we could read them; where a page could not be
fetched, the title is a short description of the linked article.
Run from the repo root: python tools/week_2026_12_05.py
"""
import json, pathlib

def S(outlet, kind, title, url):
    return {"outlet": outlet, "type": kind, "title": title, "url": url}

def stop(time, title, summary, *sources):
    return {"time": time, "title": title, "summary": summary, "sources": list(sources)}

LINES = [
    {"id": "nvidia", "name": "Nvidia China-spy scandal", "color": "#76b900", "status": "ongoing"},
    {"id": "congress", "name": "New Congress takes shape", "color": "#1d6fd6", "status": "ongoing"},
    {"id": "ai", "name": "AI and cyber security", "color": "#14b8c4", "status": "ongoing"},
    {"id": "iran", "name": "Iran war and Hormuz", "color": "#e0352b", "status": "ongoing"},
    {"id": "israel", "name": "Israel's next government", "color": "#7a4ad8", "status": "ongoing"},
    {"id": "ukraine", "name": "Russia's war in Ukraine", "color": "#f2c200", "status": "ongoing"},
    {"id": "forthood", "name": "Fort Hood gunman's execution", "color": "#ef8400", "status": "ended"},
    {"id": "buffett", "name": "Warren Buffett dies", "color": "#9aa4b8", "status": "ended"},
]

AP, RT, BBC, NYT, AX, PO, HILL = "AP News", "Reuters", "BBC News", "The New York Times", "Axios", "POLITICO", "The Hill"
EV = []
def ev(date, lines, title, summary, *branch):
    EV.append({"id": f"e{len(EV) + 1:03d}", "date": date, "lines": lines, "title": title, "summary": summary, "branch": list(branch)})

# ---------- AI and cyber security ----------
ev("2026-11-30", ["ai"], "Anthropic pauses its next model",
   "Anthropic delays pretraining its next model over safety concerns and says an unreleased model found a flaw in next-generation encryption math.",
   stop("Nov 30", "Pretraining delayed", "Dario Amodei says pretraining of the next model waits until at least January 2027.",
        S(AX, "Tech", "AI leaders publish essay on pacing AI, as Anthropic delays next model", "https://www.axios.com/2026/11/30/new-essay-pacing-ai-delay")),
   stop("Nov 30", "Encryption finding", "An unreleased model found a theoretical attack on lattice-based encryption standards. Anthropic says current systems are not at immediate risk.",
        S(AP, "Wire", "Anthropic says its AI found flaws in next-generation encryption standards", "https://apnews.com/article/anthropic-encryption-cryptography-lattice-88c9148acb39fb23fc344f0f53cd1596")),
   stop("Dec 1", "Industry reacts", "Sam Altman and Greg Brockman propose limits on AI surpassing human intelligence; Mustafa Suleyman says labs should stop building models they can't control.",
        S("Democracy Now!", "Broadcast", "Headlines for December 1, 2026", "https://www.democracynow.org/2026/12/1/headlines")))

ev("2026-12-01", ["ai"], "Canada hit by AI-assisted intrusion",
   "Canada's government says attackers apparently using AI tools were inside its networks for weeks. Some public websites may go offline.",
   stop("Dec 1", "Intrusion disclosed", "The Office of the Chief Information Officer detects weeks of unauthorized activity and warns of website outages during patching.",
        S(AP, "Wire", "Canada detects AI-assisted cyberattack on government networks", "https://apnews.com/article/canada-ai-cyberattack-6414f4539cba0da4da2fa724f6e36a37")),
   stop("Nov 30", "College Board breach", "Hackers likely used AI tools to get into student accounts on the test-registration and financial-aid system.",
        S(NYT, "National", "College Board hacked, likely with help from AI", "https://www.nytimes.com/2026/11/30/us/college-board-hacked-data-ai.html")),
   stop("Nov 30", "FBI launches Countershift", "A new FBI program to help businesses, local governments and utilities defend against AI-enabled attacks, running to March 2027.",
        S(AX, "Tech", "FBI launches program to counter AI cyberattacks", "https://www.axios.com/2026/11/30/fbi-program-ai-cyberattacks")),
   stop("Dec 2", "Data was stolen", "Canada's defence minister confirms theft: about 125,000 documents from the export-permit system; 4,600 people and firms notified.",
        S(AP, "Wire", "Canada says data was stolen in AI-linked cyberattack", "https://apnews.com/article/canada-cyberattack-carney-artificial-intelligence-ai-data-compromised-4cc18333bebf1a7a27f72a5de243c35c")))

ev("2026-12-02", ["ai"], "Tech giants: update encryption now",
   "After an NSA warning that AI discoveries threaten encryption, OpenAI, Anthropic, Microsoft, Google and four others urge organizations to upgrade as soon as possible.",
   stop("Dec 2", "Joint warning", "Eight companies tell organizations to update their encryption systems as soon as possible.",
        S(BBC, "International", "Tech firms urge urgent encryption upgrades after NSA AI warning", "https://www.bbc.co.uk/news/articles/cm9w9xrkqk5no")),
   stop("Dec 1", "Greece ministries hacked", "Greece's cyber agency says a Chinese group may be behind an attack on the foreign and justice ministries.",
        S(RT, "Wire", "Greek agency says Chinese group may be behind cyberattack on government ministries", "https://www.reuters.com/legal/litigation/greek-agency-says-chinese-group-may-be-behind-cyberattack-government-ministries-2026-12-01/")))

ev("2026-12-04", ["ai", "iran"], "Iran-linked hackers hit US jails",
   "The Handala group says it stole inmate data from jails in several states and used jail tablets to send bomb threats. Parts of the claim check out.",
   stop("Dec 4", "Jails breached", "Jail officials and a review of the data corroborate parts of Handala's claim.",
        S(RT, "Wire", "Iran-linked hackers steal US inmate data, send bomb threats to jails", "https://www.reuters.com/world/us/iran-linked-hackers-steal-us-inmate-data-send-bomb-threats-jails-2026-12-04/")),
   stop("Dec 4", "Gates: weekly attacks ahead", "At Axios' AI+ summit, Bill Gates predicts headline cyberattacks every week and more reliance on AI for defense.",
        S(AX, "Tech", "Bill Gates warns of frequent AI-driven cyberattacks", "https://www.axios.com/2026/12/04/ai-risks-bill-gates-microsoft-cyberattacks"),
        S(AX, "Tech", "Rep.-elect Scott Wiener wants Congress to act on AI in 100 days", "https://www.axios.com/2026/12/03/scott-wiener-rep-elect-ai")))

# ---------- Nvidia ----------
ev("2026-11-30", ["nvidia"], "House Intel cut from Huang session",
   "House Intelligence Committee leaders are dropped from the group set to question Nvidia CEO Jensen Huang behind closed doors.",
   stop("Nov 30", "Panel reshuffled", "House Foreign Affairs takes the lead; chair Brian Mast expects Huang to invoke executive privilege.",
        S(PO, "Politics", "House Intel committee dropped from Jensen Huang hearing", "https://www.politico.com/live-updates/2026/11/30/congress/house-intel-committee-dropped-from-jensen-huang-hearing-01184859")))

ev("2026-12-01", ["nvidia"], "Huang's 12-hour closed-door interview",
   "Jensen Huang is questioned for 12 hours about his relationship with alleged Chinese spy Alice Huang and whether chips reached China.",
   stop("Dec 1", "Interview begins", "Lawmakers press Huang on the affair and on export-control violations.",
        S("Democracy Now!", "Broadcast", "Nvidia CEO Jensen Huang meets with House lawmakers for closed-door interview", "https://www.democracynow.org/2026/12/1/headlines")),
   stop("Dec 1", "Huang denies leaks", "Huang says he shared no confidential information. Commerce Secretary Lutnick drops his plan to skip a Senate hearing.",
        S(AX, "Tech", "Huang sits for 12-hour interview as lawmakers probe Nvidia", "https://www.axios.com/2026/12/02/vance-huang-nvidia-congress-interview-khanna")))

ev("2026-12-02", ["nvidia"], "Nvidia's lawyer contradicts Huang",
   "Nvidia's general counsel tells lawmakers he was surprised to learn of the relationship, contradicting Huang. Prosecutors subpoena Nvidia in chip-smuggling probes.",
   stop("Dec 2", "Counsel's testimony", "Rep. John Moolenaar says Tim Teter's account contradicts Huang's.",
        S(AP, "Wire", "Nvidia lawyer's testimony contradicts Huang, lawmaker says", "https://apnews.com/article/jensen-huang-nvidia-trump-lutnick-chinese-spy-8772e75cc4e79ade3701c82ce4a9f697"),
        S(HILL, "Politics", "Nvidia attorney testifies on China spy", "https://thehill.com/policy/technology/6255672-nvidia-attorney-testifies-china-spy/")),
   stop("Dec 2", "DOJ subpoenas", "Nvidia is treated as a witness, not a target, in export-control cases.",
        S(RT, "Wire", "US DOJ sends subpoenas to Nvidia to help in chip smuggling probes", "https://www.reuters.com/business/us-doj-sends-subpoenas-nvidia-help-chip-smuggling-probes-bloomberg-news-reports-2026-12-02/")),
   stop("Dec 2", "More hearings booked", "Lutnick will testify publicly on Dec 17; House Intel chair Rick Crawford wants Huang on Dec 9; Mast says the scandal reaches into the administration.",
        S(PO, "Politics", "Lutnick to testify publicly before Senate Banking", "https://www.politico.com/live-updates/2026/12/02/congress/lutnick-gop-nvidia-banking-hearing-senate-scott-01190585"),
        S(PO, "Politics", "House Intelligence chair wants classified briefing with Huang", "https://www.politico.com/live-updates/2026/12/02/congress/house-intelligence-chair-wants-classified-briefing-with-huang-01190713"),
        S(AX, "Politics", "Brian Mast: Nvidia scandal is larger than Huang", "https://www.axios.com/2026/12/03/brian-mast-huang-nvidia-scandal-larger")))

ev("2026-12-03", ["nvidia", "congress"], "Huang testifies to the Senate",
   "Before the Senate Banking Committee, Huang admits he kept seeing Alice Huang after Nvidia stopped selling to Megaspeed, and says chips were likely smuggled to China.",
   stop("Morning", "Opening statement", "\"I did not believe Megaspeed was diverting chips to China,\" Huang says ahead of the hearing.",
        S("CNBC", "Business", "'I did not believe Megaspeed was diverting chips to China,' Jensen Huang says ahead of public hearing", "https://www.cnbc.com/2026/12/03/jensen-huang-nvidia-congress-testimony.html")),
   stop("Hearing", "Grilled by senators", "Huang says lawyers told him he didn't need to disclose the relationship; Sen. Warren vows to keep pressing.",
        S("CBS News", "National", "Nvidia CEO Jensen Huang faces blistering questions on chip scandal from skeptical senators", "https://www.cbsnews.com/live-updates/jensen-huang-nvidia-testimony-senate-banking-china-ai-chips/"),
        S("CNBC", "Business", "Nvidia CEO Jensen Huang Senate testimony recap", "https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html"),
        S("Tech Policy Press", "Transcript", "Transcript of Nvidia CEO Jensen Huang's Testimony Before the Senate Banking Committee", "https://www.techpolicy.press/transcript-of-nvidia-ceo-jensen-huangs-testimony-before-the-senate-banking-committee/")),
   stop("Afternoon", "Takeaways", "The committee authorizes a subpoena for Lutnick if he backs out.",
        S("NPR", "Radio", "Four takeaways from Nvidia CEO Jensen Huang's Senate testimony", "https://www.npr.org/2026/12/03/nx-s1-6062183/takeaways-nvidia-jensen-huang-senate-testimony"),
        S("PBS NewsHour", "Broadcast", "3 takeaways from Nvidia CEO Jensen Huang's Senate testimony", "https://www.pbs.org/newshour/politics/3-takeaways-from-nvidia-ceo-jensen-huangs-senate-testimony"),
        S(AX, "Politics", "Senate panel authorizes Lutnick subpoena", "https://www.axios.com/2026/12/03/lutnick-subpoena-nvidia-jensen-huang")),
   stop("Dec 3", "Chips and an Iranian satellite", "Documents say Nvidia chips trained the AI of a Chinese satellite later sold to Iran's Revolutionary Guards and used to target US bases.",
        S("CNBC", "Business", "Nvidia chips helped train satellite AI later used by Iran, documents show", "https://www.cnbc.com/2026/12/03/nvidia-china-iran-satellite-attack.html")))

# ---------- Congress ----------
ev("2026-12-01", ["congress"], "Schumer holds on; House clears big bills",
   "Senate Democrats keep Chuck Schumer as leader 38-12 over Chris Van Hollen. The House passes Epstein files and permitting bills.",
   stop("Dec 1", "Schumer beats insurgent", "A secret-ballot vote keeps Schumer as majority leader for the new Congress.",
        S("MPR News", "Public radio", "Schumer is reelected Democratic leader, defeating an insurgent challenge from Van Hollen", "https://www.mprnews.org/story/2026/12/01/schumer-is-reelected-democratic-leader-defeating-an-insurgent-challenge-from-van-hollen"),
        S(NYT, "Politics", "Schumer defeats Van Hollen for Senate majority leader", "https://www.nytimes.com/2026/12/01/us/politics/schumer-van-hollen-senate-majority-leader-contest.html")),
   stop("Dec 1", "Markey reveals his vote", "Sen. Ed Markey says he voted for Van Hollen.",
        S("GBH News", "Public radio", "Schumer reelected Democratic leader; Markey reveals he voted for rival Van Hollen", "https://www.wgbh.org/news/politics/2026-12-01/schumer-reelected-democratic-leader-markey-reveals-he-voted-for-rival-van-hollen")),
   stop("Dec 1", "Epstein files act passes", "The Epstein Files Transparency Act II passes 419-4, giving victims and state prosecutors new tools.",
        S(AX, "Politics", "House passes new Epstein files bill", "https://www.axios.com/2026/12/01/epstein-files-trump-massie-khanna-house-vote")),
   stop("Dec 1", "Permitting overhaul passes", "A 249-176 vote to speed reviews of big projects and limit lawsuits; Trump is expected to sign it.",
        S(NYT, "Climate", "House passes bill to overhaul environmental permitting", "https://www.nytimes.com/2026/12/01/climate/house-pass-baaja-permitting-energy.html"),
        S(RT, "Wire", "Trump to sign energy permitting bill Thursday, White House official says", "https://www.reuters.com/legal/litigation/trump-sign-energy-permitting-bill-thursday-white-house-official-says-2026-12-02/")))

ev("2026-12-04", ["congress"], "Democrats reach 260 House seats",
   "Jake Johnson flips Minnesota's 1st District after a recount, giving Democrats their largest House majority since 1990.",
   stop("Dec 3", "Jeffries and Trump talk", "Their first call since the midterms covers healthcare and immigration.",
        S(PO, "Politics", "Trump and Jeffries talk for first time since midterms", "https://www.politico.com/live-updates/2026/12/03/congress/trump-jeffries-talk-01191731")),
   stop("Dec 4", "MN-1 recount ends", "Johnson's win over Brad Finstad holds after the recount.",
        S(AP, "Wire", "Democrat Jake Johnson wins Minnesota House seat after recount", "https://apnews.com/article/minnesota-house-recount-finstad-johnson-82cf2d0c9ab5acfe11a800e54cb0e369")),
   stop("Dec 3", "Counting the money", "MAGA Inc. spent $471 million on the midterms and ended with $3.5 million.",
        S(NYT, "Politics", "MAGA Inc. spent $471 million in the midterms", "https://www.nytimes.com/2026/12/03/us/politics/trump-maga-inc-midterm-elections-republican-party.html")))

# ---------- Iran ----------
ev("2026-11-30", ["iran"], "Tehran threatens economic damage",
   "Mohsen Rezaei tells CNN Iran would inflict severe economic harm, including on US data centers in the region, if Trump restarts the war.",
   stop("Nov 30", "Rezaei interview", "Iran's security council secretary also vows to break the US naval blockade reimposed four months ago.",
        S("CNN", "International", "Iran warns of severe economic damage if US restarts war", "https://edition.cnn.com/2026/11/30/middleeast/iran-us-mohsen-rezaei-intl-latam-hnk")))

ev("2026-12-01", ["iran", "israel"], "US talks Israel out of striking Iran",
   "Netanyahu sought US backing for an attack on Iran and was rebuffed; Israel held off without a promise of help against a counterattack.",
   stop("Dec 1", "Strike called off", "Officials from two Middle Eastern countries say Israel came close to striking this week.",
        S(AP, "Wire", "US discouraged Netanyahu from striking Iran, officials say", "https://apnews.com/article/israel-iran-us-netanyahu-trump-strike-war-28df857a8d51388d7fc00c06fbdd1bd7")),
   stop("Dec 1", "Coalition angle", "CNN reports Netanyahu also sought support from rival Gadi Eisenkot, who is forming the next government.",
        S("Democracy Now!", "Broadcast", "Netanyahu sought US support for attack on Iran but was rebuffed", "https://www.democracynow.org/2026/12/1/headlines")))

ev("2026-12-02", ["iran"], "Bessent: 'Economic Outcast' working",
   "The Treasury says its campaign to isolate Iran's economy is biting, and moves to cut a Pakistani bank's UAE branches off from dollars.",
   stop("Dec 2", "Treasury claims success", "Bessent: the US \"will not relent\" until Iran gives up any path to a nuclear weapon.",
        S(RT, "Wire", "US Treasury says its moves to isolate Iran's economy are working", "https://www.reuters.com/business/finance/us-treasury-says-its-moves-isolate-irans-economy-are-working-2026-12-02/")),
   stop("Dec 2", "Bank cut off", "United Bank Limited's UAE branches accused of moving hundreds of millions for Iran.",
        S(RT, "Wire", "US Treasury moves to block UAE branches of Pakistan's United Bank Limited over Iran", "https://www.reuters.com/world/us-treasury-moves-block-uae-branches-pakistans-united-bank-limited-over-iran-2026-12-02/")),
   stop("Dec 3", "Blackouts in Tehran", "Bessent cites unpaid government salaries and daily blackouts; Iran hosts Eurasian neighbors to show sanctions' limits.",
        S(HILL, "Politics", "Bessent calls Iran 'Economic Outcast' the greatest campaign", "https://thehill.com/homenews/administration/6257611-bessent-iran-economic-outcast-greatest-campaign/"),
        S(AP, "Wire", "Iran hosts neighbors as US sanctions bite", "https://apnews.com/article/iran-war-us-trade-sanctions-borders-72c4a0233025b1b9a42630ab5baee5fa")))

ev("2026-12-03", ["iran"], "Mines keep hitting tankers",
   "Iran's Revolutionary Guards say another tanker exploded on a mine leaving Hormuz by the route Iran calls unauthorized, despite US air cover.",
   stop("Dec 1", "Three tankers hit", "The IRGC Navy says three tankers struck mines trying to leave the strait; one caught fire.",
        S(RT, "Wire", "Iran says three tankers hit naval mines near Strait of Hormuz", "https://www.reuters.com/world/middle-east/iran-says-three-tankers-hit-naval-mines-near-strait-hormuz-2026-12-01/")),
   stop("Dec 3", "Another explosion", "A tanker under US aircraft protection explodes and burns on the southern route.",
        S(RT, "Wire", "Iran's Revolutionary Guards say tanker hit sea mine in Strait of Hormuz", "https://www.reuters.com/world/middle-east/irans-revolutionary-guards-say-tanker-hit-sea-mine-strait-hormuz-2026-12-03/")))

ev("2026-12-05", ["iran"], "Five tankers burn in Hormuz",
   "The IRGC says five tankers caught fire after breaking its shipping rules. Separately, ships anchored off the UAE are struck by projectiles.",
   stop("Dec 4-5", "Attacks off Fujairah", "UKMTO logs four incidents near Fujairah and Dibba; several crew injured.",
        S("Al Jazeera", "International", "Five oil tankers catch fire in Strait of Hormuz, Iran says", "https://www.aljazeera.com/news/2026/12/5/five-oil-tankers-catch-fire-in-strait-of-hormuz-irgc-navy-says")),
   stop("Dec 5", "Iran's version", "The IRGC says the ships had switched off tracking to transfer oil, and repeats its warning to shipowners.",
        S("The Times of Israel", "Liveblog", "Dec. 5: Iran claims 5 oil tankers have exploded trying to transit Strait of Hormuz", "https://www.timesofisrael.com/liveblog-december-05-2026/")))

# ---------- Israel ----------
ev("2026-11-30", ["israel"], "Unity talks with Netanyahu collapse",
   "Eisenkot says talks on a unity government with Netanyahu's bloc have broken down, despite an offer of the first turn as prime minister.",
   stop("Nov 30", "Talks break down", "Netanyahu offers a rotation with Eisenkot going first; Eisenkot walks away.",
        S("Al Jazeera", "International", "December 6 deadline looms for Israel's government: Where do things stand?", "https://www.aljazeera.com/news/2026/12/5/december-6-deadline-looms-for-israels-government-where-do-things-stand")))

ev("2026-12-02", ["israel"], "Eisenkot signs coalition deals",
   "Eisenkot signs agreements with Yisrael Beiteinu, the Democrats and the Bennett-Lapid alliance, still short of 61 seats. Trump calls him.",
   stop("Dec 1", "Change bloc meets", "Bloc leaders meet to finalize the government.",
        S("The Times of Israel", "Liveblog", "Dec. 1: 'Change bloc' leaders meet to finalize government", "https://www.timesofisrael.com/liveblog-december-1-2026/")),
   stop("Dec 1", "Trump calls Eisenkot", "Trump says it was a \"very good conversation.\"",
        S(AX, "Politics", "Trump calls Eisenkot as Israel's next government forms", "https://www.axios.com/2026/12/01/eisenkot-trump-call-israel-netanyahu")),
   stop("Dec 2", "Deals signed", "Advisers say a swearing-in could come within days.",
        S(NYT, "International", "Eisenkot nears forming Israel's next government", "https://www.nytimes.com/2026/12/01/world/middleeast/eisenkot-coalition-forming-new-government.html"),
        S("The National", "International", "Eisenkot lines up key cabinet posts amid speculation he will stake claim without majority", "https://www.thenationalnews.com/news/mena/2026/12/02/israeli-government-eisenkot-lines-up-key-cabinet-posts-amid-speculation-he-will-stake-claim-without-majority/")))

ev("2026-12-03", ["israel"], "Bennett's party splits",
   "Bennett refuses a minority government that relies on Arab parties, but six of his lawmakers break away to negotiate with Eisenkot directly.",
   stop("Dec 3", "Back on track", "The defection puts Eisenkot's bid to oust Netanyahu back on course.",
        S(RT, "Wire", "Israel's Eisenkot back on track in bid to oust Netanyahu after brief coalition snag", "https://www.reuters.com/world/middle-east/israels-eisenkot-back-track-bid-oust-netanyahu-after-brief-coalition-snag-2026-12-03/")))

ev("2026-12-04", ["israel"], "Eisenkot: government next week",
   "Eisenkot rejects Netanyahu's offer of an October 7 state inquiry and a rotation, and says he'll take a government to a Knesset vote next week.",
   stop("Dec 4", "Offers rejected", "Eisenkot says he'll go to a vote even without a majority.",
        S("Euronews", "International", "Eisenkot promises new Israel government next week without Netanyahu", "https://www.euronews.com/2026/12/04/eisenkot-promises-new-israel-government-next-week-without-netanyahu")),
   stop("Dec 5", "Deadline Sunday", "His mandate expires Sunday night; UTJ's rabbis meet to decide whether to join.",
        S("The Jerusalem Post", "Israel", "Gadi Eisenkot expected to announce coalition on Sunday, with or without UTJ", "https://www.jpost.com/israel-news/politics-and-diplomacy/article-917198"),
        S("Al Jazeera", "International", "December 6 deadline looms for Israel's government: Where do things stand?", "https://www.aljazeera.com/news/2026/12/5/december-6-deadline-looms-for-israels-government-where-do-things-stand")))

# ---------- Ukraine ----------
ev("2026-11-30", ["ukraine"], "Rare daytime strikes on Kyiv",
   "Russia hits Kyiv at rush hour and strikes a key bridge in Cherkasy; shrapnel damages the UK ambassador's residence.",
   stop("Nov 30", "Overnight barrage", "Drones and missiles on Kyiv and other cities kill five and wound more than 20.",
        S(AP, "Wire", "Russian drones and missiles kill 5 across Ukraine", "https://apnews.com/article/russia-ukraine-zelenskyy-kyiv-missile-drones-moscow-d5fbe5175ca3b5deb4baa7a6e61319d5")),
   stop("Daytime", "Kyiv and Cherkasy", "Bridges over the Dnipro close; Zelenskyy says 4 ballistic and 36 cruise missiles and up to 100 drones were used.",
        S(BBC, "International", "Russia strikes Cherkasy bridge in rare daytime attack", "https://www.bbc.co.uk/news/articles/cxj0514zge6yo")),
   stop("Dec 2", "UK residence hit", "Moscow suggests Ukrainian air defenses caused the damage.",
        S(RT, "Wire", "Russia suggests damage to UK envoy's Kyiv residence may be result of Ukrainian air defences", "https://www.reuters.com/world/russia-suggests-damage-uk-envoys-kyiv-residence-may-be-result-ukrainian-air-2026-12-02/")))

ev("2026-12-01", ["ukraine"], "Envoys brief Senate; Rubio at NATO",
   "Witkoff and Kushner brief senators on peace talks. In Brussels, Rubio warns the war could spill into a wider conflict.",
   stop("Dec 1", "Classified briefing", "Kushner says Russia intends to find a way to end the war.",
        S(RT, "Wire", "Trump envoys give classified US Senate briefing as new Ukraine talks loom", "https://www.reuters.com/world/us/trump-envoys-give-classified-us-senate-briefing-new-ukraine-talks-loom-2026-12-01/"),
        S(AP, "Wire", "Kushner says Russia intends to end the war", "https://apnews.com/article/kushner-witkoff-russia-ukraine-war-talks-aa7684a961364bdc64522beede7dcbb6")),
   stop("Dec 2", "Rubio's warning", "Rubio says spillover dangers are \"almost unimaginable\"; any country can shoot down threats in its airspace.",
        S(RT, "Wire", "Rubio warns of Russia-Ukraine war spillover with 'unimaginable' dangers", "https://www.reuters.com/world/europe/rubio-warns-russia-ukraine-war-spillover-with-unimaginable-dangers-2026-12-02/"),
        S(RT, "Wire", "Any country with threat in its airspace has right to knock it down, says Rubio", "https://www.reuters.com/world/any-country-with-threat-its-airspace-has-right-knock-it-down-says-rubio-2026-12-01/")),
   stop("Dec 3", "Behind closed doors", "Rubio reportedly tells NATO officials Russia isn't serious about peace.",
        S("The Wall Street Journal", "Business", "Rubio told NATO officials Russia isn't serious about peace in Ukraine", "https://www.wsj.com/world/rubio-told-nato-officials-russia-isnt-serious-about-peace-in-ukraine-8d4afd14")))

ev("2026-12-02", ["ukraine"], "Kharkiv bus station struck",
   "A Russian strike on a Kharkiv bus station kills at least six. Kyiv says 60 Patriot interceptors still await US approval.",
   stop("Dec 2", "Bus station hit", "77 drones launched overnight, 57 downed, Ukraine's air force says.",
        S(AP, "Wire", "Russian strike on Kharkiv bus station kills at least 6", "https://apnews.com/article/russia-ukraine-war-kharkiv-attack-5f9fcd99992f6305a0a738c6a37637cc")),
   stop("Dec 2", "Plea for air defense", "Zelenskyy asks for interceptors, F-16 ammunition and faster production.",
        S(RT, "Wire", "Ukraine appeals for more air defences as 60 Patriot interceptors await Pentagon", "https://www.reuters.com/business/aerospace-defense/ukraine-appeals-more-air-defenses-60-patriot-interceptors-await-pentagon-2026-12-02/")))

ev("2026-12-03", ["ukraine"], "Kyiv mall hit, German embassy damaged",
   "At least four die in a strike on a shopping center in Kyiv's Obolon district. Germany summons Russia's ambassador.",
   stop("Dec 3", "Obolon strike", "The front of the German embassy is damaged.",
        S(BBC, "International", "Russian strike on Kyiv shopping centre kills four", "https://www.bbc.co.uk/news/articles/ck879rx3ywxxo")),
   stop("Dec 3", "Berlin responds", "Defence Minister Pistorius warns of potential escalation.",
        S(RT, "Wire", "Kyiv drone incident has potential for escalation, German defence minister says", "https://www.reuters.com/world/europe/kyiv-drone-incident-has-potential-escalation-german-defence-minister-says-2026-12-03/")),
   stop("Dec 3", "Ships near Odesa", "Russia says it hit two cargo ships carrying weapons; a strike in Kharkiv injures nine.",
        S(RT, "Wire", "Russia hits Ukraine's Kharkiv, cargo vessels near Odesa", "https://www.reuters.com/world/russia-hits-ukraines-kharkiv-cargo-vessels-near-odesa-2026-12-03/")))

ev("2026-12-04", ["ukraine"], "Fire at Russian nuclear center",
   "Five staff die in a fire at Russia's Federal Nuclear Center in Sarov; officials blame a powder charge, not a drone. Moscow also spreads a fake Burnham-Macron call.",
   stop("Dec 4", "Sarov fire", "Officials say radiation levels are normal.",
        S(RT, "Wire", "Russian nuclear research centre reports serious incident, says there is no risk", "https://www.reuters.com/world/russian-nuclear-research-centre-reports-serious-incident-says-there-is-no-risk-2026-12-04/"),
        S(BBC, "International", "Five killed in fire at Russian nuclear research centre", "https://www.bbc.co.uk/news/articles/c8zx9325q13eo")),
   stop("Dec 4", "Fake call", "The Kremlin reads out an invented transcript of a UK-France leaders' call; London and Paris call it fake.",
        S(PO, "Europe", "Fake call between Emmanuel Macron and Andy Burnham feeds Putin propaganda machine", "https://www.politico.eu/article/fake-call-between-emmanuel-macron-andy-burnham-feeds-putin-propaganda-machine/")),
   stop("Dec 4", "Buildup near Finland", "Satellite images show construction at five sites from Leningrad region to the Arctic.",
        S(RT, "Wire", "Russia expands military sites near Finland as tensions with Europe mount", "https://www.reuters.com/business/aerospace-defense/russia-expands-military-sites-near-finland-tensions-with-europe-mount-2026-12-04/")))

ev("2026-12-05", ["ukraine"], "Overnight barrage; Kaniv dam targeted",
   "Ballistic and cruise missiles hit Kyiv and several regions overnight; Russia targets the Kaniv dam on the Dnipro.",
   stop("Dec 4 evening", "Kyiv hit", "Missiles and drones strike Kyiv's Dniprovskyi district.",
        S("Kyiv Independent", "Ukraine", "Russian attacks kill 8, injure 59 across Ukraine over the past day as ballistic missiles target several oblasts", "https://kyivindependent.com/russian-attacks-kill-8-injure-59-across-ukraine-over-the-past-day-as-ballistic-missiles-target-several-oblasts/")),
   stop("Dec 5", "Toll rises", "Reports put the dead at twelve across Ukraine.",
        S("U.S. News", "Wire", "Twelve Killed by Russian Attacks on Ukraine, Key Dam Targeted", "https://www.usnews.com/news/world/articles/2026-12-05/four-killed-by-russian-attacks-on-ukraine-zelenskiy-says")))

# ---------- Fort Hood ----------
ev("2026-11-30", ["forthood"], "Judge pauses firing-squad execution",
   "A federal judge postpones the Dec. 3 execution of Nidal Hasan, who killed 13 at Fort Hood in 2009, and gives him until June 2027 to file.",
   stop("Nov 30", "Execution paused", "Hasan argues Trump and Hegseth acted out of racial and religious hatred.",
        S(NYT, "Politics", "Judge postpones execution of Fort Hood gunman", "https://www.nytimes.com/2026/11/30/us/politics/fort-hood-nidal-hasan-execution.html"),
        S("CourtListener", "Court record", "Order postponing the execution", "https://storage.courtlistener.com/recap/gov.uscourts.ksd.167836/gov.uscourts.ksd.167836.23.0_1.pdf")))

ev("2026-12-02", ["forthood"], "Appeals court lets it go ahead",
   "An appeals court reverses the pause; the Army sets the execution for Saturday at Fort Hood. Hasan asks the Supreme Court for a stay.",
   stop("Dec 2", "Pause reversed", "The Army says the execution will take place at Fort Hood.",
        S("The Wall Street Journal", "National", "Appeals court allows firing-squad execution of Fort Hood shooter", "https://www.wsj.com/us-news/law/appeals-court-allows-firing-squad-execution-of-fort-hood-shooter-def5b14e")),
   stop("Dec 3", "Supreme Court appeal", "Hasan's lawyers ask the justices to delay the Saturday execution.",
        S("NBC News", "National", "Fort Hood gunman appeals to Supreme Court to delay his Saturday execution", "https://www.nbcnews.com/politics/national-security/federal-appeals-court-rules-firing-squad-execution-nidal-hasan-back-rcna610968")))

ev("2026-12-05", ["forthood"], "Hasan executed by firing squad",
   "The Army executes Nidal Hasan at Fort Hood, more than 17 years after the massacre: the first military firing-squad execution since 1961.",
   stop("Dec 5", "Execution carried out", "The military confirms the execution.",
        S("Al Jazeera", "International", "US Army executes Fort Hood gunman Nidal Hasan by firing squad", "https://www.aljazeera.com/news/2026/12/5/us-executes-fort-hood-gunman-nidal-hasan-by-firing-squad"),
        S("CBS News", "National", "Fort Hood gunman Nidal Hasan executed by firing squad", "https://www.cbsnews.com/news/fort-hood-gunman-execution-firing-squad-today/")),
   stop("Dec 5", "Survivors speak", "Survivors and witnesses recount the day.",
        S("Fox News", "National", "Nidal Hasan executed by firing squad at Fort Hood, first since 1961", "https://www.foxnews.com/us/survivors-witnesses-recount-nidal-hasans-firing-squad-execution-17-years-after-fort-hood-attack"),
        S("KPRC Click2Houston", "Local", "Nidal Hasan executed by firing squad at Fort Hood more than 17 years after massacre", "https://www.click2houston.com/news/local/2026/12/05/nidal-hasan-set-to-be-executed-at-fort-hood-nearly-17-years-after-deadly-mass-shooting/")))

# ---------- Buffett ----------
ev("2026-12-01", ["buffett"], "Warren Buffett dies at 96",
   "Berkshire Hathaway announces the death of its chairman emeritus, who built the company over six decades.",
   stop("Dec 1", "Berkshire announces", "The company confirms the death of Warren E. Buffett.",
        S("Business Wire", "Press release", "Berkshire Hathaway Announces the Passing of Warren E. Buffett, its Chairman Emeritus", "https://www.businesswire.com/news/home/20261201817704/en/Berkshire-Hathaway-Announces-the-Passing-of-Warren-E.-Buffett-its-Chairman-Emeritus")),
   stop("Dec 1", "Obituaries", "The life of the investor who taught patience in markets.",
        S("CNBC", "Business", "Warren Buffett, the billionaire sage of investing, dies at age 96", "https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html"),
        S("Variety", "Entertainment", "Warren Buffett, Billionaire Investor and Longtime Berkshire Hathaway Chairman, Dies at 96", "https://variety.com/2026/biz/obituaries-people-news/warren-buffett-dead-billionaire-berkshire-hathaway-1236962710/")),
   stop("Dec 2", "Tributes", "Former president Obama leads tributes.",
        S(BBC, "International", "Warren Buffett dies aged 96", "https://www.bbc.co.uk/news/articles/cm1dvznyq7eko")))

data = {"asOf": "2026-12-05", "sample": False, "lines": LINES, "events": EV}
out = pathlib.Path(__file__).resolve().parent.parent / "data" / "events.json"
out.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# sanity: one station per line per day, known lines, https links
seen = set()
for e in EV:
    for l in e["lines"]:
        assert any(L["id"] == l for L in LINES), l
        assert (l, e["date"]) not in seen, (l, e["date"]); seen.add((l, e["date"]))
    for b in e["branch"]:
        for s in b["sources"]: assert s["url"].startswith("https://"), s
print(len(LINES), "lines,", len(EV), "events,", sum(len(b["sources"]) for e in EV for b in e["branch"]), "sources ->", out)
