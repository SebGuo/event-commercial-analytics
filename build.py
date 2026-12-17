"""Rebuild the public case with Python 3.10+ and SQLite."""
import sqlite3,csv,json,random,datetime as dt
from pathlib import Path
from collections import defaultdict
from itertools import accumulate
import os
os.chdir(Path(__file__).resolve().parent)
R=random.Random(2049)
D=dt.date.fromisoformat
end=D('2025-06-30')
markets='AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE UK'.split()
cities={'Barcelona':('ES','EN / ES / CA','Europe/Madrid',2),'Madrid':('ES','EN / ES','Europe/Madrid',2),'Paris':('FR','EN / FR','Europe/Paris',2),'London':('UK','EN','Europe/London',1),'Munich':('DE','EN / DE','Europe/Berlin',2),'Mallorca':('ES','EN','Europe/Madrid',2),'Dubai':('AE','EN','Asia/Dubai',2)}
events=[]; visits=[]; costs=[]; daily=[]; profile={}; pool=defaultdict(list); seen=defaultdict(set)
# date, city, title, type, RSVP, prospects, conversions, staff, guest nights
raw=[
('01-23','Barcelona','Afterwork I','Regional',120,50,19,3,0),
('02-15','Barcelona','Football watch party','Regional',160,70,26,4,0),
('02-27','Barcelona','Afterwork II','Regional',120,50,23,3,1),
('03-14','Barcelona','Private dinner · BCN','Private',80,0,0,6,2),
('03-22','Barcelona','Spring party','Regional',200,90,42,5,0),
('04-09','Paris','PBW side event','Conference',360,110,41,9,1),
('04-30','Dubai','TOKEN2049 side event','Conference',380,130,49,10,2),
('05-23','Mallorca','Private dinner · Mallorca','Private',80,0,0,6,2)]
for i,(day,city,name,kind,n,p,q,s,h) in enumerate(raw):
 events.append((f'E{i+1}',D('2025-'+day),city,name,kind,n,p,q,s,h))
for city in list(cities)[:5]:
 for i in range(181):
  date=D('2025-01-01')+dt.timedelta(days=i)
  if date>=D("2025-03-01") and date.weekday()==cities[city][-1]:
   events.append(('M%03d'%(len(events)-7),date,city,city+' · '+date.strftime('%d %b'),'Meetup',36,12,R.randint(3,6),1,0))
routing=random.Random(44)
from zoneinfo import ZoneInfo
promos=[('BTCUSDT','2025-01-24 00:00:00','2025-01-27 00:00:00'),
 ('ETHUSDT','2025-03-23 00:00:00','2025-03-25 00:00:00'),
 ('BTCUSDT','2025-05-01 00:00:00','2025-05-04 00:00:00'),
 ('ETHUSDT','2025-06-12 00:00:00','2025-06-16 00:00:00')]
def utc(date,city,hour):
 return dt.datetime.combine(date,dt.time(hour),ZoneInfo(cities[city][2])).astimezone(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
hosts={x[0]:x[2] for x in events}

calendar=[];skipped=[]
weather={(x['city'],x['day']):(float(x['low']),float(x['high'])) for x in csv.DictReader(open('data/weather.csv'))}
large={x[1].isocalendar().week for x in events if x[4] in ('Conference','Private')}
pilot=list(cities)[:5]
extra=random.Random(310)
delivery=[]; feedback=[]

sources='li web x tg wa email vipmail poster flyer kol bd ref booth app push organic walkin partner community ig'.split()
rates={'EUR':1,'GBP':1.19,'AED':.25,'USDT':.92}
items=[]; catalog=[]; ops=[]; offers=[]
for e,date,city,name,kind,n,p,q,s,h in sorted(events,key=lambda x:x[1]):
 m=kind=='Meetup'; country,lang,zone,_=cities[city]
 def midnight(d):return utc(date+dt.timedelta(days=d),city,0)
 hits=[pair for pair,start,stop in promos if start<midnight(1) and stop>midnight(-14)]
 week=date.isocalendar().week
 cap={3:2,4:3,5:4,6:5}.get(date.month,0)
 running=pilot[:cap]
 near=bool({week-1,week+1}&large)
 if near and m:
  running=sorted(running,key=lambda c:(pilot.index(c)-week)%cap)[:max(1,cap//2)]
 reason=''
 if m:
  if city not in pilot[:cap]:reason='Not launched'
  elif week in large:reason='Major event week'
  elif city not in running:reason='Travel rotation'
 if hits and not m:raise ValueError(f'{e} needs a new date')
 if reason or hits:
  skipped.append((e,str(date),city,' / '.join(hits),reason or 'Promotion'))
  continue
 calendar.extend((e,i,midnight(i),midnight(i+1)) for i in range(-14,31))
 b=R.randrange(500,1001,50) if m else 10000 if kind=='Regional' else 30000
 a=R.randint(28,32) if m else n*85//100
 catalog.append((e,str(date),city,country,name,kind,n,b,s,lang if m else 'EN',zone,0 if kind=='Regional' else h,utc(date,city,0),utc(date+dt.timedelta(days=1),city,0),*weather[city,str(date)]))
 cur={'UK':'GBP','AE':'AED'}.get(country,'EUR')
 def pay(label,eur,staff=0,units=1):
  if not eur:return
  amount=round(eur/rates[cur],2)
  rail='OTC' if eur>=5000 else 'USDT'
  usd=round(amount*rates[cur]/rates['USDT']*(1+R.uniform(-.003,.009)),2)
  costs.append((e,label,staff,units,cur,amount,rates[cur],rail,usd,rates['USDT']))
 actual=b*R.uniform(.89,1.065)
 food=10000 if kind=='Conference' else round(actual*.36)
 pay('Catering',food)
 hotel=0 if m or kind=='Regional' else h*8*260
 pay('Guest hotel',hotel,0,h*8)
 flight=0 if m or kind=='Regional' else 3200
 pay('Guest flights',flight)
 ride=0 if m else b*.035
 pay('Guest transfers',ride)
 ambassador=90 if m else 0
 pay('Local host',ambassador)
 rem=actual-food-hotel-flight-ride-ambassador
 delivery.append((e,'Ambassador' if m else 'Core team',extra.randint(0,2) if extra.random()<.25 else 0,extra.randint(0,2) if extra.random()<.22 else 0))

 pay('Venue',rem*.7);pay('Production',rem*.3)
 if not m and city!='Barcelona':
  nights=3 if city=='Dubai' else 2
  pay('Staff hotel',s*nights*R.randint(145,195),1,s*nights)
  pay('Per diem',100*s*(nights+1),1,s*(nights+1))
  pay('Team meal',s*48,1,s);pay('Local travel',s*55,1,s);pay('Staff flights',s*(550 if city=='Dubai' else 160),1,s)
 if not m:
  for j,(key,value) in enumerate([('Venue',rem*.7),('Production',rem*.3),('Food',food)]):
   offers.append((e,'V%02d'%((int(e[1:])*3+j)%15+1),key,round(value/.85,2),round(value,2)))
  days0=40 if kind=='Conference' else 20
  ops.append((e,days0,round(days0*.65),round(actual/0.8,2),round(actual,2)))
 used=set()
 for j in range(n):
  attended=j<a
  prospect=j<p
  tier='Prospect' if prospect else R.choice(['VIP','VVIP','VIP KOL','VVIP KOL'] if kind=='Private' else ['Standard']*13+['Dormant']*3+['VIP','VVIP','KOL','VIP KOL','VVIP KOL'])
  uid=e+'-'+str(j)
  choices=[u for u in (sum(pool.values(),[]) if kind=='Conference' and j%2 else pool[city]) if u not in used and (m or u not in seen['major'])]
  if attended and tier=='Standard' and choices and R.random()<.49:
   uid=R.choice(choices)
  owner,home=profile.setdefault(uid,(R.choice(['Direct','Direct','KOL','BD']),country if R.random()<.73 else R.choice(markets)))
  if attended:
   used.add(uid)
   if not m:seen['major'].add(uid)
   if not m and uid in sum(pool.values(),[]):
    for users in pool.values():
     if uid in users:users.remove(uid)
   if m and tier=='Standard' and uid not in pool[city]:pool[city].append(uid)
  if 'KOL' in tier:owner='KOL'
  src=R.choice(sources[:10] if prospect else sources)
  campaign=country if R.random()<.76 else R.choice(markets)
  reg=R.choice([0,0,1,1,2,3,5,7,12,21,30]) if j<q else None
  kyc=reg+R.randint(0,2) if reg!=None and R.random()<.87 else None
  dep=kyc+R.randint(0,3) if kyc!=None and R.random()<.8 else None
  ft=dep+R.randint(0,4) if dep!=None and R.random()<.8 else None
  status=R.choices(['Clear','VPN passed','Pending','Abuse confirmed','Failed recheck'],[88,8,2,1,1])[0]
  if m:
   src=routing.choice((['local-email']*6 if not prospect else [])+['tg','x','ig','li','wa','poster','kol','vip-ref','web','community'])
   campaign=country
  elif prospect:
   src=routing.choice(['poster','kol','vip-ref','tg','x','li','web','flyer','community'])
  elif kind=='Private':
   src=routing.choice(['vipmail','am','kol','vip-ref'])
  if prospect and src=='kol':owner='KOL'
  routing.random()  # preserve channel draws across releases
  region=city if src=='local-email' else ''
  limit=(end-date).days
  reg,kyc,dep,ft=[x if x is not None and x<=limit else None for x in (reg,kyc,dep,ft)]
  visits.append((e,uid,home,tier,owner,campaign.lower()+'-'+src,attended*1,status,reg,kyc,dep,ft,region))
  if attended:
   score=extra.randint(4,10) if extra.random()<.55 else None
   contacted=int(extra.random()<(.9 if 'VIP' in tier else .5))
   feedback.append((e,uid,score,contacted))
  if attended:items.append((uid,date,e,tier,ft,owner))
# Each customer-day belongs to the most recent check-in, even when review is pending.
days=set()
for uid,date,e,tier,ft,owner in reversed(items):
 base={'Prospect':100000,'Standard':95000,'Dormant':65000,'VIP':6300000,'VVIP':14800000,'KOL':2800000,'VIP KOL':46500000,'VVIP KOL':92000000}[tier]*R.uniform(.6,1.4)
 network=base if 'KOL' in tier else 0
 base=R.uniform(70000,180000) if network else base
 for d in range(-date.day-31,31):
  t=date+dt.timedelta(days=d)
  if t>end or ((uid,t) in days and d>=0):continue
  if d>=0:days.add((uid,t))
  prob=.32 if tier!='Dormant' else .04
  if tier=='Prospect':prob=.22 if ft!=None and d>=ft else 0
  elif d>=0:prob+=.12 if d<8 else .04
  vol=int(base*R.uniform(.55,1.45)) if (R.random()<prob or d==ft) else 0
  control=int(base*R.uniform(.55,1.45)) if R.random()<.32 else 0
  daily.append((e,uid,d,vol,control if tier not in ('Prospect','Dormant') else None,int(network*R.uniform(.04,.77))))
db=sqlite3.connect(':memory:');db.row_factory=sqlite3.Row
def table(name,cols,rows,save=True):
 db.execute(f'create table {name} ({cols})')
 db.executemany(f'insert into {name} values ({",".join("?"*len(rows[0]))})',rows)
 if save:
  with open('data/'+name+'.csv','w',newline='') as f:
   w=csv.writer(f);w.writerow(cols.split(','));w.writerows(rows)
table('calendar','id,d,beg,finish',calendar,False)
table('skipped','id,day,city,pair,reason',skipped)
table('delivery','id,host,plan_delay,vendor_delay',delivery)
table('feedback','id,uid,score,contacted',feedback)
table('offers','id,vendor,category,quote,contract',offers)

table('events','id,day,city,country,name,kind,rsvp,budget,staff,lang,zone,nights,utc_start,utc_end,low,high',catalog)
table('guests','id,uid,home,tier,owner,tag,attended,status,reg,kyc,dep,first_raw_day,region',visits)

table('promotions','pair,start,stop',promos)
def split_fills():
 rng=random.Random(89)
 dates={x[0]:x[1] for x in events}
 for e,u,d,v,c,n in daily:
  date=dates[e]+dt.timedelta(days=d)
  ratio=1 if rng.random()<.58 else rng.uniform(.25,.8)
  first=[int(x*ratio) if x is not None else None for x in (v,c,n)]
  pair=rng.choice(['BTCUSDT','ETHUSDT','SOLUSDT'])
  yield (e,u,d,utc(date,hosts[e],17 if d else 21),pair,*first)
  if ratio<1 and (v or c or n):
   other=rng.choice([x for x in ['BTCUSDT','ETHUSDT','SOLUSDT'] if x!=pair])
   yield (e,u,d,utc(date,hosts[e],22),other,*[x-y if x is not None else None for x,y in zip((v,c,n),first)])
table('fills','id,uid,d,ts,pair,vol,control,network',list(split_fills()),False)
db.executescript(Path('sql/fees.sql').read_text())
# Replay identical account-days in earlier baselines when guests attend again.
db.executescript('''
CREATE TEMP TABLE single_day AS
SELECT a.rowid rid,uid,date(day,printf('%+d days',d)) cal,
 first_value(a.rowid) over(partition by uid,date(day,printf('%+d days',d))
 order by (d>=0) desc, abs(d),id) source
FROM activity a JOIN events USING(id);
CREATE TEMP TABLE replacements AS SELECT rid,vol,control,network,excluded,excluded_book,gross
FROM single_day JOIN activity a ON a.rowid=source WHERE rid!=source;
CREATE UNIQUE INDEX rep_key ON replacements(rid);
UPDATE activity SET (vol,control,network,excluded,excluded_book,gross)=
 (SELECT vol,control,network,excluded,excluded_book,gross FROM replacements WHERE rid=activity.rowid)
 WHERE rowid IN (SELECT rid FROM replacements);
''')
assert not db.execute('select count(*) from schedule where clash or prior').fetchone()[0], 'Review event-day promotion overlap'
assert not db.execute('select count(*) from activity where gross!=vol+excluded').fetchone()[0]
# Redeemed reward only. Deduct once as spend, never again from fees.
for e,n in db.execute("select id,count(distinct uid) from activity join guests using(id,uid) where tier='Prospect' and status in ('Clear','VPN passed') and d>=0 and vol>0 group by id"):
 amount=n*5
 costs.append((e,'Redeemed credits',0,n,'EUR',amount,1,'USDT',round(amount/.92,2),.92))
final_ops=[]
for e,before,after,_,_ in ops:
 current=round(sum(round(x[8]*x[9],2) for x in costs if x[0]==e and not x[2]),2)
 final_ops.append((e,before,after,round(current/.8,2),current))
table('ops','id,prior_days,current_days,comparable_cost,current_cost',final_ops)
table('ledger','id,item,travel,units,currency,amount,fx,rail,usdt,eur_rate',costs)
db.executescript(Path('sql/review.sql').read_text())
from extensions import compute
extra_views=compute(db,items,end)

with open('results/first_paid.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','uid','first_observed_raw_day','first_paid_day'])
 w.writerows(db.execute("select id,uid,min(case when gross>0 then d end),ft from facts where tier='Prospect' and ok and d>=0 group by id,uid"))
for city in pilot:
 highs=[high for (c,d),(low,high) in weather.items() if c==city and '2025-03-01'<=d<='2025-06-30']
 extra_views.setdefault('climate',[]).append(dict(city=city,days=len(highs),score=round(10*sum(16<=x<=27 for x in highs)/len(highs),1)))
out={**extra_views,'ops':[dict(x) for x in db.execute('select ops.*,sum(quote) quoted,sum(contract) contracted from ops join offers using(id) group by id')]}
for name,cols in [('channels',"substr(tag,instr(tag,'-')+1) channel"),('segments','tier'),('markets','home')]:
 out[name]=[dict(r) for r in db.execute(f'''select id,{cols},count(*) rsvp,sum(attended) a,sum(tier='Prospect') p,count(reg) q,sum(attended and status in ('Clear','VPN passed')) ok,sum(attended and owner='Direct') direct from guests group by 1,2''')]
for name in ['summary','review','bridge','spending','sponsorship','pricing','schedule','promotions','skipped']:
 rows=[dict(x) for x in db.execute('select * from '+name)]
 with open('results/'+name+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 out[name]=rows
for name in ['channels','markets','segments','ops',*extra_views]:
 with open('results/'+name+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=out[name][0]);w.writeheader();w.writerows(out[name])
Path('index.html').write_text(Path('template.html').read_text().replace('/*DATA*/',json.dumps(out,separators=(',',':'))))
