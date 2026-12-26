# -*- coding: utf-8 -*-
import json
"""The text of the story played on the map: parts, chapters, slides, organisations and glossary.

build_story.py reads this file, adds the country figures and writes engine/story_data.json.
Every figure on a slide comes from the source linked on that slide, or from a dataset this
map already carries (named in the slide's "On the map" note).
"""

TITLE = "Still in Business"
LEDE = ("Forced labour, trafficking and child labour, from the top down: who writes the rules, which governments "
        "use them, who buys what is made, who supplies the workers, and what holds one person in place.")

PARTS = [
    {"t": "The Whole Picture", "d": "How many people are held, how much is made from them, and where the products go."},
    {"t": "The World Level: Rules Written With Gaps", "d": "The treaties that ban forced labour, what they leave out, and the bodies that watch without being able to punish."},
    {"t": "The National Level: Governments That Use It and Laws That Bind", "d": "States that force people to work, visas that tie a worker to one employer, borders that hand people to traffickers, and the legal kinds of child labour."},
    {"t": "The Business", "d": "The goods, the buyers at the top of each chain, the audits they rely on and the laws that ask them only for a statement."},
    {"t": "The Person", "d": "Work behind a front door, marriage without consent, and what happens to someone who gets out."},
    {"t": "Why It Lasts", "d": "What each level gains, and the bodies that carry the most weight."},
]

def S(u, t):
    return {"u": u, "t": t}

# ----------------------------------------------------------------------------- sources used more than once
GEMS = S("https://www.ilo.org/resource/news/50-million-people-worldwide-modern-slavery-0", "ILO, Walk Free and IOM, Global Estimates of Modern Slavery (September 2022)")
GEMS_WF = S("https://www.walkfree.org/reports/global-estimates-of-modern-slavery-2022/", "Walk Free, Global Estimates of Modern Slavery 2022")
ILO_FL = S("https://www.ilo.org/global/topics/forced-labour/lang--en/index.htm", "ILO, forced labour facts and figures")
PROFIT = S("https://www.ilo.org/resource/news/annual-profits-forced-labour-amount-us-236-billion-ilo-report-finds", "ILO, Profits and Poverty: The Economics of Forced Labour (March 2024)")
CHILD = S("https://www.ilo.org/resource/news/despite-progress-child-labour-still-affects-138-million-children-globally", "ILO and UNICEF, Child Labour: Global Estimates 2024 (June 2025)")
CHILD_FIG = S("https://www.ilo.org/resource/other/2024-global-estimates-child-labour-figures", "ILO, 2024 global estimates of child labour in figures")
GSI_IMP = S("https://www.walkfree.org/global-slavery-index/findings/importing-risk/", "Walk Free, Global Slavery Index 2023: Importing Risk")
GSI = S("https://www.walkfree.org/global-slavery-index/", "Walk Free, Global Slavery Index 2023")
RIGHTSLAB = S("https://theconversation.com/slavery-is-not-a-crime-in-almost-half-the-countries-of-the-world-new-research-115596", "Schwarz and Allain, Slavery is not a crime in almost half the countries of the world (2020)")
RIGHTSLAB2 = S("https://www.nottingham.ac.uk/news/antislavery-legislation-global-database", "University of Nottingham, Antislavery in Domestic Legislation database (February 2020)")
C29 = S("https://hrlibrary.umn.edu/instree/n0ilo29.htm", "Forced Labour Convention, 1930 (No. 29), full text")
C29W = S("https://en.wikipedia.org/wiki/Forced_Labour_Convention", "Forced Labour Convention: ratifications and exceptions")
ROBERTS = S("https://law.unimelb.edu.au/__data/assets/pdf_file/0009/5173650/02_Roberts-unpaginated-renamed.pdf", "Roberts, Re-Covering Forced Labour: Colonial Foreclosures and Forgotten Potentials")
UK1833 = S("https://fullfact.org/economy/slavery-abolition-act-loan/", "Full Fact, the loan that paid slave owners after 1833")
UK1833B = S("https://www.nationalarchives.gov.uk/explore-the-collection/explore-by-time-period/georgians/1833-abolition-of-slavery-act-and-compensation-claims/", "UK National Archives, the 1833 Abolition of Slavery Act and compensation claims")
ACLU = S("https://www.aclu.org/news/human-rights/captive-labor-exploitation-of-incarcerated-workers", "ACLU and University of Chicago, Captive Labor (June 2022)")
ACLU2 = S("https://www.aclu.org/press-releases/new-aclughrc-report-finds-widespread-coercion-and-exploitation-incarcerated-workers", "ACLU, findings of the Captive Labor report")
P029 = S("https://www.ilo.org/resource/news/italy-ratifies-protocol-2014-forced-labour-convention", "ILO, Italy ratifies the Protocol of 2014 (June 2026)")
P029N = S("https://www.ilo.org/resource/news/nepal-ratifies-key-ilo-instruments-labour-inspection-and-forced-labour", "ILO, Nepal ratifies the Protocol of 2014 (August 2026)")
P029L = S("https://treatydatabase.overheid.nl/en/Treaty/Details/013145_p", "Netherlands Treaty Database, parties to the Protocol of 2014")
MYAN = S("https://www.ilo.org/resource/news/international-labour-conference-adopts-resolution-targeting-forced-labour", "ILO, resolution on forced labour in Myanmar (June 2000)")
MYAN2 = S("https://www.ilo.org/resource/news/ilo-lifts-remaining-restrictions-myanmar", "ILO lifts remaining restrictions on Myanmar (June 2013)")
TIP26 = S("https://www.knowyourcountry.com/insights/article/what-the-2026-trafficking-in-persons-report-means-for-country-aml-risk/", "KnowYourCountry, summary of the 2026 Trafficking in Persons Report's world table (October 2026)")
TIP25 = S("https://www.state.gov/reports/2025-trafficking-in-persons-report/", "US Department of State, 2025 Trafficking in Persons Report, table of global law enforcement data")
ART33 = S("https://guide-supervision.ilo.org/defending/practice-on-the-use-of-article-33-of-the-ilo-constitution/", "ILO, practice on the use of article 33 of the ILO Constitution")
ART33B = S("https://www.ilo.org/wcmsp5/groups/public/---ed_norm/---relconf/documents/meetingdocument/wcms_886022.pdf", "International Labour Conference, resolution under article 33 on Belarus (12 June 2023)")
ART33M = S("https://www.ilo.org/resource/record-decisions/resolution-concerning-measures-recommended-governing-body-under-article-33", "International Labour Conference, resolution under article 33 on Myanmar (5 June 2025)")
P029TXT = S("https://assets.publishing.service.gov.uk/media/67e6c6434a226ab6c41b2052/TS_17.2025_Protocol_Forced_Labour_Convention.pdf", "Protocol of 2014 to the Forced Labour Convention, full text (UK Treaty Series No. 17, 2025)")
MFA = S("https://www.mfa.gov.cn/eng/xw/fyrbt/fyrbt/202405/t20240530_11349786.html", "Ministry of Foreign Affairs of China, spokesperson's remarks on the US listing of Chinese companies (August 2023)")
SMALLF = S("https://www.foodnavigator.com/Article/2016/03/08/Professional-cocoa-sector-to-double-by-2036-ICCO/", "FoodNavigator on the International Cocoa Organization: 95 per cent of cocoa is grown by smallholders (March 2016)")
UNCTAD = S("https://unctad.org/node/4924", "UNCTAD, Cocoa industry: Integrating small farmers into the global value chain (2016)")
BARO = S("https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf", "Fountain and Huetz-Adams, Cocoa Barometer 2022 (December 2022)")
KTCFB = S("https://www.business-humanrights.org/en/from-us/briefings/2026-knowthechain-food-and-beverage-benchmark/", "KnowTheChain, 2026 food and beverage benchmark (February 2026)")
KTCICT = S("https://www.business-humanrights.org/en/from-us/briefings/2025-knowthechain-ict-benchmark/", "KnowTheChain, 2025 ICT benchmark")
TKM = S("https://www.cottoncampaign.org/news/turkmenistan-cotton-government-reversed-preliminary-steps-to-reduce-mobilization-state-imposed-forced-labor-remains-widespread-and-systematic", "Cotton Campaign, findings on Turkmenistan's 2025 cotton harvest (May 2026)")
XPCC = S("https://dhs.gov/uflpa-entity-list", "US Department of Homeland Security, UFLPA Entity List")
XPCC2 = S("https://www.scmp.com/news/china/society/article/3112327/us-block-import-cotton-goods-produced-chinas-leading-supplier", "South China Morning Post, US to block cotton goods from the Xinjiang Production and Construction Corps (December 2020)")
EUFLR = S("https://valtioneuvosto.fi/en/-/1410877/eu-to-ban-products-made-with-forced-labour-regulation-now-in-force", "Government of Finland, EU to ban products made with forced labour: regulation now in force (December 2024)")
TIPUS = S("https://www.ecoi.net/de/dokument/2146993.html", "US Department of State, 2026 Trafficking in Persons Report: United States")
TIPAID = S("https://baptistpress.com/55045/gains-losses-noted-in-report-on-human-trafficking", "Baptist Press, how the tiers and the aid rule work")
REUT = S("https://japantimes.co.jp/news/2015/08/04/world/state-department-accused-watering-human-trafficking-report", "Reuters in the Japan Times, State Department accused of watering down the report (August 2015)")
REUT2 = S("https://theintercept.com/2015/08/03/political-staff-overruled-purists-state-department-tallied-countries-slavery-problems/", "The Intercept on the Reuters findings (August 2015)")
NK = S("https://news.un.org/en/story/2024/07/1152146", "UN News, forced labour in DPR Korea is institutionalised (July 2024)")
NK2 = S("https://www.koreatimes.co.kr/foreignaffairs/northkorea/20240716/un-report-condemns-n-koreas-extensive-multilayered-system-of-forced-labor", "Korea Times on the UN report (July 2024)")
UFLPA = S("https://www.kelleydrye.com/viewpoints/blogs/trade-and-manufacturing-monitor/u-s-government-announces-largest-expansion-of-the-uflpa-entity-list-in-history-continues-focus-on-forced-labor-trade-enforcement", "Kelley Drye, the Uyghur Forced Labor Prevention Act Entity List after August 2026")
UFLPA2 = S("https://www.troutman.com/insights/dhs-adds-43-companies-to-uflpa-entity-list-in-largest-ever-single-expansion-effective-august-3/", "Troutman Pepper Locke, 43 companies added to the Entity List (August 2026)")
DOL = S("https://www.dol.gov/agencies/ilab/reports/child-labor/list-of-goods", "US Department of Labor, List of Goods Produced by Child Labor or Forced Labor")
DOLN = S("https://www.dol.gov/newsroom/releases/ilab/ilab20240905", "US Department of Labor, 11th edition of the List (September 2024)")
KAFALA = S("https://www.cfr.org/backgrounder/what-kafala-system", "Council on Foreign Relations, What Is the Kafala System?")
CANADA = S("https://news.un.org/en/node/1140437", "UN News, UN expert on Canada's temporary foreign worker programmes (September 2023)")
CANADA2 = S("https://www.ctvnews.ca/politics/article/canadas-foreign-worker-program-a-breeding-ground-for-contemporary-slavery-says-un-report/", "CTV News on the Special Rapporteur's report")
FEES = S("https://www.dhakatribune.com/bangladesh/427955/the-debt-trap-behind-bangladesh%E2%80%99s-migration-dream", "Dhaka Tribune, the debt trap behind Bangladesh's migration (December 2026)")
FEES_ILO = S("https://www.ilo.org/media/601781/download", "ILO, recruitment fees and related costs")
FEES_NYU = S("https://gulfnews.com/world/gulf/qatar/migrant-workers-exploited-en-route-to-arab-gulf-study-finds-1.2009512", "Gulf News on the New York University study of recruitment fees")
DOM = S("https://www.ilo.org/global/topics/domestic-workers/who/lang--en/index.htm", "ILO, Who are domestic workers")
DOM2 = S("https://webapps.ilo.org/infostories/en-GB/Campaigns/report/domestic-workers", "ILO, Making decent work a reality for domestic workers")
DOM3 = S("https://www.ilo.org/ja/resource/%E6%A6%82%E8%A6%81/state-domestic-work-2025-15-years-after-convention-no-189", "ILO, The state of domestic work in 2025")
LIBYA = S("https://news.un.org/en/story/2023/03/1135052", "UN News, crimes against humanity in Libya since 2016 (March 2023)")
LIBYA2 = S("https://www.pbs.org/newshour/world/evidence-of-crimes-against-humanity-in-libya-experts-say", "Associated Press on the UN Fact-Finding Mission on Libya")
SCAM = S("https://news.un.org/en/story/2023/08/1140187", "UN News, hundreds of thousands trafficked into online criminality (August 2023)")
SCAM2 = S("https://asianews.network/?p=307101", "Asia News Network, Cambodia stays on Tier 3 (October 2026)")
USKIDS = S("https://www.npr.org/2023/06/12/1181472559/child-labor-farms-agriculture-human-rights-congress", "NPR, children as young as 12 work legally on farms (June 2023)")
EPI = S("https://www.epi.org/publication/child-labor-laws-under-attack/", "Economic Policy Institute, Child labor laws are under attack")
EPI2 = S("https://www.epi.org/?p=303713", "Economic Policy Institute, state child labor bills in 2025")
COCOA = S("https://dol.gov/agencies/ilab/child-labor-cocoa", "US Department of Labor, child labor in the production of cocoa")
COCOA2 = S("https://fortune.com/2020/10/19/chocolate-child-labor-west-africa-cocoa-farms", "Fortune on the NORC cocoa report (October 2020)")
COCOA3 = S("https://stopchildlabor.org/?p=4657", "Child Labor Coalition, the Harkin-Engel Protocol and its missed deadlines")
IPIS = S("https://ipisresearch.be/home/maps-data/maps-of-drc/", "IPIS, maps of artisanal mining sites")
FISH = S("https://www.ilo.org/topics-and-sectors/forced-labour-modern-slavery-and-trafficking-persons/forced-labour-and-human-trafficking-fisheries", "ILO, forced labour and human trafficking in fisheries")
FISH2 = S("https://www.ilo.org/resource/news/survey-highlights-challenging-conditions-faced-migrant-workers-asia%E2%80%99s", "ILO, survey of migrant workers in fishing and seafood processing")
FISH3 = S("https://www.occrp.org/en/daily/18231-study-examines-forced-labor-abuses-in-fishing-fleets", "OCCRP on the Financial Transparency Coalition study of fishing fleets")
NESTLE = S("https://law.justia.com/cases/federal/us/593/19-416/", "Nestle USA, Inc. v. Doe, US Supreme Court (June 2021)")
NESTLE2 = S("https://www.cnbc.com/2021/06/17/supreme-court-rules-in-favor-of-nestle-in-child-slavery-case.html", "CNBC, Supreme Court rules for Nestle and Cargill")
NESTLE3 = S("https://fortune.com/2021/06/17/child-labor-case-supreme-court-big-chocolate-nestle-cargill-scotus/amp/", "Fortune on the ruling and the companies' statements")
KTC = S("https://business-humanrights.org/from-us/knowthechain", "KnowTheChain benchmarks, Business and Human Rights Centre")
AUDIT = S("https://cleanclothes.org/file-repository/figleaf-for-fashion-brief.pdf", "Clean Clothes Campaign, Fig Leaf for Fashion")
AUDIT2 = S("https://www.hrw.org/news/2018/10/08/germany-paved-way-revamping-social-audits-italy-should-follow", "Human Rights Watch on the Ali Enterprises certificate")
AUDIT3 = S("https://www.hrw.org/node/383217", "Human Rights Watch, Obsessed with Audit Tools, Missing the Goal (2022)")
MSA = S("https://www.traverssmith.com/knowledge/knowledge-container/modern-slavery-act-transparency-reporting-gets-teeth/", "Travers Smith, Modern Slavery Act transparency reporting")
MSA2 = S("https://cliffordchance.com/insights/resources/blogs/business-and-human-rights-insights/2024/12/are-changes-to--uk-moder-slavery-act-afinally-on-horizon.html", "Clifford Chance on the Modern Slavery Act and the unused injunction power")
MSA3 = S("https://www.ecovadis.com/us/uk-modern-slavery-act/", "EcoVadis on the 2019 review of the Modern Slavery Act")
CTDC = S("https://www.ctdatacollaborative.org/", "Counter-Trafficking Data Collaborative")
KILN = S("https://huggingface.co/datasets/SustainabilityLabIITGN/SentinelKilnDB", "SentinelKilnDB, brick kilns detected from satellite images")
PNAS = S("https://github.com/emlab-ucsb/slavery-in-fisheries", "McDonald and others, slavery-in-fisheries data release (PNAS, 2021)")

NAV = ("<br><br><b>How to move through the story:</b> press Begin the chapter. The bar along the bottom pauses, goes back or "
       "forward one slide, jumps between chapters and closes the story. The arrow keys do the same.")

FLOWS = []

# =============================================================================================== PART 1
FLOWS.append({
 "id": "scale", "part": 0, "title": "Fifty Million People",
 "kick": "Owning a person is legal in no country. About 50 million people are still held in forced labour or forced marriage on any given day, and holding the workers among them earns about 236 billion dollars a year.",
 "sum": ("Slavery in the old sense, where one person legally owned another, has been abolished everywhere. What replaced it does not need ownership. "
         "A person can be made to work by a debt that never shrinks, by an employer who keeps the passport, by a visa that is cancelled if the worker complains, or by a government order. "
         "The United Nations labour agency calls this forced labour. With forced marriage it makes up what is now called modern slavery."
         "<br><br>This story explains how the system works from the top down. It starts with the size of it. Then it goes to the treaties that ban it and the gaps written into them, "
         "then to the governments that use forced labour themselves or pass laws that tie a worker to one employer, then to the companies that buy what is made, "
         "and last to the person at the bottom. Three questions run through every level: who wrote the rule, who gains from it, and who is left to pay."
         "<br><br>The five slides in this first chapter give the measurements the rest of the story relies on. The first counts the people. The second shows what holds them, since without that the count makes no sense. "
         "The third counts the money, which is the reason the system continues. The fourth counts the children, who are measured separately. "
         "The fifth follows the products to the countries that buy them, and that is where the next part begins." + NAV),
 "rec": "About 50 million people are in forced labour or forced marriage, 138 million children are in child labour, private forced labour earns 236 billion dollars a year, and the richest countries buy the products.",
 "src": [GEMS, PROFIT, CHILD, GSI_IMP],
 "steps": [
  {"cap": "One Person in Every 150",
   "t": ("Three bodies counted together: the International Labour Organization (ILO), which is the United Nations agency for work; Walk Free, an Australian research group; and the UN migration agency. "
         "They interviewed households in dozens of countries and published the result in 2022."
         "<br><br>On any given day in 2021, 49.6 million people were in modern slavery. That is nearly one person in every 150 alive. Of them, 27.6 million were in forced labour and 22 million were in a marriage they had been forced into. "
         "The total was 10 million higher than five years earlier."
         "<br><br>Within forced labour, 17.3 million people worked for private employers in farms, factories, building sites, boats and homes. Another 6.3 million were in forced commercial sexual exploitation. "
         "The remaining 3.9 million were forced to work by a government. About 3.3 million of the total were children."
         "<br><br>The map shades each country by Walk Free's estimate of how many people in every thousand are held. These are estimates built from surveys. Nobody has counted directly, so the true figures may be higher."),
   "y": "2021", "p": "The whole world", "ll": [20, 18], "z": 1.2, "data": "prev", "src": [GEMS, GEMS_WF, ILO_FL],
   "m": "All 160 countries with a published estimate are shaded, in the bands shown in the legend on this slide. Hover over a country for its figure. Source: Walk Free, Global Slavery Index 2023 (estimates for 2021)."},
  {"cap": "What Holds a Person Today",
   "t": ("Those 27.6 million people are not, in most cases, locked up. The ILO's definition of forced labour explains how they are held. It is work that a person has not offered to do freely and that is taken from them under the threat of a penalty."
         "<br><br>The penalty is usually ordinary. A worker borrows money to pay a recruiter for a job abroad, and the debt keeps them working whatever the conditions turn out to be. An employer keeps the passport. Wages are held back for months, so leaving means losing them. "
         "A visa belongs to one employer, so quitting means deportation. A supervisor threatens to call the police."
         "<br><br>This matters for everything that follows. Because the hold is made of debts, documents and visas, it can exist inside a lawful company with lawful paperwork, and most of it does: 86 per cent of forced labour is in the private economy. "
         "It also means that the rules on debts, documents and visas decide how many people can be held. Those rules are written by governments."
         "<br><br>The dots now on the map are records this map holds at an exact place: employers named by Brazil's labour inspectors, mine sites where researchers saw children at work, brick kilns, and labour conflicts reported by communities."),
   "y": "1930 to 2021", "p": "The whole world", "ll": [20, 18], "z": 1.2, "lay": {"sites": ["listasuja", "ejatlas", "ipis", "kilns"]}, "src": [C29, GEMS, FEES_ILO],
   "m": "Each dot is one of about [[exact_round]] records this map holds at an exact place: employers on Brazil's official register, artisanal mine sites, brick kilns and reported labour conflicts. They can be explored after the story is closed. A place without dots is a place without located records here, not a place without forced labour."},
  {"cap": "236 Billion Dollars a Year",
   "t": ("The reason the hold is applied is money. In 2024 the ILO estimated what private employers and traffickers earn from forced labour: 236 billion dollars a year. That is 37 per cent more than ten years before."
         "<br><br>The ILO's method shows what the figure is. It compares what a worker in forced labour is paid with what the same work would normally pay. The gap is the profit. So the 236 billion dollars is mostly wages that were owed and never handed over."
         "<br><br>It comes to almost 10,000 dollars a year from each person. Forced sexual exploitation earns far more per person, about 27,000 dollars, against about 3,700 dollars in other work. It holds about a quarter of the people and makes almost three quarters of the money."
         "<br><br>By region the largest sums are made in Europe and Central Asia, at 84 billion dollars, then Asia and the Pacific at 62 billion, the Americas at 52 billion, Africa at 20 billion and the Arab States at 18 billion. "
         "The money is made in rich regions as well as poor ones, because that is where a worker's unpaid wage is worth most."),
   "y": "2024", "p": "The whole world", "ll": [20, 20], "z": 1.2, "src": [PROFIT],
   "pins": [[25, 52, "Europe and Central Asia: 84 billion dollars"], [105, 22, "Asia and the Pacific: 62 billion"], [-85, 16, "The Americas: 52 billion"], [20, 2, "Africa: 20 billion"], [46, 25, "Arab States: 18 billion"]],
   "m": "Each labelled point stands for one world region, with the ILO's estimate of yearly illegal profit from forced labour made there. The points mark regions, not places."},
  {"cap": "138 Million Children",
   "t": ("Children are counted separately, because most child labour is not forced by an employer. It is work that harms a child or keeps the child out of school, and it is usually the result of a family that cannot live on the adults' pay."
         "<br><br>The ILO and UNICEF, the UN children's agency, counted nearly 138 million children in child labour in 2024. That is almost 8 in every 100 children in the world. About 54 million of them do hazardous work, which means work likely to damage their health or safety. Of those 54 million, nearly one in five is younger than twelve."
         "<br><br>Six in ten work in farming. Sub-Saharan Africa has about 87 million of the children, nearly two thirds of the total."
         "<br><br>Governments promised to end child labour by 2025. The number has almost halved since 2000, and the promise was still missed by 138 million children. "
         "The link to the rest of the story is the wage. Where a crop is bought at a price that cannot support a family, the family's children work. Later chapters show who sets that price."),
   "y": "2024", "p": "The whole world", "ll": [20, 8], "z": 1.3, "src": [CHILD, CHILD_FIG],
   "pins": [[20, -2, "Sub-Saharan Africa: about 87 million children"]],
   "m": "The labelled point stands for Sub-Saharan Africa as a region. The ILO and UNICEF publish child labour totals by region, not for every country, so no countries are shaded."},
  {"cap": "Where the Products Go",
   "t": ("The things made by forced labour and child labour do not stay where they are made. Walk Free added up the products most at risk that are imported by the G20, the group of the world's largest economies. The total was 468 billion dollars a year."
         "<br><br>The United States imports the most, at 169.6 billion dollars. Japan follows with 53.1 billion and Germany with 44 billion. The largest product is electronics, at 243.6 billion dollars. Then come clothes at 147.9 billion, palm oil at 19.7 billion, solar panels at 14.8 billion and textiles at 12.7 billion."
         "<br><br>'At risk' has a precise meaning here. It does not mean every phone or shirt was made by a forced worker. It means the product comes from a country and an industry where forced labour has been documented, and the importer cannot show otherwise."
         "<br><br>This slide gives the shape of the whole system. The work is done in one set of countries and the products are sold in another. The buyers sit at the top of the chain, and the same G20 governments hold most of the votes where the world's rules are written. The next part looks at those rules."),
   "y": "2021 trade data", "p": "The G20 countries", "ll": [20, 25], "z": 1.2, "data": "imp", "src": [GSI_IMP],
   "m": "The 19 G20 countries in Walk Free's table are shaded by the value of at-risk goods each imports, in the bands shown in the legend on this slide. The European Union as a body is not in the table. Hover over a country for its figure. Source: Walk Free, Global Slavery Index 2023."},
 ]})

# =============================================================================================== PART 2
FLOWS.append({
 "id": "rules", "part": 1, "title": "A Ban With Exceptions",
 "kick": "Every time forced labour was banned, the ban kept a lawful way to compel work. In 94 countries today, enslaving a person is still not a crime a court can punish.",
 "sum": ("The top of the system is the set of rules that every country is supposed to follow. They are treaties: written agreements between governments. A government that ratifies a treaty, which means formally accepting it, promises to obey it."
         "<br><br>Two things about these rules shape everything below them. The first is who wrote them. The main treaties on slavery and forced labour date from 1926 and 1930, when a handful of European governments ruled much of Africa and Asia and depended on compelled labour there. "
         "The second is what the rules require. A treaty can ban something without requiring any government to punish it, and without anyone having the power to check."
         "<br><br>The four slides move from the past to the present. The first shows a pattern: when slavery was abolished, the owners were paid and a new legal form of compulsion was put in its place. That explains why the 1930 treaty, on the second slide, bans forced labour and then lists five exceptions. "
         "The third slide shows the result in national law today, and the fourth shows how few governments accepted the one modern update."),
 "rec": "The treaties ban forced labour and list exceptions for prisons, armies and emergencies; 94 countries have no criminal law against slavery, and only 66 of 187 have accepted the 2014 update.",
 "src": [RIGHTSLAB, C29, ROBERTS, UK1833],
 "steps": [
  {"cap": "How Abolition Paid the Owners",
   "t": ("Three cases show the same pattern."
         "<br><br><b>Britain, 1833.</b> Parliament abolished slavery in its colonies and paid 20 million pounds in compensation. That was about 40 per cent of the government's spending for the year. All of it went to the owners. The people who were freed received nothing, and the law turned them into 'apprentices' who had to keep working for the same owners until 1838. The loan that paid the owners was not fully repaid until 2015."
         "<br><br><b>The United States, 1865.</b> The Thirteenth Amendment to the constitution banned slavery and forced service 'except as a punishment for crime'. That exception is still in force."
         "<br><br><b>The colonial powers, 1926 and 1930.</b> The first world treaties on slavery and forced labour were written while European governments were using forced labour in their colonies. The legal historian Christopher Roberts, working from the archives, found that colonial interests produced sharp limits in both texts. The 1930 treaty let chiefs and colonial officials go on using forced labour for a period."
         "<br><br>In each case the law ended one form of compulsion and wrote another into the same document. The rules in force today come from those documents."),
   "y": "1833 to 1930", "p": "London, Washington and Geneva", "ll": [-30, 42], "z": 2.3, "src": [UK1833, UK1833B, ACLU2, ROBERTS, C29],
   "pins": [[-0.12, 51.5, "London, 1833: 20 million pounds paid to owners"], [-77.03, 38.9, "Washington, 1865: 'except as a punishment for crime'"], [6.14, 46.2, "Geneva, 1926 and 1930: the first world treaties"]],
   "m": "Each labelled point is the city where one of the three laws or treaties was made."},
  {"cap": "The 1930 Definition and Its Five Exceptions",
   "t": ("The treaty that still defines forced labour for the world is the ILO's Forced Labour Convention of 1930. In all, 181 of the ILO's 187 member countries have ratified it. The United States is one of the six that have not."
         "<br><br>Its definition is wide: all work taken from any person under the threat of a penalty, which the person did not offer to do freely. The next paragraph of the treaty then says what does not count. There are five exceptions: work under compulsory military service, normal civic duties, work required of a person convicted in a court, work in an emergency such as a war or a flood, and minor community services."
         "<br><br>The exceptions are where governments keep their own power to compel. Prison labour is the largest. A government can require work from anyone a court has convicted without breaking the treaty. A later chapter shows how many people work under that exception today."
         "<br><br>The treaty also contains no penalty for a government that ignores it. It sets out a promise, and leaves enforcement to each government."),
   "y": "1930", "p": "Geneva, Switzerland", "ll": [6.14, 46.2], "z": 3.2, "src": [C29, C29W], "pl": ["ilo"],
   "pins": [[6.14, 46.2, "Geneva: the Forced Labour Convention, 1930"]],
   "m": "The labelled point is Geneva, where the treaty was adopted. The ringed organisation is the ILO, which still administers it."},
  {"cap": "A Crime in Half the World",
   "t": ("Because the treaties leave punishment to each country, it is possible to check what each country actually did. Two legal scholars, Katarina Schwarz and Jean Allain, read the laws of all 193 member states of the United Nations and published the result in 2020."
         "<br><br>In 94 countries, almost half, there is no criminal law against slavery. A person who enslaves another cannot be prosecuted for it there. In 112 countries there are no criminal penalties for forced labour."
         "<br><br>The explanation is in the previous slides. Abolition meant repealing the laws that allowed ownership. It did not mean writing a law that punished anyone. Many governments did the first and never did the second."
         "<br><br>Nearly all countries, 96 per cent, do have a law against human trafficking, which is the crime of recruiting or moving a person in order to exploit them. That law catches the recruiter and the transporter. It often does not reach the employer who holds a person who was never moved, which is the more common case."),
   "y": "2020", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [RIGHTSLAB, RIGHTSLAB2], "pl": ["rightslab"],
   "m": "The ringed organisation is the Rights Lab at the University of Nottingham, which led the study. The study's country-by-country results are in its own database and are not shaded here."},
  {"cap": "The Update Most Governments Skipped",
   "t": ("In 2014 the ILO's members voted, by a very large majority, for an update to the 1930 treaty. It is called the Protocol of 2014. It asks for the things the old treaty left out: measures to prevent forced labour, protection for the people found in it, and a way for them to get compensation."
         "<br><br>The vote did not bind any government. A government is bound only once it ratifies. By August 2026, twelve years after the vote, 66 of the 187 member countries had ratified the Protocol. The map shades them."
         "<br><br>The list of those that have not includes the United States, China, India, Japan and Indonesia. Those five countries alone hold more than a third of the world's people. India and China also have the two largest estimated numbers of people in modern slavery, at 11 million and 5.8 million."
         "<br><br>So the one modern rule that would oblige a government to compensate a victim does not apply in most of the places where victims are."),
   "y": "2014 to 2026", "p": "The whole world", "ll": [20, 18], "z": 1.2, "data": "p029", "src": [P029TXT, P029, P029N, P029L, GSI],
   "m": "Every country that has ratified the Protocol of 2014 is shaded: the 64 parties in the Netherlands Treaty Database, plus Italy and Nepal, which the ILO recorded in June and August 2026. Countries left unshaded have not ratified it."},
 ]})

FLOWS.append({
 "id": "watch", "part": 1, "title": "Watchdogs Without Teeth",
 "kick": "The world body for labour has used its strongest power three times in a hundred years. The best-known scorecard is written by one government, which grades itself at the top.",
 "sum": ("A rule needs someone to check it. At the world level there are two kinds of checker for forced labour. One is the ILO, which belongs to all its member governments. The other is a single government, the United States, which publishes a yearly grade for every other country."
         "<br><br>Neither can make a government do anything. The ILO can examine a government and publish what it finds. The United States can cut some of its own aid. This chapter shows what each has done with those powers, and then measures the result in the only way available: how many victims are found and how many traffickers are convicted."
         "<br><br>The first slide shows the limit of the ILO, using the first time it went as far as its rules allow. The second shows how the American grades are made, and that they have been changed for political reasons. "
         "The third puts the world's yearly count of convictions beside the number of people held. The gap between those two numbers is what the people further down the chain can count on."),
 "rec": "The ILO can only report, the grades are set by one government and have been altered by its diplomats, and about one person in 175 held in forced labour is identified in a year.",
 "src": [MYAN, ART33, REUT, TIP26, TIP25],
 "steps": [
  {"cap": "The ILO Can Report. It Cannot Punish.",
   "t": ("The ILO's strongest tool is a commission of inquiry, a panel that examines whether a government is breaking a treaty it ratified. If the government ignores the findings, article 33 of the ILO's constitution lets the member countries decide on measures against it."
         "<br><br>That article was used for the first time in the ILO's history in June 2000, against Myanmar. A complaint had been made in 1996. The commission reported in 1998 that the authorities, above all the army, made 'pervasive use' of forced labour. Two years later the members voted, 257 to 41, to ask governments and companies to review their dealings with the country."
         "<br><br>The vote was a request. Article 33 does not say what the measures may be, and the ILO has no power to fine a government. Its governing body cannot even propose to suspend or expel a member. The measures stayed in place until 2013."
         "<br><br>The article has been used twice since. In June 2023 the members voted for measures against Belarus over its treatment of trade unions. In June 2025 they voted again on Myanmar, this time over forced labour and union rights under the military authorities."
         "<br><br>For a government deciding whether to obey the forced labour treaty, this is the full risk at the world level: a report, and three times in a century a recommendation that others reconsider their business with it."),
   "y": "1996 to 2025", "p": "Geneva and Myanmar", "ll": [55, 32], "z": 2.2, "src": [MYAN, MYAN2, ART33, ART33B, ART33M], "pl": ["ilo"], "add": ["MMR"],
   "pins": [[6.14, 46.2, "Geneva: the vote of June 2000"], [96.1, 19.75, "Myanmar: found to make 'pervasive use' of forced labour"]], "arcs": [[[6.14, 46.2], [96.1, 19.75]]],
   "m": "Myanmar is shaded. The labelled points are Geneva, where the vote was held, and Myanmar; the line joins them. The ringed organisation is the ILO."},
  {"cap": "One Government Grades the World",
   "t": ("The other checker is the Trafficking in Persons Report. The United States Department of State has published it every year since a law of 2000. It places more than 180 countries in tiers. Tier 1 means a government meets the law's minimum standards. Tier 3 means it does not and is not trying. A country in Tier 3 can lose American aid that is not humanitarian or trade-related."
         "<br><br>This is the nearest thing to a penalty in the whole system, and it belongs to one government, which applies it to others. The United States places itself in Tier 1."
         "<br><br>In 2015 the news agency Reuters found out how that year's grades had been set. The department's own trafficking analysts disagreed with senior diplomats about 17 countries, and the analysts won three of those arguments. Malaysia and Cuba were moved off the lowest tier although the analysts saw no improvement. China, India, Uzbekistan and Mexico also received better grades than the analysts proposed. The department said the grades were not political."
         "<br><br>In those cases the grade that can cost a country its aid was set by the diplomats who manage relations with it, over the analysts who had measured its record."),
   "y": "2000 to 2026", "p": "Washington, United States", "ll": [-77.05, 38.9], "z": 3.0, "src": [TIPAID, TIPUS, REUT, REUT2], "pl": ["statetip"],
   "pins": [[-77.05, 38.9, "Washington: the yearly grades"]],
   "m": "The labelled point is Washington. The ringed organisation is the State Department office that writes the report. The tier of each country is not shaded here, because this map does not carry the full list."},
  {"cap": "157,000 Found, 7,600 Convicted",
   "t": ("The same report collects the one worldwide count of what governments actually did. The 2026 edition, published in October 2026, gives the figures for 2025: governments identified 156,912 victims of trafficking, up from 102,027 the year before, and courts convicted 7,576 traffickers, down from 7,975. In 2024, the last year with a breakdown read for this story, 1,476 of the convictions were for forced labour rather than the sex trade."
         "<br><br>Set those beside the ILO's estimate. If 27.6 million people are in forced labour, then 156,912 found in a year is about one person in 175. And 7,576 convictions is one for roughly every 3,600 people held. The estimate and the counts come from different years, so this is a rough comparison, but the scale is clear."
         "<br><br>For an employer or a recruiter, these are the odds. The earlier slide put the profit at almost 10,000 dollars a year from each person. The chance that holding that person leads to a conviction in a given year is far below one in a thousand."
         "<br><br>The two chapters of this part leave each government with a ban that has five exceptions, an ILO that can only report, and a yearly grade that diplomats have overruled. The next part looks at what governments do within those limits."),
   "y": "2026 report", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [TIP26, TIP25, GEMS], "pl": ["statetip", "unodc"],
   "m": "No countries are shaded: the two counts are world totals. The ringed organisations are the State Department office that gathers the counts and the UN Office on Drugs and Crime, which publishes its own worldwide report on detected trafficking."},
 ]})

# =============================================================================================== PART 3
FLOWS.append({
 "id": "state", "part": 2, "title": "When the Government Is the Boss",
 "kick": "3.9 million people are forced to work by a government. In North Korea the state assigns every job. In the United States about 800,000 prisoners work under an exception written into the constitution.",
 "sum": ("The first thing a government can do with the space the treaties leave is to use forced labour itself. The ILO and its partners estimate that 3.9 million people are in forced labour imposed by a state. That is one in seven of everyone in forced labour."
         "<br><br>State-imposed forced labour is different from the private kind in one way that matters. There is nobody to report it to. The police, the courts and the labour inspectors all answer to the body that is doing the forcing."
         "<br><br>The four slides take four forms. The first is the count. The second is a whole economy run on assigned work. The third is a programme aimed at one region and one people, which other governments have answered by blocking its products. "
         "The fourth is prison labour in a rich democracy, which is the 1930 treaty's largest exception in daily use. Taken together they show that compulsion by the state is found in every kind of political system."),
 "rec": "States force 3.9 million people to work: through assigned jobs in North Korea, labour programmes in Xinjiang, and prison work allowed by the treaty's own exception.",
 "src": [GEMS, NK, UFLPA, ACLU],
 "steps": [
  {"cap": "3.9 Million People Forced by a State",
   "t": ("The 3.9 million figure covers several things a government can do: make citizens work on state projects or harvests, use military conscripts for work that is not military, force prisoners to work in ways the treaty does not allow, and punish people with labour for their opinions."
         "<br><br>Walk Free's country estimates show where compulsion by the state weighs most. Of 160 countries, North Korea has the highest share of its people in modern slavery: about 105 in every thousand, more than one person in ten. Eritrea is second, at about 90 in every thousand. North Korea's government compels labour directly, as the next slide shows."
         "<br><br>Third to tenth on the same list are Mauritania, Saudi Arabia, Turkey, Tajikistan, the United Arab Emirates, Russia, Afghanistan and Kuwait. Three of the ten, Saudi Arabia, the United Arab Emirates and Kuwait, use the visa system described in the next chapter, in which the power over the worker is handed to a private employer."
         "<br><br>The map shades the ten countries. The following three slides look closely at three governments."),
   "y": "2021", "p": "The whole world", "ll": [60, 28], "z": 1.6, "src": [GEMS, GSI, S("https://walkfree.org/?p=30887", "Walk Free, the ten countries with the highest prevalence")],
   "add": ["PRK", "ERI", "MRT", "SAU", "TUR", "TJK", "ARE", "RUS", "AFG", "KWT"], "pl": ["govprk", "goveri"],
   "m": "The ten countries with the highest estimated share of people in modern slavery are shaded. The ringed points are the capitals of the two highest, North Korea and Eritrea. Source: Walk Free, Global Slavery Index 2023."},
  {"cap": "North Korea: A Job Assigned for Life",
   "t": ("The UN human rights office reported on North Korea in July 2024, after interviewing 183 people who had escaped. It found forced labour to be 'institutionalised', which means built into how the country is run."
         "<br><br>When a North Korean finishes school or military service, the state assigns a workplace. The assignment also decides where the person must live. Military service lasts ten years or more and includes farm and building work. Students are sent on 'work trips'. Citizens are called up to 'Shock Brigades' for construction. Prisoners are made to work under threat of violence. One witness said workers who missed a daily quota were beaten and had their food cut."
         "<br><br>The government also sends workers abroad to earn foreign money. People who had been sent told the UN that the state kept 80 to 90 per cent of their pay."
         "<br><br>The UN office said some of this may amount to enslavement, which is a crime against humanity. North Korea shows the furthest point the system reaches: a government that is at once the only employer, the police and the court."),
   "y": "2024", "p": "North Korea", "ll": [127, 40], "z": 4.4, "src": [NK, NK2], "add": ["PRK"], "pl": ["govprk", "ohchr"],
   "pins": [[125.74, 39.02, "Pyongyang"]],
   "m": "North Korea is shaded and its capital is labelled. The UN human rights office, which wrote the report, is ringed at its seat in Geneva and may be off the screen."},
  {"cap": "Xinjiang: Stopped at the Border",
   "t": ("In Xinjiang, a region in the north-west of China, the government runs programmes that move Uyghurs and members of other minorities into assigned work. The United States Congress treated this as forced labour and passed a law in December 2021 that presumes it unless the importer shows otherwise."
         "<br><br>Under that law, any product made wholly or partly in Xinjiang, or by a company on an official list, is presumed to be made with forced labour and is turned back at the American border. In August 2026 the list reached 187 companies. In four years customs detained shipments worth about 4 billion dollars. Many arrived by way of Malaysia, Vietnam, Thailand, India and Mexico, after the Xinjiang material had been built into something else."
         "<br><br>The products explain why this reaches so far. The region's cotton is on the American list of goods made with forced labour, and Walk Free reports that the region supplied about 45 per cent of the world's polysilicon in 2021. Polysilicon is the material solar panels are made from. The Chinese government denies that the work is forced."
         "<br><br>This is a rare case in which a government's forced labour programme met a penalty. The penalty came from one country's customs service and not from any treaty."),
   "y": "2022 to 2026", "p": "Xinjiang, China", "ll": [85, 41], "z": 3.0, "src": [UFLPA, UFLPA2, GSI_IMP, DOL, MFA], "add": ["CHN"], "pl": ["govxj", "cbp"],
   "pins": [[87.6, 43.8, "Urumqi, capital of Xinjiang"]],
   "m": "China is shaded and the regional capital is labelled. The ringed point at Urumqi is the regional government. The US customs agency is ringed in Washington and is off the screen."},
  {"cap": "The Prison Exception",
   "t": ("The 1930 treaty allows work to be required of a person convicted in a court. The American constitution has the same exception. A study by the American Civil Liberties Union and the University of Chicago, published in 2022, measured what is done under it."
         "<br><br>About 800,000 people in American prisons work. That is roughly two in three prisoners. From the day they enter, they lose the right to refuse. The study found that they produce more than 2 billion dollars of goods a year, and more than 9 billion dollars of services that keep the prisons running: cooking, cleaning, laundry and repairs."
         "<br><br>For most jobs they are paid between 13 and 52 cents an hour. Seven states, Alabama, Arkansas, Florida, Georgia, Mississippi, South Carolina and Texas, pay nothing for most prison work. Prisoners are not covered by the minimum wage, cannot form a union and do not have the usual safety protections."
         "<br><br>None of this breaks the forced labour treaty. The exception written in 1930 allows a government to require work from people who cannot refuse it, as long as a court convicted each of them first."),
   "y": "2022", "p": "United States", "ll": [-90, 35], "z": 3.2, "src": [ACLU, ACLU2], "add": ["USA"], "pl": ["aclu"],
   "pins": [[-86.8, 32.8, "Alabama"], [-92.4, 34.9, "Arkansas"], [-81.7, 28.1, "Florida"], [-83.4, 32.7, "Georgia"], [-89.7, 32.7, "Mississippi"], [-80.9, 33.9, "South Carolina"], [-99.3, 31.5, "Texas"]],
   "m": "The United States is shaded. The seven labelled points are the states that pay nothing for most prison work; each label sits near the middle of its state."},
 ]})

FLOWS.append({
 "id": "visa", "part": 2, "title": "The Visa That Ties",
 "kick": "A government does not have to force anyone itself. It can write a visa that belongs to the employer, and let the worker arrive already a year's wages in debt.",
 "sum": ("Most forced labour is private. The government's part in it is the law that gives a private employer the hold. The clearest example is the work visa. A country that wants foreign workers but does not want them to settle can tie each worker's right to stay to one named employer. "
         "From then on the employer can end the worker's right to be in the country by dismissing them."
         "<br><br>The second part of the hold is put on before the worker leaves home. Recruiters charge for the job, the worker borrows to pay, and the debt has to be cleared out of the wages of the job that the visa ties them to."
         "<br><br>The three slides follow that order. The first describes the tied visa in its plainest form, the kafala system of the Gulf. The second shows the same tie in a rich democracy, which means it is a common choice of governments and does not belong to one region. "
         "The third measures the debt. Together they explain how several countries with very few 'slaves' in the old sense appear near the top of the prevalence list."),
 "rec": "Tied visas hand the employer the power to deport, and recruitment debts of about eleven months' wages mean the worker cannot afford to be sent home.",
 "src": [KAFALA, CANADA, FEES],
 "steps": [
  {"cap": "Kafala: The Employer Holds the Visa",
   "t": ("Kafala is Arabic for sponsorship. It is the system of laws for foreign workers in Bahrain, Kuwait, Oman, Qatar, Saudi Arabia and the United Arab Emirates, and in Jordan and Lebanon. The Council on Foreign Relations, an American research institute, sets out how it works."
         "<br><br>A worker's visa and right to live in the country are tied to one employer, called the sponsor. Only the sponsor can renew or end them. The worker generally needs the sponsor's permission to change jobs and, in most of these countries, to leave the country at all. Leaving the workplace without permission is an offence that can end in prison or deportation. Employers regularly keep workers' passports."
         "<br><br>The system is usually run by the interior ministry, which is in charge of police and borders, and not by the labour ministry. So workers often fall outside the labour law and cannot use its complaint procedures or join a union."
         "<br><br>About 36 million migrants lived in these eight countries in 2020, nearly half of their combined population. Qatar and Saudi Arabia have changed some rules. Qatar no longer requires the employer's consent to change jobs. The structure remains: the state has handed its power over the worker's legal status to the employer."),
   "y": "2020 to 2022", "p": "The Gulf states, Jordan and Lebanon", "ll": [46, 26], "z": 3.6, "src": [KAFALA],
   "add": ["BHR", "KWT", "OMN", "QAT", "SAU", "ARE", "JOR", "LBN"], "pl": ["govsau", "govqat", "govare", "govkwt"],
   "m": "The eight countries the source lists as using the kafala system are shaded. The ringed points are the capitals of Saudi Arabia, Qatar, the United Arab Emirates and Kuwait."},
  {"cap": "The Same Tie in a Rich Democracy",
   "t": ("Tying a visa to one employer is not special to the Gulf. Canada brings in farm and low-wage workers on permits that name a single employer. The number of permit holders in its Temporary Foreign Worker Program rose from about 84,000 in 2018 to nearly 136,000 in 2022."
         "<br><br>In 2023 the UN's Special Rapporteur on contemporary forms of slavery, Tomoya Obokata, spent two weeks in Canada. A special rapporteur is an independent expert appointed by the UN to report on one subject. He described the farm and low-wage parts of the programme as 'a breeding ground for contemporary forms of slavery'."
         "<br><br>His reasoning was about the permit and not about individual bad employers. A worker who is dismissed may be deported. So workers 'cannot report abuses without fear of deportation'. He was told of unpaid wages, long hours, and physical and verbal abuse. The Canadian government rejected his description."
         "<br><br>Kafala and the Canadian permit come from different legal traditions and arrive at the same result. Under both, the employer decides whether the worker may stay in the country, so a worker who complains risks being sent home."),
   "y": "2018 to 2024", "p": "Canada", "ll": [-96, 56], "z": 2.6, "src": [CANADA, CANADA2], "add": ["CAN"], "pl": ["govcan", "ohchr"],
   "pins": [[-75.7, 45.42, "Ottawa"]],
   "m": "Canada is shaded and its capital is labelled. The UN human rights office, which supports the Special Rapporteur, is ringed in Geneva and may be off the screen."},
  {"cap": "A Year of Wages to Get the Job",
   "t": ("The visa is half of the hold. The other half is the debt. The ILO's principle is that no worker should pay to be recruited. In practice recruiters and the chains of agents beneath them charge the worker, and the worker borrows."
         "<br><br>Bangladesh measures this. Its statistics office found in its 2024 labour survey that a Bangladeshi going abroad to work pays on average 463,000 taka, which is more than 3,500 dollars. Average earnings abroad are about 42,600 taka a month. So the worker needs almost eleven months of full wages just to get back to zero. An earlier survey found that about 81 per cent of the men borrowed to pay."
         "<br><br>A study by New York University found that workers going to the Gulf spend between 10 and 18 months of salary on these fees, and that Bangladeshis pay the most."
         "<br><br>Put the two halves together. The worker arrives owing a year's pay, on a visa that ends if the employer says so. If the wage is lower than promised or is not paid, the worker can accept it or be sent home with the debt. The ILO counts debt of this kind as one of the main routes into forced labour."),
   "y": "2024", "p": "Bangladesh to the Gulf", "ll": [68, 24], "z": 3.0, "src": [FEES, FEES_ILO, FEES_NYU], "add": ["BGD"], "pl": ["bbs"],
   "pins": [[90.4, 23.8, "Dhaka: about 3,500 dollars paid before leaving"], [46.7, 24.7, "Riyadh"], [55.3, 25.2, "Dubai"]],
   "arcs": [[[90.4, 23.8], [46.7, 24.7]], [[90.4, 23.8], [55.3, 25.2]]],
   "m": "Bangladesh is shaded. The lines join Dhaka to two Gulf cities to show the direction of travel; they are not routes anyone followed, and the source does not give numbers for each city. The Bangladesh Bureau of Statistics is ringed in Dhaka."},
 ]})

FLOWS.append({
 "id": "border", "part": 2, "title": "Borders That Deliver Workers",
 "kick": "Closing a border does not stop people moving. It decides who they have to pay, and what can be done to them on the way.",
 "sum": ("People move to find work. Where a government offers them a legal way in, they use it, with the debts and ties the last chapter described. Where it offers none, they still move, and they do so in the hands of smugglers and traffickers. "
         "A person with no legal status in the country they are crossing cannot go to the police, because the police are looking for them."
         "<br><br>This chapter is about what governments do at their borders and what follows from it. The first slide shows where victims who were later identified had been taken from and to. "
         "The second shows a group of governments paying another country's forces to stop migrants, and what a UN mission found happening to the people who were stopped. "
         "The third shows a newer form: people who answered a job advertisement abroad and were held in guarded compounds, with officials of the host country sharing the profit."
         "<br><br>In each case the trafficker's power comes from the migrant's lack of legal standing, and that standing is set by governments."),
 "rec": "Where there is no legal route, migrants fall to traffickers; European governments funded Libyan forces whose detention centres held enslaved people, and officials profited from scam compounds in South-East Asia.",
 "src": [CTDC, LIBYA, SCAM],
 "steps": [
  {"cap": "Where Identified Victims Were Taken",
   "t": ("The lines now on the map come from the Counter-Trafficking Data Collaborative, a shared database of case records kept by the UN migration agency and several charities. Each record is a person who was identified as trafficked and helped by one of them."
         "<br><br>This map holds 1,297 corridors between pairs of countries from those records, covering about 56,900 people, and another 33,600 people trafficked inside their own country. The largest cross-border corridors are Mexico to the United States, with 6,877 people; Ukraine to Russia, with 4,071; and Nigeria to Libya, with 2,492."
         "<br><br>These lines show where help reached people. They do not show where trafficking is most common. A corridor is thick where an organisation was working and recording. Most of the people counted in the earlier chapters never appear in any such record."
         "<br><br>Even so, the lines show a pattern. They mostly run from poorer countries to richer neighbours, along the same paths as ordinary migration for work. Trafficking follows the routes people take to find work, and it gets harder to escape at the points where the legal path ends. The next two slides look at two of those points."),
   "y": "Records to 2026", "p": "The whole world", "ll": [10, 25], "z": 1.3, "src": [CTDC], "lay": {"routes": True}, "pl": ["iom"],
   "m": "The lines are this map's trafficking corridors, drawn between the middles of two countries from Counter-Trafficking Data Collaborative records. Thicker lines mean more people. They are not paths anyone travelled. The UN migration agency, which hosts the database, is ringed in Geneva."},
  {"cap": "Libya: Paid to Stop the Boats",
   "t": ("Nigeria to Libya is one of the thickest lines on the last slide. Libya is where people from across Africa wait to cross the Mediterranean Sea to Europe. European governments want the crossings stopped, and they have paid Libyan forces to do it."
         "<br><br>A fact-finding mission set up by the UN Human Rights Council reported in March 2023. It found reasonable grounds to believe that crimes against humanity had been committed against migrants in Libya since 2016, including enslavement and sexual slavery. Migrants were held in detention centres under the 'actual or nominal control' of Libya's Directorate for Combating Illegal Migration and its coast guard. Some were traded to outside parties to work."
         "<br><br>Those same bodies, the mission said, received technical, logistical and financial support from the European Union and its member states so that they would intercept migrants. One of the mission's three members said that this support had 'aided and abetted' the abuses. The mission called on all outside parties to stop supporting the Libyan bodies involved."
         "<br><br>The people who were intercepted had committed the offence of trying to cross a border. The mission found some of them enslaved in centres run by bodies that received European support."),
   "y": "2016 to 2023", "p": "Libya and the central Mediterranean", "ll": [14, 32], "z": 3.4, "src": [LIBYA, LIBYA2], "add": ["LBY"], "pl": ["libdcim", "eucom"],
   "pins": [[13.19, 32.89, "Tripoli: detention centres"], [12.6, 35.5, "Lampedusa, Italy"]], "arcs": [[[8.0, 9.5], [13.19, 32.89]], [[13.19, 32.89], [12.6, 35.5]]],
   "m": "Libya is shaded. The lines show the direction of travel, from Nigeria to Tripoli and from Tripoli towards Italy; they are not exact routes. The ringed organisations are Libya's migration directorate in Tripoli and the European Commission in Brussels, which may be off the screen."},
  {"cap": "Scam Compounds: Lured by a Job Advert",
   "t": ("In South-East Asia a different border trap opened after 2020. People answered online advertisements for office jobs in another country, travelled there, and were locked into compounds where they were made to run internet frauds: fake investments, fake romances and illegal gambling."
         "<br><br>The UN human rights office reported in August 2023 that at least 120,000 people in Myanmar and about 100,000 in Cambodia may be held in this way, with more in Laos, the Philippines and Thailand. Most are men, and most are not citizens of the country where they are held. Many are educated. The report describes torture, sexual violence and people being detained at will. The compounds earn billions of dollars a year."
         "<br><br>The UN's human rights chief said of the people inside: 'They are victims. They are not criminals.' He said so because police often treat them as the fraudsters."
         "<br><br>Compounds on this scale cannot be hidden from a government. The American grading report for 2026 kept Cambodia in its lowest tier. It said that some senior officials and police had profited from the compounds and had stepped in to protect them."),
   "y": "2023 to 2026", "p": "Myanmar, Cambodia and their neighbours", "ll": [101, 16], "z": 3.6, "src": [SCAM, SCAM2], "add": ["MMR", "KHM", "LAO", "PHL", "THA"], "pl": ["ohchr"],
   "pins": [[96.1, 19.75, "Myanmar: at least 120,000 people"], [104.9, 12.5, "Cambodia: about 100,000 people"]],
   "m": "The five countries the UN report names are shaded. The two labelled points carry its estimates for Myanmar and Cambodia; each label sits near the middle of the country, not at a compound."},
 ]})

FLOWS.append({
 "id": "child", "part": 2, "title": "Children: The Legal Kind",
 "kick": "In the United States a twelve-year-old may legally be hired to work on a farm for unlimited hours. In West Africa 1.56 million children grow the cocoa in the world's chocolate.",
 "sum": ("The first chapter counted 138 million children in child labour. It would be easy to assume that all of it is against the law. Much of it is not. Governments write the minimum ages and the list of jobs children may do, and they write exceptions into both."
         "<br><br>This chapter looks at three places where children work in full view. The first is a rich country, where a legal exception puts children in the fields and where state legislatures have been loosening the rules. "
         "The second is the cocoa farms of West Africa, where an American government survey counted the children one harvest season. The third is the hand-dug mines of central Africa, where researchers have walked from site to site and recorded what they saw."
         "<br><br>The slides run from the law to the crop to the mine so that one point is clear by the end. Children work where adults are paid too little, and the price paid for the crop or the ore is set far from the farm and the mine."),
 "rec": "Child labour is partly legal: American law lets twelve-year-olds work on farms, and 1.56 million children work in the cocoa of two countries.",
 "src": [USKIDS, EPI, COCOA, IPIS],
 "steps": [
  {"cap": "Twelve Years Old on an American Farm",
   "t": ("American law sets fourteen as the minimum age for almost every job and limits the hours of those under sixteen. Farming is the exception. A child of twelve can be hired to work on a farm for any number of hours outside school, with a parent's permission. Work classed as hazardous is allowed on farms from sixteen, and from eighteen everywhere else. National Public Radio traced the exception to the Jim Crow South, the period when southern states enforced racial segregation and farm labour was largely Black."
         "<br><br>Outside farming, breaches of the law have been rising. The Department of Labor found 37 per cent more children employed illegally in 2022 than in 2021, and nearly four times as many as in 2015."
         "<br><br>The answer in many states has been to loosen the law. The Economic Policy Institute, a research group in Washington, counted 17 states that weakened their child labour rules between 2021 and 2025, in what it describes as a campaign backed by industry groups."
         "<br><br>So child labour is not found only in poor countries or outside the law. In one of the richest countries, a child in the fields is working within the law, and employers who want more young workers ask the legislature for them."),
   "y": "2015 to 2025", "p": "United States", "ll": [-96, 38], "z": 3.0, "src": [USKIDS, EPI, EPI2], "add": ["USA"], "pl": ["epi"],
   "m": "The United States is shaded. The source counts 17 states that weakened their rules but this map does not carry the list, so no states are marked. The Economic Policy Institute is ringed in Washington."},
  {"cap": "1.56 Million Children in Cocoa",
   "t": ("Ivory Coast and Ghana grow nearly 60 per cent of the world's cocoa, the bean chocolate is made from. The United States Department of Labor paid the research institute NORC, at the University of Chicago, to count the children working in it."
         "<br><br>In the 2018 to 2019 harvest NORC found 1.56 million children in child labour on cocoa farms in the two countries. Of them, 1.48 million, or 95 per cent, were doing hazardous work: using machetes, carrying heavy loads, clearing land and working with pesticides."
         "<br><br>Among farming households in the cocoa regions, the share of children in child labour rose from 31 per cent to 45 per cent in ten years."
         "<br><br>This is where the fourth slide of the first chapter leads. About 95 per cent of the world's cocoa is grown by families on small farms, by the count of the International Cocoa Organization, and they sell their beans at a price they do not set. When that price does not pay for hired adults, the family's children do the work. The companies that buy the beans and set the price appear in the next part."),
   "y": "2018 to 2019", "p": "Ivory Coast and Ghana", "ll": [-4, 7.5], "z": 5.0, "src": [COCOA, COCOA2, SMALLF], "add": ["CIV", "GHA"], "pl": ["norc", "dolilab"],
   "pins": [[-5.5, 6.8, "Ivory Coast"], [-1.2, 6.7, "Ghana"]],
   "m": "Ivory Coast and Ghana are shaded and labelled. The survey gives one figure for the two countries together. The institute that ran the survey and the US department that paid for it are ringed in Chicago and Washington and are off the screen."},
  {"cap": "Mines Counted Site by Site",
   "t": ("In DR Congo and the Central African Republic the count has been made on foot. IPIS, a research institute in Antwerp, Belgium, sends teams to artisanal mines. These are mines dug by hand, without machinery, by people who are not employees of any company. The teams record the minerals, the number of workers, whether armed groups interfere, and whether children are working."
         "<br><br>This map holds [[ipis]] of the sites IPIS has visited in the two countries. At [[ipis_child]] of them, or [[ipis_child_pct]] in every hundred, its teams saw children under fifteen at work. At [[ipis_forced]] they recorded forced labour."
         "<br><br>IPIS records which minerals each site produces. The United States Department of Labor's list of goods made with child labour includes copper ore from DR Congo, and it adds lithium-ion batteries made in China, because that ore goes into them. Those are the batteries in phones, laptops and electric cars."
         "<br><br>The first chapter said that electronics are the G20's largest at-risk import. This slide shows the start of that chain: a child at a pit in central Africa, several sales away from a finished product."),
   "y": "Field visits to 2026", "p": "DR Congo and the Central African Republic", "ll": [23.5, -1.5], "z": 4.0, "src": [IPIS, DOL], "add": ["COD", "CAF"], "pl": ["ipis"], "lay": {"sites": ["ipis"]},
   "m": "DR Congo and the Central African Republic are shaded. Each dot is one artisanal mining site visited by IPIS and carried on this map; all [[ipis]] are shown. IPIS is ringed in Antwerp and is off the screen."},
 ]})

# =============================================================================================== PART 4
FLOWS.append({
 "id": "goods", "part": 3, "title": "What It Makes",
 "kick": "The American government keeps a list of goods made by children or forced workers. It has 204 kinds of goods on it, from 82 countries, and it grows with every edition.",
 "sum": ("The story now moves from governments to business. Forced labour and child labour exist to make things, and nearly all of those things are sold. This chapter sets out what they are and where they are made, so that the next chapter can ask who buys them."
         "<br><br>The first slide uses the most complete public list there is. The second ties that list to the trade figures from the first chapter and names the countries where the largest at-risk products are made. "
         "The third goes to sea, where a workplace can stay out of every government's reach for months. The fourth looks at one building material made across South Asia, and counts the places where it is made from satellite pictures."
         "<br><br>The slides show that this is not a matter of a few bad products. It covers the basic materials of ordinary life: food, clothes, phones, bricks and the panels that make clean electricity."),
 "rec": "204 goods from 82 countries are on the list, among them electronics, clothes, palm oil, solar panels, fish and bricks.",
 "src": [DOL, GSI_IMP, FISH],
 "steps": [
  {"cap": "204 Goods From 82 Countries",
   "t": ("Since 2009 the United States Department of Labor has published a list of goods that it has reason to believe are made by child labour or forced labour. The edition of September 2024 has 204 kinds of goods from 82 countries and areas."
         "<br><br>That edition added 72 entries. A record 37 goods appeared for the first time, among them lead, nickel, squid, the plastic PVC and the dried fruit called jujubes. Four entries were removed."
         "<br><br>The list also began to follow goods downstream. It now names 43 products made from an ingredient produced by child or forced labour: cotton clothes sewn in Vietnam from Chinese cotton, chocolate products made from West African cocoa, and sugar, molasses and rum made from Dominican sugarcane. Among mined goods, gold, coal and diamonds are named most often."
         "<br><br>The department says the list is not meant to punish. Nothing happens to a product because it is on it. So one government has written down, in public, 204 kinds of goods that reach its shops from child and forced labour, and being on the list has no effect on whether they are sold."),
   "y": "2024", "p": "The whole world", "ll": [20, 15], "z": 1.2, "src": [DOLN, DOL], "pl": ["dolilab"],
   "m": "No countries are shaded: this map does not yet hold all 204 goods, so a shaded map would be incomplete. The goods it does hold are listed in each country's box after the story is closed. The US Department of Labor office that keeps the list is ringed in Washington."},
  {"cap": "Phones, Clothes, Palm Oil and Solar Panels",
   "t": ("Walk Free matched products like these against what the G20 countries import, and named where the largest come from."
         "<br><br><b>Electronics</b>, 243.6 billion dollars: from China and Malaysia. In Malaysia's electronics factories many of the workers are migrants from Bangladesh, Nepal, Myanmar and Indonesia, recruited with the fees and debts described earlier."
         "<br><br><b>Clothes</b>, 147.9 billion dollars: from Argentina, Bangladesh, Brazil, China, India, Malaysia and Vietnam."
         "<br><br><b>Palm oil</b>, 19.7 billion dollars: from Indonesia and Malaysia."
         "<br><br><b>Solar panels</b>, 14.8 billion dollars: from China, where about 45 per cent of the world's polysilicon came from the Uyghur region in 2021."
         "<br><br><b>Textiles</b>, 12.7 billion dollars, and <b>fish</b>, 6.3 billion dollars, caught by fleets from China, Ghana, Indonesia, Thailand and Taiwan."
         "<br><br>These are the main goods of world trade. The countries that make them are shaded. The price each factory or plantation receives is set by a buyer in one of the importing countries, and that buyer's position is the subject of the next chapter."),
   "y": "2021 trade data", "p": "The producing countries", "ll": [70, 12], "z": 1.6, "src": [GSI_IMP],
   "add": ["CHN", "MYS", "BGD", "BRA", "IND", "VNM", "ARG", "IDN", "GHA", "THA", "TWN"],
   "m": "The countries the source names as origins of the largest at-risk imports, and as home to the fishing fleets it flags, are shaded."},
  {"cap": "At Sea, Out of Reach",
   "t": ("Fish is on the list for a reason that has to do with the workplace. A fishing boat on the open ocean can stay away from port for months or years. The crew cannot leave, cannot phone and cannot be visited by an inspector."
         "<br><br>The ILO's estimate, which it calls very conservative, is that 128,000 fishers were in forced labour in 2021. Its survey of migrant fishers in South-East Asia found one in five in forced labour. The methods are the familiar ones: a debt to the recruiter, identity papers kept by the captain, wages held back until the end of a voyage that keeps being extended."
         "<br><br>Finding the employer is harder still. A coalition of research groups listed nearly 500 fishing vessels accused of forced labour between 2010 and 2023. About 22 per cent were owned by European companies, and for many the real owner could not be found."
         "<br><br>The dots on the map come from a study that used satellite tracking to model where vessels with a high risk of forced labour fished. They cover parts of every ocean. No government's labour law is enforced on the high seas, so the gaps described in the last part apply there to everyone on board."),
   "y": "2018 to 2023", "p": "The world's oceans", "ll": [20, 5], "z": 1.2, "src": [FISH, FISH2, FISH3, PNAS], "lay": {"cells": "vessels"},
   "m": "Each dot is the middle of a square of ocean, 2.5 degrees on a side, in which a published model placed fishing by vessels it scored as high-risk for forced labour. All the squares this map carries are shown. A square identifies no ship. Source: McDonald and others, PNAS, 2021, using fishing activity from 2018."},
  {"cap": "62,671 Brick Kilns",
   "t": ("Bricks are on the American list for Afghanistan, Bangladesh, Myanmar and other countries. They are made in kilns, which are large outdoor ovens where clay is moulded by hand and fired."
         "<br><br>Researchers at the Indian Institute of Technology Gandhinagar taught a computer to find kilns in satellite pictures and checked the results by hand. Across the plain that runs through Pakistan, northern India, Bangladesh and part of Afghanistan they found 62,671."
         "<br><br>This map shows a sample of them as dots. A dot is a kiln. It is not proof that this particular kiln uses forced labour. The map marks kilns because the brick trade in South Asia is the industry where debt bondage is most consistently documented. In debt bondage a family takes an advance from the kiln owner at the start of the season and works to pay it off, and the debt can pass to the children."
         "<br><br>The count gives the scale. An inspector who visited one kiln every working day would need more than two hundred years to see each of them once. The earlier parts showed how little enforcement there is. Here the number of workplaces alone puts them beyond what any inspectorate could cover."),
   "y": "Satellite images to 2024", "p": "The Indo-Gangetic Plain", "ll": [80, 26.5], "z": 4.0, "src": [KILN, DOL], "add": ["PAK", "IND", "BGD", "AFG"], "lay": {"sites": ["kilns"]},
   "m": "The four countries the kiln dataset covers are shaded. Each dot is a satellite image tile in which kilns were found, from the sample of the dataset this map carries, so the dots are fewer than 62,671. The arithmetic on inspection time is this map's own: 62,671 divided by about 260 working days a year."},
 ]})

FLOWS.append({
 "id": "buyers", "part": 3, "title": "The Buyers at the Top",
 "kick": "The chocolate industry promised in 2001 to end the worst child labour in its cocoa by 2005. It set the deadline itself, moved it three times and has missed it each time.",
 "sum": ("Every product in the last chapter is bought by somebody. At the top of each chain is a small number of large companies: the brands that sell chocolate, clothes and phones. They do not own the farms or most of the factories. They place orders, and they set the price and the delivery date."
         "<br><br>That position gives them the most power in the chain and the least legal responsibility. The worker's employer is a supplier, or a supplier's supplier, in another country. This chapter shows what the buyers have done with that position."
         "<br><br>The first slide follows one industry's promise over twenty years. The second shows what happened when people who said they had been enslaved as children tried to hold two of its companies to account in court. "
         "The third gives an outside score for how the largest buyers in three industries handle forced labour. The fourth looks at the method the buyers use to check their suppliers, and at what it certified."
         "<br><br>Each slide tests a different way the top of the chain might be made to answer for the bottom: by promise, by lawsuit, by published score, and by inspection."),
 "rec": "The buyers set the price and the deadline but not the blame: their promise on cocoa failed, the court case against them was dismissed, and their audits certified factories that then killed their workers.",
 "src": [COCOA3, NESTLE, KTC, AUDIT3],
 "steps": [
  {"cap": "Twenty Years of Missed Deadlines",
   "t": ("In 2001 an American congressman, Eliot Engel, proposed a law that would have required chocolate to carry a label saying whether it was made without child labour. According to the Child Labor Coalition, the chocolate industry fought the proposal."
         "<br><br>What it accepted in its place was a voluntary agreement, named the Harkin-Engel Protocol after Engel and Senator Tom Harkin. The companies promised to end the 'worst forms of child labour' in their cocoa by 2005. No penalty was attached, and the industry was left to check its own progress."
         "<br><br>The 2005 deadline was missed. So were new ones in 2008 and 2010. The goal was then lowered to a 70 per cent cut by 2020. That was missed as well. The survey in the last part was the test of it: 1.56 million children, with the share of children working in cocoa regions up from 31 to 45 per cent."
         "<br><br>For twenty years the agreement stood in the place where a law would have been. A buyer who would rather not be regulated can offer a promise in exchange, and this promise carried no penalty for breaking it."),
   "y": "2001 to 2020", "p": "Washington and West Africa", "ll": [-40, 25], "z": 2.2, "src": [COCOA3, COCOA, COCOA2], "add": ["CIV", "GHA"], "pl": ["wcf"],
   "pins": [[-77.04, 38.9, "Washington: the agreement of 2001"], [-5.5, 6.8, "Ivory Coast and Ghana: the cocoa farms"]], "arcs": [[[-5.5, 6.8], [-77.04, 38.9]]],
   "m": "Ivory Coast and Ghana are shaded. The line joins the cocoa region to Washington, where the agreement was signed. The World Cocoa Foundation, the industry's association, is ringed in Washington."},
  {"cap": "The Court Door Closes",
   "t": ("If a promise cannot be enforced, a court might do it. Six men from Mali sued Nestle USA and Cargill in an American court. Nestle is one of the largest chocolate sellers and Cargill one of the largest cocoa traders. The men said they had been trafficked as children to cocoa farms in Ivory Coast and made to work without pay. They said the companies bought cocoa from those farms and gave them financial and technical support while knowing children were enslaved there."
         "<br><br>They used an American law from the eighteenth century that lets foreigners sue in the United States over serious breaches of international law."
         "<br><br>In June 2021 the Supreme Court ended the case, by eight votes to one, without deciding whether the men's account was true. The Court held that the law does not apply to acts abroad, and that making company decisions in the United States is not enough to bring a case under it. Nestle said it had never engaged in the child labour alleged."
         "<br><br>The result reaches beyond cocoa. The harm happens in one country and the buyer's decisions are made in another. The court in the buyer's country says the harm is outside its reach. The court where the harm happened has no power over the buyer."),
   "y": "2021", "p": "Washington, Mali and Ivory Coast", "ll": [-40, 25], "z": 2.2, "src": [NESTLE, NESTLE2, NESTLE3], "add": ["MLI", "CIV"], "pl": ["ussc", "nestle", "cargill"],
   "pins": [[-8.0, 12.65, "Mali: where the six men came from"], [-5.5, 6.8, "Ivory Coast: the cocoa farms"], [-77.0, 38.89, "Washington: the Supreme Court"]], "arcs": [[[-8.0, 12.65], [-5.5, 6.8]], [[-5.5, 6.8], [-77.0, 38.89]]],
   "m": "Mali and Ivory Coast are shaded. The lines join Mali to the cocoa region and the cocoa region to Washington. The ringed organisations are the Supreme Court and the two companies' American head offices."},
  {"cap": "Twenty Points Out of a Hundred",
   "t": ("With no promise that binds and no court that will hear the case, what remains is what the buyers choose to do. KnowTheChain measures that. It is run by three non-profit groups and scores the largest companies in three industries on what they disclose about preventing forced labour among their suppliers. The score runs from 0 to 100."
         "<br><br>Its latest results: the 45 largest electronics and technology companies scored 20 on average. The 65 largest clothing and footwear companies scored 21 on average. Of the 45 largest food and drink companies it said the industry was 'woefully ill-equipped'."
         "<br><br>The scores are low in a particular way. In its food and drink benchmark KnowTheChain reported the poorest results on two things: listening to workers, and the companies' own buying practices. Buying practices are the price and the deadline. A buyer that presses for a lower price and a faster delivery leaves the supplier fewer ways to make the order pay, and unpaid overtime and unpaid wages are among them."
         "<br><br>These are the same three industries that the first chapter found at the top of the at-risk imports: electronics, clothes and food."),
   "y": "2023 to 2026", "p": "The whole world", "ll": [-20, 35], "z": 1.6, "src": [KTC], "pl": ["ktc"],
   "m": "No countries are shaded: the scores are for companies, not countries. KnowTheChain's host organisation is ringed in London."},
  {"cap": "Certified Three Weeks Before the Fire",
   "t": ("When buyers are asked how they know their suppliers treat workers lawfully, the usual answer is the social audit. An auditing firm visits the factory, checks it against a standard and issues a report or a certificate. The buyer or the factory pays the firm."
         "<br><br>In September 2012 the Italian firm RINA issued the Ali Enterprises clothing factory in Karachi, Pakistan, a certificate under a standard called SA8000. About three weeks later the factory burned. More than 250 workers died behind barred windows and locked exits."
         "<br><br>In April 2013 the Rana Plaza building in Bangladesh, which housed five clothing factories, collapsed and killed more than 1,100 workers. An audit by the German firm TUV Rheinland some months earlier had described the building as of good construction quality."
         "<br><br>Human Rights Watch interviewed auditors for a 2022 report. They described short visits, pressure on prices, and the conflict of being paid by the party they inspect. These two cases were about fire and building safety. The same audits are the buyers' evidence that there is no forced labour or child labour, and debts and held-back wages are much harder to see on a factory visit than a locked exit."),
   "y": "2012 to 2022", "p": "Karachi and Dhaka", "ll": [78, 25], "z": 3.4, "src": [AUDIT, AUDIT2, AUDIT3], "add": ["PAK", "BGD"], "pl": ["rina", "tuv", "sai", "hrw", "ccc"],
   "pins": [[67.0, 24.86, "Karachi: Ali Enterprises, more than 250 dead"], [90.26, 23.85, "Savar, near Dhaka: Rana Plaza, more than 1,100 dead"]],
   "m": "Pakistan and Bangladesh are shaded and the two sites are labelled. The ringed organisations are the two auditing firms, the body that owns the SA8000 standard, and the two groups whose reports the slide uses; they are in Europe and New York and are off the screen."},
 ]})

FLOWS.append({
 "id": "laws", "part": 3, "title": "Laws That Ask for a Statement",
 "kick": "Britain's law on slavery in supply chains lets a company state that it has done nothing. The one power to enforce it has never been used.",
 "sum": ("The last chapter showed that promises, lawsuits, scores and audits have not made the buyers answer for the bottom of their chains. Governments in the buying countries could do it by law. Some have passed laws. This chapter looks at what those laws require."
         "<br><br>There are two kinds. The first asks a company to publish a statement about what it is doing. The second stops goods at the border. The two slides take one example of each: Britain's Modern Slavery Act, the best known law of the first kind, and the American import ban, the most active law of the second."
         "<br><br>The comparison shows where a government's real powers lie. A statement costs a company little to write. A shipment held at the port costs it the value of the goods, and the second slide shows how small a share of the trade is actually held."),
 "rec": "Britain's reporting law has never been enforced, and the American import ban stops well under one per cent of the at-risk goods that arrive each year.",
 "src": [MSA, UFLPA, GSI_IMP],
 "steps": [
  {"cap": "A Statement Nobody Has to Write Well",
   "t": ("Britain's Modern Slavery Act of 2015 was presented as a model for the world. Its rule for business is section 54. Any company selling in Britain with yearly sales of 36 million pounds or more must publish a statement each year on the steps it has taken against slavery and trafficking in its business and among its suppliers."
         "<br><br>The law says what a statement 'may' include and requires none of it. A company complies if it publishes a statement saying it has taken no steps at all."
         "<br><br>There is one way to enforce even that. A government minister can ask a court for an injunction, which is an order from a judge, telling a company to publish. In more than ten years the power has never been used. An official review in 2019 estimated that 40 per cent of the companies covered were not complying. The government has said it did not act because of the cost and the difficulty of judging compliance."
         "<br><br>In 2026 a bill to add fixed contents and fines was before Parliament. Until it passes, the law asks the buyers for a document, does not check what the document says, and does nothing when the document is missing."),
   "y": "2015 to 2026", "p": "London, United Kingdom", "ll": [-2, 54], "z": 4.0, "src": [MSA, MSA2, MSA3], "add": ["GBR"], "pl": ["ukho"],
   "pins": [[-0.13, 51.5, "London"]],
   "m": "The United Kingdom is shaded and London is labelled. The Home Office, the ministry that holds the unused enforcement power, is ringed."},
  {"cap": "The One Rule With a Gate",
   "t": ("The United States bans imports made with forced labour. Customs enforces the ban in two ways. It can issue an order against the goods of a named producer. The map shades the countries whose producers are under such an order in this map's records. And under the law on Xinjiang it turns back anything linked to that region or to the 187 listed companies."
         "<br><br>This is the strongest rule in the whole system, because it does not depend on the exporting government or on a court. The goods do not enter unless the importer proves they are clean."
         "<br><br>Under the Xinjiang law, customs detained shipments worth about 4 billion dollars in four years, or about 1 billion dollars a year. Walk Free estimates that the United States imports 169.6 billion dollars of at-risk goods every year. One billion out of 169.6 billion is about six tenths of one per cent."
         "<br><br>So the strongest rule there is stops well under one hundredth of the trade it is aimed at. The remainder goes through to the shops. That is the last link in the business chain, and it leaves the person at the bottom, who is the subject of the next part."),
   "y": "2022 to 2026", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [UFLPA, UFLPA2, GSI_IMP], "add": "CBP", "pl": ["cbp"],
   "m": "The shaded countries are those with a producer named in a US customs forced-labour order among this map's records, which are taken from a mirror of the customs list and may not be complete. The comparison of 4 billion dollars over four years with 169.6 billion dollars a year is this map's own arithmetic from the two sources, which measure different things. US Customs and Border Protection is ringed in Washington."},
 ]})

# =============================================================================================== PART 5
FLOWS.append({
 "id": "home", "part": 4, "title": "Behind a Front Door",
 "kick": "Eighty million people work in other people's homes, and in most cases the labour law stops at the door. Twenty-two million people are in a marriage they did not agree to.",
 "sum": ("The story has reached the bottom of the chain. The levels above it have set the conditions: treaties with exceptions, visas that tie, debts, buyers who are out of reach of the law, and rules that are rarely enforced. This part looks at two places where those conditions fall on one person with nobody watching."
         "<br><br>Both are inside a home. A factory can be inspected and a farm can be seen from the road. A house is private, and governments have mostly chosen to treat what happens to a worker or a wife inside it as private too."
         "<br><br>The first slide is about people employed in homes: who they are, and how the law leaves them out. The second is about forced marriage, which the world's estimates count as modern slavery in its own right and which involves almost as many people as forced labour."),
 "rec": "Most of the world's 80 million domestic workers are outside the labour law, and 22 million people are in forced marriages.",
 "src": [DOM, DOM2, GEMS],
 "steps": [
  {"cap": "The Workers the Labour Law Leaves Out",
   "t": ("A domestic worker is a person paid to work in someone else's home: cleaning, cooking, and caring for children or old people. The ILO counted 75.6 million of them in 2019 and 80 million in 2025. Three in four are women, and many are migrants."
         "<br><br>About 81 per cent are in informal employment, which means they have no contract that the law recognises and no social insurance. That is twice the rate for other employees. They earn on average 56 per cent of what other employees earn."
         "<br><br>The ILO asked why so many are informal. In two cases out of three the answer was the law. The country's labour and social security laws leave out domestic workers altogether. In the remaining third the law covers them and is not applied."
         "<br><br>Now add the earlier chapters. A migrant domestic worker in a country with tied visas lives in her sponsor's house. Her passport is often in the sponsor's keeping. The labour law does not cover her, she works out of sight of any inspector, and leaving the house without permission is an offence. Each of those conditions was set by a government."),
   "y": "2019 to 2025", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [DOM, DOM2, DOM3, KAFALA], "pl": ["ilo"],
   "m": "No countries are shaded: the ILO's figures are world totals. The ILO is ringed in Geneva."},
  {"cap": "22 Million Forced Marriages",
   "t": ("Half of the first chapter's figure has not been mentioned since. Of the 49.6 million people in modern slavery, 22 million are in a forced marriage: a marriage that one or both partners did not freely agree to. The number rose by 6.6 million in five years. The estimates count the marriage of a child as forced, because a child cannot give consent."
         "<br><br>It is counted with forced labour because the conditions are the same. The person did not choose, cannot leave, and is usually expected to work in the house, on the family's land and in bringing up children, without pay."
         "<br><br>The law has a part here too. A government decides the minimum age for marriage, what counts as consent, and whether forcing someone to marry is a crime. The trade union body ITUC, responding to the estimates, called for proper civil and criminal protection for victims of forced marriage in national law, which is a way of saying that many countries lack it."
         "<br><br>The two slides of this chapter describe the largest groups of people held in private. In both, the government has either left the home out of its law or has not enforced the law there."),
   "y": "2021", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [GEMS, S("https://news.un.org/en/story/2022/09/1126421", "UN News, 50 million people in modern slavery (September 2022)"), S("https://www.ituc-csi.org/modern-slavery-figures-2022", "ITUC on the 2022 modern slavery figures")], "data": "prev",
   "m": "The shading is the same as on the first slide of the story: Walk Free's estimate of people in modern slavery per 1,000, which includes forced marriage. The partners do not publish forced marriage separately for each country."},
 ]})

FLOWS.append({
 "id": "after", "part": 4, "title": "After Someone Gets Out",
 "kick": "A person who escapes is often arrested as an illegal migrant or as a criminal. The 236 billion dollars a year of unpaid wages is almost never paid back.",
 "sum": ("The last question is what the system does with a person who gets out, or is found. In principle that is the moment the rules start to work: the victim is protected, the employer is charged, and the wages are repaid."
         "<br><br>The two slides test that. The first looks at how people who come forward are treated by the authorities they come forward to. The second looks at the money, and whether it goes back to the workers it was taken from."
         "<br><br>What happens after escape decides whether anyone tries to escape. If coming forward leads to deportation with the debt still owing, then staying in a bad job is the sensible choice, and an employer can rely on that."),
 "rec": "People who come forward are often deported or charged, and the unpaid wages stay with the employers.",
 "src": [SCAM, CANADA, PROFIT],
 "steps": [
  {"cap": "Treated as the Offender",
   "t": ("This story has already met several people in this position. The people held in scam compounds can be wrongly identified by the police as criminals, since they were made to commit fraud. The UN's human rights chief had to say that they were victims. In Cambodia, the American report for 2026 found that victims were sometimes punished for immigration offences they had committed because they were trafficked."
         "<br><br>It is not only poorer countries. The same report's 2025 edition said that officials in Germany had 'inappropriately penalized some trafficking victims' for unlawful acts that were a direct result of being trafficked."
         "<br><br>The tied visa has the same effect built in. Under kafala, a worker who leaves an abusive employer has committed the offence of leaving. In Canada, the UN's expert found that workers could not report abuse 'without fear of deportation'."
         "<br><br>The reason is a clash between two sets of rules made by the same government. One says a person in forced labour is a victim. The other says a foreigner without a valid visa, or a person who took part in a crime, must be removed or charged. The police officer who meets that person applies the second rule first, and employers and traffickers know it."),
   "y": "2023 to 2026", "p": "Cambodia, Germany, the Gulf and Canada", "ll": [40, 30], "z": 1.5, "src": [SCAM, SCAM2, S("https://www.ecoi.net/en/document/2130595.html", "US Department of State, 2025 Trafficking in Persons Report: Germany"), KAFALA, CANADA],
   "add": ["KHM", "DEU", "CAN", "BHR", "KWT", "OMN", "QAT", "SAU", "ARE", "JOR", "LBN"],
   "m": "The countries named on the slide are shaded: Cambodia, Germany, Canada and the eight countries of the kafala system. They are examples from the sources used in this story, not a complete list of countries where victims are punished."},
  {"cap": "The Wages Never Come Back",
   "t": ("Go back to the figure from the first chapter. Private forced labour earns 236 billion dollars a year, and the ILO describes that money as wages that belong to the workers and stayed with the people exploiting them."
         "<br><br>Now follow the ways it could be returned. The 2014 Protocol is the treaty that asks governments to give victims a way to compensation, and most governments have not ratified it. In 112 countries forced labour carries no criminal penalty, so there is no conviction to attach a repayment order to. Where there is a penalty, about 8,000 traffickers a year are convicted worldwide. The buyers at the top of the chain cannot be sued in their own courts for what happened abroad."
         "<br><br>Each of these steps was covered in an earlier chapter. In order, they show that there is almost no route by which a worker's unpaid wage can be recovered, while the recruiter's fee was collected before the work began."
         "<br><br>So the cost stays with the worker, who goes home with the debt, and the profit is kept at every level above. The final chapter puts those levels side by side."),
   "y": "2024", "p": "The whole world", "ll": [20, 18], "z": 1.2, "src": [PROFIT, RIGHTSLAB, TIP25, NESTLE, P029TXT, P029], "data": "p029",
   "m": "The shading repeats the map of the Protocol of 2014: the 66 countries that have ratified the one treaty that provides for compensation. A worker held in an unshaded country has no treaty right to it."},
 ]})

# =============================================================================================== PART 6
FLOWS.append({
 "id": "chain", "part": 5, "title": "Every Level Gains",
 "kick": "Forced labour has lasted two hundred years after abolition because each level above the worker gains from it and none of them is made to pay.",
 "sum": ("This story began with a number: 50 million people. It then went down through the system that holds them. This closing chapter puts the levels together."
         "<br><br><b>The world level</b> wrote a ban with five exceptions and no penalty. Governments keep the right to compel prisoners and conscripts, and face nothing worse than a report. "
         "<b>National governments</b> gain directly where the state is the employer. Elsewhere they gain a supply of workers who cannot complain, through visas that tie and borders that leave migrants without legal standing. "
         "<b>Recruiters</b> are paid in advance by the worker. <b>Employers</b> keep wages worth about 10,000 dollars a year from each person, with a risk of conviction far below one in a thousand. "
         "<b>Buyers</b> get the lower price, and the courts in their own countries will not hear what was done to get it. <b>Importing governments</b> get cheaper goods, and stop well under one per cent of them at the border."
         "<br><br><b>The worker</b> pays the recruiter's fee, loses the wages, and on getting out risks deportation with the debt still owing."
         "<br><br>None of these levels needs the others to act in bad faith. Each follows the rules as written. The system works as a whole because the rules were written, level by level, by parties who gain from it."
         "<br><br>The following slides turn the map from the examples used in the story to the bodies that carry the most weight in these matters more generally."),
 "rec": "",
 "src": [GEMS, PROFIT, GSI_IMP, RIGHTSLAB],
 "steps": [
  {"cap": "The Levels in One View",
   "t": ("The map now shows one place for each level of the chain, joined in the order the story took."
         "<br><br><b>Geneva</b> is where the rules are written and watched. <b>Washington</b> is where the grades are given and where the largest share of the goods is bought. <b>Riyadh</b> stands for the governments that tie a worker's visa to an employer. <b>Dhaka</b> stands for the countries the workers leave, already in debt. <b>Abidjan</b>, in Ivory Coast, stands for the farms and mines where the price set by a buyer decides whether children work."
         "<br><br>The lines run downward from rule to government to worker, and then back up as goods. Each case in this story involved more than one of these places: a rule made in one, a visa or a debt arranged in another, and a buyer in a third."
         "<br><br>That is also why no single level has ended it. A government that stops goods at its border still keeps a tied visa at home. A company that drops one supplier still sets the same price for the next one. The ILO's members voted for compensation and most of them did not ratify it."),
   "y": "2026", "p": "The whole world", "ll": [20, 25], "z": 1.3, "src": [GEMS, PROFIT, GSI_IMP],
   "pins": [[6.14, 46.2, "Geneva: rules"], [-77.03, 38.9, "Washington: grades, buying"], [46.7, 24.7, "Riyadh: visa"], [90.4, 23.8, "Dhaka: debt"], [-4.02, 5.34, "Abidjan: price"]],
   "arcs": [[[6.14, 46.2], [-77.03, 38.9]], [[6.14, 46.2], [46.7, 24.7]], [[46.7, 24.7], [90.4, 23.8]], [[-4.02, 5.34], [-77.03, 38.9]], [[-4.02, 5.34], [6.14, 46.2]]],
   "m": "Each labelled point stands for one level of the chain described in the story, and the lines join them. The cities were chosen as examples from the story; other cities could stand for the same levels."},
  {"cap": "The Bodies With the Most Weight",
   "t": ("The ringed points are the bodies that, on the evidence in this story, have the most power over whether forced labour continues. They fall into five groups."
         "<br><br><b>The rule-writers.</b> The ILO in Geneva holds the treaties. The UN Office on Drugs and Crime in Vienna reports on trafficking worldwide."
         "<br><br><b>The governments that set the terms of trade.</b> The United States, through the State Department office that grades other countries and the customs service that can stop goods. Japan and Germany, the next two largest importers of at-risk goods, at 53.1 and 44 billion dollars a year. The European Commission, which proposes the European Union's trade and border rules; the Union's own ban on goods made with forced labour applies from December 2027. And the United Kingdom's Home Office, which holds the unused power over company statements. The G20 governments together import the 468 billion dollars of at-risk goods."
         "<br><br><b>The governments with the most people held.</b> India and China, with the two largest estimated numbers, 11 million and 5.8 million. Neither has ratified the Protocol of 2014."
         "<br><br><b>The governments that compel or tie workers.</b> North Korea and Eritrea, with the highest shares of people held. The regional government of Xinjiang, and the state corps there that has been reported to grow about a third of China's cotton. Turkmenistan, where monitors report that teachers, doctors and conscripts were sent to pick cotton in the 2025 harvest. And the Gulf states whose kafala laws cover tens of millions of migrants."
         "<br><br><b>The companies and industry bodies.</b> Here the measure is size, because size decides who sets the price. The Cocoa Barometer, written for a consortium of non-profit groups, gives the cocoa each company used in 2021. Among traders and processors it puts ofi at 1.02 million tonnes and Barry Callebaut at 988,000, and its authors estimate Cargill at 875,000. About 4.5 million tonnes passed through the six largest, in a season when about 5.1 million were ground worldwide; the companies sell to one another, so some beans are counted more than once. Among chocolate makers the authors estimate Mondelez at 400,000 tonnes, ahead of Nestle at 391,000 and Mars at 365,000. An older study by UNCTAD found that four processors ground more than 60 per cent of the world's beans in 2014. The World Cocoa Foundation speaks for the industry, and Social Accountability International owns the audit standard that certified Ali Enterprises. KnowTheChain scores the largest food and drink companies at an average of 15 out of 100 for what they do about forced labour among their suppliers."
         "<br><br>No source used here ranks companies by responsibility, and a company's place on this list says how much of the market it holds, not what happens on any farm that supplies it. The same bodies can be switched on in the Map key after the story is closed."),
   "y": "2026", "p": "The whole world", "ll": [20, 30], "z": 1.3, "src": [GEMS, GSI_IMP, GSI, UFLPA, XPCC, XPCC2, TKM, EUFLR, KAFALA, COCOA3, BARO, UNCTAD, KTCFB], "top": True,
   "m": "Every ringed point is one of the bodies named on this slide, at its seat. Click a point for a short description. After the story is closed, 'Bodies named in the story' in the Map key shows all the organisations, and 'Only the bodies with the most weight' shows these."},
 ]})

# ----------------------------------------------------------------------------- organisations
TYPES = [
    ["rule", "World rule-writers and monitors", "The United Nations bodies that hold the treaties, count the people and report on governments."],
    ["gov", "National rule-makers and enforcers", "Ministries, agencies and courts in the buying countries whose decisions reach other countries."],
    ["state", "Governments the story names", "Governments that impose forced labour, tie workers to employers or detain migrants, each at its capital."],
    ["firm", "Companies, industry bodies and auditors", "The companies, trade associations and auditing firms the story examines."],
    ["watch", "Researchers and monitors", "Research institutes, statistics offices and campaign groups whose findings the story rests on."],
]

def P(k, n, t, c, city, lat, lng, d, url="", top=0, url2=""):
    return {"k": k, "n": n, "t": t, "c": c, "city": city, "lat": lat, "lng": lng, "d": d, "url": url, "top": top, "url2": url2}

PLAYERS = [
    P("ilo", "International Labour Organization", "rule", "Switzerland", "Geneva", 46.2296, 6.1339, "The United Nations agency for work. Its member governments, employers and unions adopt the labour treaties, including the Forced Labour Convention of 1930 and its Protocol of 2014. It publishes the world estimates of forced labour and child labour. It can investigate and report but cannot fine a government. Its members have voted for measures against a government three times: Myanmar in 2000, Belarus in 2023 and Myanmar again in 2025.", "https://guide-supervision.ilo.org/defending/practice-on-the-use-of-article-33-of-the-ilo-constitution/", 1),
    P("unodc", "UN Office on Drugs and Crime", "rule", "Austria", "Vienna", 48.2348, 16.4170, "The United Nations office for crime. It publishes the Global Report on Trafficking in Persons from the cases governments report to it.", "https://www.unodc.org/unodc/data-and-analysis/tip.html", 1),
    P("iom", "International Organization for Migration", "rule", "Switzerland", "Geneva", 46.2215, 6.1215, "The United Nations migration agency. It is a partner in the world estimates of modern slavery and hosts the Counter-Trafficking Data Collaborative, the source of this map's trafficking corridors.", "https://www.ctdatacollaborative.org/"),
    P("ohchr", "UN Human Rights Office", "rule", "Switzerland", "Geneva", 46.2205, 6.1545, "The office of the UN High Commissioner for Human Rights. It wrote the reports on forced labour in North Korea and on scam compounds in South-East Asia, and supports the Special Rapporteur on contemporary forms of slavery.", "https://www.ohchr.org/en/documents/country-reports/forced-labour-democratic-peoples-republic-korea"),
    P("statetip", "US State Department trafficking office", "gov", "United States", "Washington", 38.8946, -77.0484, "The office that writes the yearly Trafficking in Persons Report, which grades more than 180 governments. A country in the lowest tier can lose some American aid. In 2015 Reuters reported that senior diplomats overruled the office's analysts on most disputed grades.", "https://www.state.gov/reports/2025-trafficking-in-persons-report", 1),
    P("dolilab", "US Department of Labor, international bureau", "gov", "United States", "Washington", 38.8931, -77.0144, "The bureau that keeps the List of Goods Produced by Child Labor or Forced Labor: 204 goods from 82 countries in its 2024 edition. The list carries no penalty. The bureau also paid for the survey of child labour in cocoa.", "https://www.dol.gov/agencies/ilab/reports/child-labor/list-of-goods"),
    P("cbp", "US Customs and Border Protection", "gov", "United States", "Washington", 38.8941, -77.0301, "The customs service that enforces the American ban on imports made with forced labour. It issues orders against named producers and, since 2022, turns back goods linked to Xinjiang or to the 187 listed companies.", "https://www.dhs.gov/uflpa", 1),
    P("ussc", "US Supreme Court", "gov", "United States", "Washington", 38.8906, -77.0044, "The court that in June 2021 ended, by eight votes to one, the case brought by six Malians against Nestle USA and Cargill over child slavery on cocoa farms, ruling that the law they used does not apply to acts abroad.", "https://law.justia.com/cases/federal/us/593/19-416/"),
    P("ukho", "UK Home Office", "gov", "United Kingdom", "London", 51.4958, -0.1296, "The ministry responsible for the Modern Slavery Act of 2015. Its minister can ask a court to order a company to publish a slavery statement. The power has never been used.", "", 1),
    P("eucom", "European Commission", "gov", "Belgium", "Brussels", 50.8437, 4.3826, "The executive body of the European Union, which proposes its trade and border rules. A UN mission found that support from the Union and its member states to Libyan forces had facilitated abuses against migrants. A Union law banning products made with forced labour from its market was adopted in 2024 and applies from 14 December 2027.", "https://valtioneuvosto.fi/en/-/1410877/eu-to-ban-products-made-with-forced-labour-regulation-now-in-force", 1),
    P("govprk", "Government of North Korea", "state", "North Korea", "Pyongyang", 39.0194, 125.7381, "Assigns every citizen a workplace, uses conscripts, students and prisoners as labour, and sends workers abroad while keeping most of their pay, according to the UN human rights office. Walk Free estimates that about 105 in every thousand people there are in modern slavery, the highest share of 160 countries.", "https://news.un.org/en/story/2024/07/1152146", 1),
    P("goveri", "Government of Eritrea", "state", "Eritrea", "Asmara", 15.3229, 38.9251, "Second on Walk Free's list of 160 countries, with about 90 in every thousand people estimated to be in modern slavery.", "https://www.walkfree.org/global-slavery-index/", 1),
    P("govxj", "Government of the Xinjiang region", "state", "China", "Urumqi", 43.8256, 87.6168, "The regional government whose labour programmes for Uyghurs and other minorities the United States treats, by law, as forced labour. Goods linked to the region are turned back at the American border. The Chinese government denies that the work is forced.", "https://www.dhs.gov/uflpa", 1),
    P("govsau", "Government of Saudi Arabia", "state", "Saudi Arabia", "Riyadh", 24.7136, 46.6753, "The largest of the countries using the kafala system, under which a migrant worker's visa is tied to one employer. Fourth on Walk Free's prevalence list. Since 2021 migrants can leave the country without the sponsor's permission, with government approval.", "https://www.cfr.org/backgrounder/what-kafala-system", 1),
    P("govqat", "Government of Qatar", "state", "Qatar", "Doha", 25.2854, 51.5310, "A kafala country that has removed the need for an employer's consent to change jobs and set a minimum wage for all nationalities. Critics say the changes are poorly enforced.", "https://www.cfr.org/backgrounder/what-kafala-system", 1),
    P("govare", "Government of the United Arab Emirates", "state", "United Arab Emirates", "Abu Dhabi", 24.4539, 54.3773, "A kafala country and seventh on Walk Free's prevalence list. It ratified the Protocol of 2014 in January 2026.", "https://www.cfr.org/backgrounder/what-kafala-system", 1),
    P("govkwt", "Government of Kuwait", "state", "Kuwait", "Kuwait City", 29.3759, 47.9774, "A kafala country and tenth on Walk Free's prevalence list.", "https://www.cfr.org/backgrounder/what-kafala-system", 1),
    P("govcan", "Government of Canada", "state", "Canada", "Ottawa", 45.4215, -75.6972, "Issues work permits that name a single employer under its Temporary Foreign Worker Program. The UN Special Rapporteur on contemporary forms of slavery called parts of the programme a breeding ground for contemporary forms of slavery. The government rejected the description.", "https://news.un.org/en/node/1140437"),
    P("libdcim", "Libya's Directorate for Combating Illegal Migration", "state", "Libya", "Tripoli", 32.8872, 13.1913, "The body that runs Libya's migrant detention centres. A UN mission found that crimes against humanity, including enslavement, were committed against migrants in centres under its control, and that it received support from the European Union and its member states.", "https://news.un.org/en/story/2023/03/1135052"),
    P("govjpn", "Government of Japan", "gov", "Japan", "Tokyo", 35.6762, 139.6503, "Japan imports 53.1 billion dollars of at-risk goods a year, the second largest amount in the G20 by Walk Free's count. It has not ratified the Protocol of 2014.", "https://www.walkfree.org/global-slavery-index/findings/importing-risk/", 1),
    P("govdeu", "Government of Germany", "gov", "Germany", "Berlin", 52.5200, 13.4050, "Germany imports 44 billion dollars of at-risk goods a year, the third largest amount in the G20 by Walk Free's count. It has ratified the Protocol of 2014.", "https://www.walkfree.org/global-slavery-index/findings/importing-risk/", 1),
    P("govind", "Government of India", "state", "India", "New Delhi", 28.6139, 77.2090, "Walk Free estimates that 11 million people in India are in modern slavery, the largest number in any country. India has not ratified the Protocol of 2014.", "https://www.walkfree.org/global-slavery-index/", 1),
    P("govchn", "Government of China", "state", "China", "Beijing", 39.9042, 116.4074, "Walk Free estimates that 5.8 million people in China are in modern slavery, the second largest number in any country. China has not ratified the Protocol of 2014. Its foreign ministry calls the allegation of forced labour in Xinjiang a lie.", "https://www.mfa.gov.cn/eng/xw/fyrbt/fyrbt/202405/t20240530_11349786.html", 1),
    P("xpcc", "Xinjiang Production and Construction Corps", "state", "China", "Urumqi", 43.7930, 87.6270, "A state body in Xinjiang that farms, builds and runs companies. It has been reported to grow about a third of China's cotton. The US Treasury placed sanctions on it in July 2020, and it has been on the American list of banned suppliers since the Xinjiang law took effect in June 2022.", "https://dhs.gov/uflpa-entity-list", 1),
    P("govtkm", "Government of Turkmenistan", "state", "Turkmenistan", "Ashgabat", 37.9601, 58.3261, "Monitors for the Cotton Campaign report that in the 2025 harvest the authorities made teachers, doctors, utility workers and conscripts pick cotton or pay for someone to pick in their place. The United States has barred all Turkmen cotton since 2018. The cotton reaches world markets mainly through mills in Turkey and Pakistan.", "https://www.cottoncampaign.org/turkmenistan", 1),
    P("barry", "Barry Callebaut", "firm", "Switzerland", "Zurich", 47.3769, 8.5417, "One of the two largest traders and processors of cocoa. The Cocoa Barometer puts the cocoa it used in its 2020/21 financial year at 988,000 tonnes, second to ofi. UNCTAD put its share of the world's cocoa grinding at 24 per cent in 2014, and found that four companies together ground more than 60 per cent.", "https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf", 1, "https://unctad.org/node/4924"),
    P("ofi", "ofi (Olam Food Ingredients)", "firm", "United Kingdom", "London", 51.5091, -0.1222, "The food ingredients group formed out of Olam in 2020, with its head office in London. The Cocoa Barometer puts the cocoa it used in 2021 at 1.02 million tonnes, the most of any trader or processor.", "https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf", 1),
    P("mars", "Mars", "firm", "United States", "McLean, Virginia", 38.9339, -77.1773, "One of the three chocolate makers that use the most cocoa: 365,000 tonnes in 2021 by the Cocoa Barometer's figures, behind Mondelez and Nestle. By UNCTAD's figures it had the largest share of world confectionery sales in 2013, at 9 per cent; Mondelez followed with 8 per cent and Nestle with 6.", "https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf", 1, "https://unctad.org/node/4924"),
    P("mondelez", "Mondelez International", "firm", "United States", "Chicago", 41.8781, -87.6298, "The chocolate maker that used the most cocoa in 2021: about 400,000 tonnes, by the estimate of the Cocoa Barometer's authors. By UNCTAD's figures it had 8 per cent of world confectionery sales in 2013, second to Mars.", "https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf", 1, "https://unctad.org/node/4924"),
    P("wcf", "World Cocoa Foundation", "firm", "United States", "Washington", 38.9007, -77.0437, "The association of the cocoa and chocolate industry. The industry's voluntary agreement of 2001 to end the worst child labour in cocoa missed its deadlines of 2005, 2008, 2010 and 2020.", "", 1),
    P("nestle", "Nestle USA", "firm", "United States", "Arlington, Virginia", 38.8951, -77.0709, "The American arm of the Swiss food company. Six Malians sued it over child slavery on cocoa farms that supplied it; the Supreme Court ended the case in 2021 without ruling on the facts. The company says it never engaged in the child labour alleged.", "https://law.justia.com/cases/federal/us/593/19-416/"),
    P("cargill", "Cargill", "firm", "United States", "Wayzata, Minnesota", 44.9697, -93.5066, "An American trader of farm goods and one of the largest buyers of cocoa. The Cocoa Barometer's authors estimate that it used 875,000 tonnes of cocoa in 2021, third among traders and processors. UNCTAD put its share of the world's cocoa grinding at 17 per cent in 2014, second to Barry Callebaut. It was sued together with Nestle USA; the Supreme Court ended the case in 2021.", "https://law.justia.com/cases/federal/us/593/19-416/", 1, "https://media.business-humanrights.org/media/documents/Cocoa-Barometer-2022.pdf"),
    P("sai", "Social Accountability International", "firm", "United States", "New York", 40.7506, -73.9935, "The body that owns the SA8000 workplace standard. The Ali Enterprises factory in Karachi was certified under it about three weeks before the fire that killed more than 250 workers.", "", 1),
    P("rina", "RINA", "firm", "Italy", "Genoa", 44.4056, 8.9463, "The Italian inspection firm that issued the SA8000 certificate to Ali Enterprises in 2012.", ""),
    P("tuv", "TUV Rheinland", "firm", "Germany", "Cologne", 50.9375, 6.9603, "The German inspection firm whose audit of a factory in Rana Plaza, some months before the building collapsed, described it as of good construction quality. The firm has said it was not asked to inspect the building's structure.", ""),
    P("walkfree", "Walk Free", "watch", "Australia", "Perth", -31.9523, 115.8613, "The research group that publishes the Global Slavery Index, the source of this map's country estimates and of the figures on at-risk imports. It is a partner in the world estimates with the ILO and the UN migration agency.", "https://www.walkfree.org/global-slavery-index/"),
    P("rightslab", "Rights Lab, University of Nottingham", "watch", "United Kingdom", "Nottingham", 52.9388, -1.1969, "The research centre that, with Monash University, compiled the database of every country's laws on slavery and found no criminal law against slavery in 94 countries.", "https://www.nottingham.ac.uk/news/antislavery-legislation-global-database"),
    P("ktc", "KnowTheChain", "watch", "United Kingdom", "London", 51.5246, -0.0840, "A benchmark run by the Business and Human Rights Centre, Verite and Humanity United. It scores the largest electronics, clothing and food companies on how they address forced labour among their suppliers. Its 2026 benchmark of food and drink companies gave an average of 15 out of 100, and its 2025 benchmark of 45 electronics companies an average of 20.", "https://business-humanrights.org/from-us/knowthechain"),
    P("hrw", "Human Rights Watch", "watch", "United States", "New York", 40.7484, -73.9857, "The research and campaign group whose 2022 report, based on interviews with auditors, explains why social audits fail to find labour abuses.", "https://www.hrw.org/node/383217"),
    P("aclu", "American Civil Liberties Union", "watch", "United States", "New York", 40.7061, -74.0087, "With the University of Chicago's human rights clinic, it published the 2022 study of prison labour in the United States.", "https://www.aclu.org/news/human-rights/captive-labor-exploitation-of-incarcerated-workers"),
    P("ccc", "Clean Clothes Campaign", "watch", "Netherlands", "Amsterdam", 52.3676, 4.9041, "A network of labour rights groups in the clothing industry. Its report on social auditing documents the certificates issued before the Ali Enterprises fire and the Rana Plaza collapse.", "https://cleanclothes.org/file-repository/figleaf-for-fashion-brief.pdf"),
    P("ipis", "IPIS", "watch", "Belgium", "Antwerp", 51.2194, 4.4025, "The International Peace Information Service, a research institute that sends teams to artisanal mines in DR Congo and the Central African Republic and records, site by site, whether children are working.", "https://ipisresearch.be/home/maps-data/maps-of-drc/"),
    P("epi", "Economic Policy Institute", "watch", "United States", "Washington", 38.9041, -77.0319, "A research group that tracks American state laws on child labour and counted 17 states that weakened them between 2021 and 2025.", "https://www.epi.org/publication/child-labor-laws-under-attack/"),
    P("norc", "NORC at the University of Chicago", "watch", "United States", "Chicago", 41.7886, -87.5987, "The research institute that surveyed cocoa-growing households in Ivory Coast and Ghana for the US Department of Labor and estimated 1.56 million children in child labour.", "https://dol.gov/agencies/ilab/child-labor-cocoa"),
    P("bbs", "Bangladesh Bureau of Statistics", "watch", "Bangladesh", "Dhaka", 23.7772, 90.3995, "The national statistics office. Its labour force survey measures what Bangladeshi workers pay to be recruited for jobs abroad.", "https://www.dhakatribune.com/bangladesh/427955/the-debt-trap-behind-bangladesh%E2%80%99s-migration-dream"),
]

GLOSS = {
    "forced labour": "Work that a person did not offer to do freely and that is taken from them under the threat of a penalty, such as violence, a debt, the loss of wages or deportation.",
    "modern slavery": "A general term for situations a person cannot refuse or leave because of threats, violence or deception. In the world estimates it means forced labour and forced marriage together.",
    "forced marriage": "A marriage that one or both partners did not freely agree to. The world estimates count the marriage of a child as forced.",
    "human trafficking": "Recruiting, moving or holding a person by force, fraud or deception in order to exploit them.",
    "trafficked": "Recruited, moved or held by force, fraud or deception in order to be exploited.",
    "child labour": "Work that harms a child or keeps the child out of school. It does not include light help at home or legal work by older teenagers.",
    "hazardous work": "Work likely to damage a child's health or safety, such as using sharp tools, carrying heavy loads or handling chemicals.",
    "ratify": "To accept a treaty formally, so that the country is bound by it.",
    "ratified": "Formally accepted by a country, which is then bound by it.",
    "ratifying": "Formally accepting a treaty, so that the country is bound by it.",
    "treaty": "A written agreement between governments.",
    "treaties": "Written agreements between governments.",
    "Protocol": "A treaty that adds to an earlier treaty.",
    "sponsor": "Under the kafala system, the employer to whom a migrant worker's visa and right to stay are tied.",
    "debt bondage": "Being made to work to pay off a debt, on terms that mean the debt is never cleared.",
    "informal employment": "Work without a contract that the law recognises and without social insurance.",
    "G20": "The group of the world's largest economies: 19 countries and the European Union.",
    "prevalence": "The share of a population affected, here the number of people in modern slavery in every thousand.",
    "social audit": "A visit to a factory or farm by an inspection firm, paid for by the buyer or the supplier, to check working conditions against a standard.",
    "injunction": "An order from a judge telling a person or company to do something or to stop doing it.",
    "crimes against humanity": "The most serious crimes in international law, such as murder, enslavement or torture, committed as part of a widespread attack on civilians.",
    "enslavement": "Exercising the powers of an owner over a person. It is a crime against humanity when done as part of a widespread attack on civilians.",
    "polysilicon": "A very pure form of silicon, the material solar panels and computer chips are made from.",
    "commission of inquiry": "A panel appointed to examine whether a government is breaking a treaty it has accepted.",
    "artisanal mines": "Mines dug by hand, without machinery, by people who are not employees of a mining company.",
    "institutionalised": "Built into how a country or organisation is run.",
    "conscripts": "People required by law to serve in the armed forces for a set time.",
    "humanitarian": "Meant to save lives and relieve suffering, such as food and medical aid.",
    "certificate": "A document from an inspection firm stating that a workplace meets a standard.",
    "interior ministry": "The government department in charge of police, borders and internal security.",
    "supply chains": "The sequence of companies that a product passes through, from raw material to shop.",
    "at-risk": "Coming from a country and an industry where forced labour has been documented.",
    "detained": "Held at the border by customs and not allowed into the country.",
    "tier": "One of the grades in the American report on trafficking: Tier 1 is the best and Tier 3 the worst.",
    "Tier 1": "The top grade in the American report on trafficking: the government meets the law's minimum standards.",
    "Tier 3": "The bottom grade in the American report on trafficking: the government does not meet the minimum standards and is not trying to.",
}

# Where each organisation is placed. Coordinates are OpenStreetMap's, fetched 25 December 2026.
# lev: "b" = the organisation's own building or office; "c" = the capital's centre point (governments);
#      "p" = city centre point because the organisation publishes only a postal box;
#      "u" = city centre point because the published street addresses disagree.
# al/au: where the street address was read, when it was not OpenStreetMap's own record.
SEATS = json.loads(r"""{
 "ilo": {
  "lat": 46.2292,
  "lng": 6.13438,
  "seat": "4 route des Morillons, Geneva",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/14363931",
  "al": "",
  "au": ""
 },
 "unodc": {
  "lat": 48.23505,
  "lng": 16.41779,
  "seat": "Vienna International Centre, Vienna",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/935157118",
  "al": "",
  "au": ""
 },
 "iom": {
  "lat": 46.23169,
  "lng": 6.13203,
  "seat": "17 route des Morillons, Geneva",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/133562015",
  "al": "",
  "au": ""
 },
 "ohchr": {
  "lat": 46.21489,
  "lng": 6.15106,
  "seat": "Palais Wilson, Geneva",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/82681867",
  "al": "",
  "au": ""
 },
 "statetip": {
  "lat": 38.8945,
  "lng": -77.04847,
  "seat": "State Department, 2201 C Street NW, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/relation/1029364",
  "al": "",
  "au": ""
 },
 "dolilab": {
  "lat": 38.89363,
  "lng": -77.01442,
  "seat": "Frances Perkins Building, 200 Constitution Avenue NW, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/48040792",
  "al": "",
  "au": ""
 },
 "cbp": {
  "lat": 38.89423,
  "lng": -77.03069,
  "seat": "Ronald Reagan Building, 1300 Pennsylvania Avenue NW, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/66418949",
  "al": "USA.gov",
  "au": "https://www.usa.gov/agencies/U-S-Customs-and-Border-Protection"
 },
 "ussc": {
  "lat": 38.89059,
  "lng": -77.00444,
  "seat": "1 First Street NE, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/relation/286501",
  "al": "",
  "au": ""
 },
 "ukho": {
  "lat": 51.49601,
  "lng": -0.12983,
  "seat": "2 Marsham Street, London",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/118720816",
  "al": "",
  "au": ""
 },
 "eucom": {
  "lat": 50.84362,
  "lng": 4.38254,
  "seat": "Berlaymont building, Brussels",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/117777680",
  "al": "",
  "au": ""
 },
 "govprk": {
  "lat": 39.01966,
  "lng": 125.75262,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/356443",
  "al": "",
  "au": ""
 },
 "goveri": {
  "lat": 15.33897,
  "lng": 38.93268,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/node/5621920820",
  "al": "",
  "au": ""
 },
 "govxj": {
  "lat": 43.79217,
  "lng": 87.62565,
  "seat": "Regional government compound, Tianshan District, Urumqi",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/1301269523",
  "al": "",
  "au": ""
 },
 "govsau": {
  "lat": 24.63892,
  "lng": 46.71601,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/node/315358390",
  "al": "",
  "au": ""
 },
 "govqat": {
  "lat": 25.28563,
  "lng": 51.52642,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/node/1676664890",
  "al": "",
  "au": ""
 },
 "govare": {
  "lat": 24.45384,
  "lng": 54.3774,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/4479763",
  "al": "",
  "au": ""
 },
 "govkwt": {
  "lat": 29.37965,
  "lng": 47.97342,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/node/544060405",
  "al": "",
  "au": ""
 },
 "govcan": {
  "lat": 45.42088,
  "lng": -75.69011,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/4136816",
  "al": "",
  "au": ""
 },
 "libdcim": {
  "lat": 32.89667,
  "lng": 13.17779,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/5466235",
  "al": "",
  "au": ""
 },
 "govjpn": {
  "lat": 35.67686,
  "lng": 139.76389,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/1543125",
  "al": "",
  "au": ""
 },
 "govdeu": {
  "lat": 52.51739,
  "lng": 13.39513,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/62422",
  "al": "",
  "au": ""
 },
 "govind": {
  "lat": 28.6139,
  "lng": 77.20901,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/21180662",
  "al": "",
  "au": ""
 },
 "govchn": {
  "lat": 39.90571,
  "lng": 116.3913,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/912940",
  "al": "",
  "au": ""
 },
 "xpcc": {
  "lat": 43.80015,
  "lng": 87.61006,
  "seat": "Guangming Road, Tianshan District, Urumqi",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/6364946636",
  "al": "",
  "au": ""
 },
 "govtkm": {
  "lat": 37.94046,
  "lng": 58.38235,
  "seat": "",
  "lev": "c",
  "osm": "https://www.openstreetmap.org/relation/7328329",
  "al": "",
  "au": ""
 },
 "barry": {
  "lat": 47.39351,
  "lng": 8.51052,
  "seat": "Hardturmstrasse 181, Zurich",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/2357038827",
  "al": "Barry Callebaut",
  "au": "https://www.barry-callebaut.com/about-us/media/media-contacts"
 },
 "mars": {
  "lat": 38.93733,
  "lng": -77.18223,
  "seat": "6885 Elm Street, McLean, Virginia",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/3584165133",
  "al": "MapQuest listing",
  "au": "https://phoenix.aws.mapquest.com/us/virginia/mars-incorporated-2757143"
 },
 "mondelez": {
  "lat": 41.88642,
  "lng": -87.65021,
  "seat": "905 West Fulton Market, Chicago",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/12075629331",
  "al": "",
  "au": ""
 },
 "ofi": {
  "lat": 51.50909,
  "lng": -0.1222,
  "seat": "The Adelphi, 1-11 John Adam Street, London",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/38325236",
  "al": "ofi",
  "au": "https://ofi.com/contact"
 },
 "wcf": {
  "lat": 38.90331,
  "lng": -77.03934,
  "seat": "1025 Connecticut Avenue NW, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/751881374",
  "al": "World Cocoa Foundation",
  "au": "https://worldcocoafoundation.org/contact"
 },
 "nestle": {
  "lat": 38.89652,
  "lng": -77.07188,
  "seat": "1812 North Moore Street, Arlington, Virginia",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/11074440884",
  "al": "",
  "au": ""
 },
 "cargill": {
  "lat": 44.95219,
  "lng": -93.47673,
  "seat": "15407 McGinty Road West, Wayzata, Minnesota",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/88313906",
  "al": "Minnesota state notice",
  "au": "https://mn.gov/deed/assets/warn-2025-cargill_tcm1045-710984.pdf"
 },
 "sai": {
  "lat": 40.75015,
  "lng": -73.98221,
  "seat": "9 East 37th Street, New York",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/265424356",
  "al": "Social Accountability International",
  "au": "https://sa-intl.org/about/contact/"
 },
 "rina": {
  "lat": 44.40009,
  "lng": 8.93654,
  "seat": "Via Corsica 12, Genoa",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/918049198",
  "al": "",
  "au": ""
 },
 "tuv": {
  "lat": 50.92368,
  "lng": 6.99366,
  "seat": "Am Grauen Stein, Cologne",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/23237968",
  "al": "TUV Rheinland",
  "au": "https://www.tuv.com/germany/de/rechtliche-hinweise/impressum/"
 },
 "walkfree": {
  "lat": -31.97569,
  "lng": 115.82192,
  "seat": "Minderoo Foundation office, Hackett Drive, Crawley, Perth",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/11917126956",
  "al": "",
  "au": ""
 },
 "rightslab": {
  "lat": 52.93725,
  "lng": -1.19734,
  "seat": "Highfield House, University Park, Nottingham",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/23303322",
  "al": "University of Nottingham",
  "au": "https://nottingham.ac.uk/research/beacons-of-excellence/rights-lab/contact/index.aspx"
 },
 "ktc": {
  "lat": 51.48593,
  "lng": -0.11652,
  "seat": "The Foundry, 17 Oval Way, London",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/4250845435",
  "al": "Charity Commission",
  "au": "https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/3996825/contact-information"
 },
 "hrw": {
  "lat": 40.75497,
  "lng": -73.98692,
  "seat": "1441 Broadway, New York",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/14331734801",
  "al": "Human Rights Watch",
  "au": "https://hrw.org/contact"
 },
 "aclu": {
  "lat": 40.70231,
  "lng": -74.01076,
  "seat": "125 Broad Street, New York",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/5455437321",
  "al": "",
  "au": ""
 },
 "ccc": {
  "lat": 52.37077,
  "lng": 4.88991,
  "seat": "Nieuwezijds Voorburgwal 292, Amsterdam",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/2722211202",
  "al": "Clean Clothes Campaign",
  "au": "https://cleanclothes.org/file-repository/changemakers-en-v1.pdf"
 },
 "ipis": {
  "lat": 51.22173,
  "lng": 4.41533,
  "seat": "Italiëlei 98A, Antwerp",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/494873973",
  "al": "IPIS",
  "au": "https://ipisresearch.be/?p=15048"
 },
 "epi": {
  "lat": 38.90169,
  "lng": -77.02916,
  "seat": "1225 Eye Street NW, Washington",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/48115379",
  "al": "Economic Policy Institute",
  "au": "https://www.epi.org/about/contact/"
 },
 "norc": {
  "lat": 41.7855,
  "lng": -87.59764,
  "seat": "1155 East 60th Street, Chicago",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/node/5790099277",
  "al": "",
  "au": ""
 },
 "bbs": {
  "lat": 23.78012,
  "lng": 90.37602,
  "seat": "Agargaon, Dhaka",
  "lev": "b",
  "osm": "https://www.openstreetmap.org/way/223065815",
  "al": "",
  "au": ""
 }
}""")
for _p in PLAYERS:
    _s = SEATS[_p["k"]]
    _p.update({"lat": _s["lat"], "lng": _s["lng"], "seat": _s["seat"], "lev": _s["lev"], "osm": _s["osm"], "al": _s["al"], "au": _s["au"]})

ABOUT = """
<p><b>Still in Business</b> is a story played on this map. It explains forced labour, trafficking and child labour as one system, from the top down: the treaties, the governments, the buyers, the recruiters and the person at the bottom. It is written for a reader who is new to the subject.</p>
<p>It has {parts} parts, {chapters} chapters and {slides} slides. Each chapter opens with a box that recaps the chapter before, sets the question and says how the slides answer it. Each slide has a note headed <i>On the map</i> saying what is drawn and why.</p>
<h3>What the Story Draws On</h3>
<ul>
<li><b>Published sources.</b> Every figure on a slide comes from the source linked at the foot of that slide. The main ones are the ILO, Walk Free and IOM Global Estimates of Modern Slavery (2022); the ILO's Profits and Poverty (2024); the ILO and UNICEF child labour estimates (2025); Walk Free's Global Slavery Index (2023); the US Department of Labor's List of Goods (2024); and reports of the UN human rights office.</li>
<li><b>This map's own layers.</b> Some slides switch on records the map already carries: the trafficking corridors, the mining sites, the brick kilns, the sea records and the customs orders. The note on each of those slides names the layer and its source.</li>
<li><b>Three country maps.</b> Walk Free's estimate of people in modern slavery per 1,000 ({n_prev} countries); the value of at-risk goods imported by each G20 country ({n_imp} countries); and the countries that have ratified the ILO's Protocol of 2014 ({n_p029} countries).</li>
<li><b>{players} organisations</b>, each at its seat, with a short description. {top} of them are marked as carrying the most weight.</li>
</ul>
<h3>How to Read It</h3>
<p>The world figures are estimates built from household surveys. Nobody has counted directly. Where a slide compares two figures from different sources or years, it says so, and the arithmetic is this map's own.</p>
<p>A dot on a slide is a record or a site, not proof about a particular workplace, unless the record says so. A country left unshaded on a data slide has no published figure in that source.</p>
<p>The list of bodies with the most weight is drawn from the sources linked on its slide. Governments are on it for the size of their imports, the number of people held, or a labour system the state runs. Companies are on it for their share of a market, which measures size and not responsibility; no source used here ranks companies by responsibility.</p>
<p>Figures counted from this map's own records, such as the number of mining sites, are counted again each time the story is opened, so they follow the records as these are refreshed.</p>
<h3>What Is Not Verified</h3>
<p><b>Where the organisations sit.</b> Each organisation's dot uses OpenStreetMap's coordinates, fetched on 25 December 2026, and its card links to the OpenStreetMap record used. {n_b} are placed on their own building or office. Where OpenStreetMap does not name the organisation at that building, the card also links the page the street address was read from. The {n_c} national governments, and Libya's migration directorate, are placed at the centre point of the capital, not at a particular ministry.</p><p><b>What is second-hand.</b> The 2025 world count of victims and convictions is the United States government's table in its 2026 report, built from what other governments tell it. The State Department's site would not open, so the two totals are taken from a published summary and were checked against a second news report that gives the same numbers; the forced-labour breakdown is still the 2024 one from the 2025 edition. The list of countries that have not ratified the 1930 convention, the United States among them, is taken from an encyclopedia page that follows the ILO's register, not from the register itself. The home page of the ILO is given from general knowledge.</p><p><b>The size of the cocoa and chocolate companies.</b> The tonnes of cocoa each company used in 2021 are from the Cocoa Barometer 2022, which drew on a questionnaire the companies answered and on public data; its figures for Cargill and Mondelez are its authors' estimates. The companies sell to one another, so the tonnages cannot be added up into shares of the world total. The market shares are UNCTAD's for 2013 and 2014. The Barometer's 2025 edition gives no tonnages by company, and commercial market reports put Barry Callebaut's share anywhere from 11 to 21 per cent depending on how each defines the market, so neither replaced these figures.</p>
<h3>Reading Aloud</h3>
<p><i>Read aloud</i>, on the bar at the bottom, reads each introduction and slide and moves on when it finishes. The voice comes from your own browser and device.</p>
"""
