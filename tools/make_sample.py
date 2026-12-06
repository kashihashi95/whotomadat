"""Writes data/events.json with invented sample stories. Replace with real data later."""
import json, datetime, pathlib
D0 = datetime.date(2026, 10, 20)
lines = [
 {"id":"lunar","name":"Lunar lander mission","color":"#7a4ad8","status":"ongoing"},
 {"id":"chip","name":"Chip export talks","color":"#1d6fd6","status":"ongoing"},
 {"id":"harbor","name":"Harbor flood response","color":"#e0352b","status":"ongoing"},
 {"id":"strike","name":"City transit strike","color":"#ef8400","status":"ended"},
 {"id":"reef","name":"Reef restoration","color":"#11926a","status":"ongoing"}]
ev = [
 (2,['lunar'],'Lander shipped to launch site','The lander leaves the factory by road convoy, two weeks ahead of plan.'),
 (10,['lunar'],'Fuel test passes','A full-duration engine burn finishes clean on the second try.'),
 (19,['lunar','chip'],'Launch delayed by export rules','New licence checks hold up a guidance chip, pushing the launch back.'),
 (31,['lunar'],'New launch window set','Mission team picks a January window and a backup date.'),
 (43,['lunar'],'Rover cameras calibrated','First test images from the rover cameras are released.'),
 (1,['chip'],'First round of talks','Trade ministers meet for two days with no joint statement.'),
 (8,['chip'],'Draft tariff list leaks','A leaked list names 40 product codes that could face new tariffs.'),
 (26,['chip','harbor'],'Port closes to cargo','Flood damage shuts the container port, stranding chip shipments.'),
 (38,['chip'],'Tentative deal reached','Negotiators agree a framework; details due in the new year.'),
 (5,['harbor'],'Storm surge warning','Forecasters warn of a once-in-30-years surge along the bay.'),
 (12,['harbor'],'Seawall breach downtown','Water tops the old seawall; three districts flood overnight.'),
 (20,['harbor'],'Evacuations lifted','Residents return to most streets as pumps clear the water.'),
 (33,['harbor','strike'],'Strike pauses for relief work','Drivers return for a week to run free shuttles for flood victims.'),
 (44,['harbor'],'Rebuild fund approved','Council passes a multi-year fund to rebuild the seawall.'),
 (3,['strike'],'Drivers vote to strike','Bus and tram drivers back action over pay and shift length.'),
 (9,['strike'],'Night service halted','All routes after 10 pm stop for the first time in a decade.'),
 (17,['strike'],'Talks collapse','Mediators walk out after an all-night session.'),
 (40,['strike'],'Fare freeze offered','The city adds a fare freeze to its pay offer.'),
 (46,['strike'],'Service resumes','Members accept the deal; full service returns Monday.'),
 (4,['reef'],'Coral nursery planted','Divers plant 2,000 coral fragments on underwater frames.'),
 (15,['reef'],'Heat spike warning','Water temperatures run 2 degrees above normal for a week.'),
 (24,['reef'],'Volunteer dive weekend','Over 300 volunteers clean frames and log survival rates.'),
 (35,['reef'],'First regrowth counted','Survey finds most fragments survived the heat spike.'),
 (45,['reef'],'Funding renewed','The project wins three more years of funding.')]
OUT = [('Bayline Herald','Local'),('Metro Wire','Wire'),('The Civic Ledger','Politics'),('Northcoast Public Radio','Radio'),('Signal Post','National'),('Open Data Desk','Data'),('Harbor Times','Local')]
STOPS = [
 ('6:10 AM','First reports','Early wire alerts and posts from people on the ground. Details still unconfirmed.',['Breaking: {T}','What we know so far','Live updates as it happens','Photos and video from the scene']),
 ('9:45 AM','Officially confirmed','An official statement confirms the main facts.',['Officials confirm: {t}','Read the full statement','{T}, officials say','Spokesperson takes questions']),
 ('1:20 PM','Reaction','Responses from people affected and from officials on all sides.',['People affected react','Opinion: what this means for us','Experts weigh in','How it played out online']),
 ('5:00 PM','Explainer','Background on how the story got here and why this step matters.',['Explained: how we got here','Timeline of the story so far','Four charts that explain it','Who the key players are']),
 ('Next day','What happens next','Dates, votes or deadlines to watch on this story.',['What happens next','Dates to watch this month','Analysis: three ways this could go','Our reporters answer your questions'])]
events = []
for i,(d,ls,t,s) in enumerate(ev):
    lc = t[0].lower()+t[1:]
    branch = []
    for k,(time,bt,bs,hls) in enumerate(STOPS):
        n = 2 + (i+k) % 3
        srcs = [{"outlet":OUT[(i*3+k*2+j)%len(OUT)][0],"type":OUT[(i*3+k*2+j)%len(OUT)][1],
                 "title":h.replace('{T}',t).replace('{t}',lc),"url":"#","minutes":3+(i+k+j)%6} for j,h in enumerate(hls[:n])]
        branch.append({"time":time,"title":bt,"summary":bs,"sources":srcs})
    events.append({"id":f"e{i+1:03d}","date":(D0+datetime.timedelta(days=d)).isoformat(),"lines":ls,"title":t,"summary":s,"branch":branch})
out = {"asOf":(D0+datetime.timedelta(days=46)).isoformat(),"sample":True,"lines":lines,"events":events}
p = pathlib.Path(__file__).resolve().parent.parent/'data'/'events.json'
p.write_text(json.dumps(out,indent=1,ensure_ascii=False)+'\n')
print('wrote',p,len(events),'events')
