import csv,datetime as dt
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f))
E=read('results/summary');G=read('data/guests');A=read('results/review')
F=[x for x in E if x['kind']!='Meetup']
assert len(F)==8 and len(E)+len(read("results/skipped"))==93
assert [sum(int(x[k]) for x in F) for k in ('rsvp','a','p','q','budget')]==[1500,1275,500,200,160000]
assert len(set((x['id'],x['uid']) for x in G))==len(G)
assert len({x['vendor'] for x in read('data/offers')})==15
for x in E:
 if x['kind']=='Meetup':assert dt.date.fromisoformat(x['day']).weekday()==(1 if x['city']=='London' else 2)
 rows=[r for r in A if r['id']==x['id']]
 assert [int(r['k']) for r in rows]==[k for k in (0,1,3,7,21,30) if k<=int(x['age'])]
 assert abs(sum(float(y['paid']) for y in read('results/spending') if y['id']==x['id'])-float(x['total']))<.01
 for r in rows:
  assert int(r['prospects'])>=int(r['signup'])>=int(r['verified'])>=int(r['funded'])>=int(r['firsts'])
  assert int(r['repeats'])<=int(r['activated'])
  assert int(r['active'])<=int(r['observed'])
for r in read('data/ledger'):
 if r['item']=='Staff hotel':assert float(r['amount'])*float(r['fx'])<=200*int(r['units'])+.01
assert all(int(x['converted'])<=int(x['people']) for x in read('results/bridge'))
print('Reconciliation passed.',len(A),'event checkpoints')
print('Formal, including staff:',sum(float(x['total']) for x in F))
assert len(read('results/sponsorship'))==32
P=read('results/pricing')

assert any(int(x['excluded'])>0 and int(x['mixed'])>0 for x in P)
assert len(P)==len(A)
for x in P:
 assert int(x['raw'])==int(x['excluded'])+int(x['volume'])
 assert abs(float(x['retained'])+float(x['payout'])-int(x['volume'])*.0004*.92)<.011
 y=next(y for y in A if (y['id'],y['k'])==(x['id'],x['k']))
 assert x['retained']==y['fees'] and int(x['paid_first'])==int(y['firsts'])
assert all(int(x['clash'])==int(x['prior'])==0 for x in read('results/schedule'))
assert all(x['tier']!='Prospect' and x['region'] for x in G if x['tag'].endswith('-local-email'))
import sqlite3
db=sqlite3.connect(':memory:')
db.executescript('''create table promotions(pair,start,stop);
insert into promotions values ('A','10','12'),('A','11','12');
create table fills(id,uid,d,ts,pair,vol,control,network);
insert into fills values (1,1,1,'09','A',1,1,1),(1,1,1,'10','A',2,2,2),
(1,1,1,'11','A',4,4,4),(1,1,1,'11','B',8,8,8),(1,1,1,'12','A',16,16,16),
(1,2,1,'10','A',32,32,32);''')
db.executescript(Path('sql/fees.sql').read_text())
assert db.execute('select vol,control,network,excluded from activity order by uid').fetchall()==[(25,25,25,6),(0,0,0,32)]
print('Pair, timing, overlap, mixed and fully waived cases passed')
import zoneinfo
slots=read('results/skipped')
assert len(slots)+len(E)==93
for e in E+slots:
 zone=zoneinfo.ZoneInfo(next(r['zone'] for r in E if r['city']==e['city']))
 t=dt.datetime.fromisoformat(e['day']).replace(tzinfo=zone)
 def boundary(d):return (t+dt.timedelta(days=d)).astimezone(dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
 assert any(p['start']<boundary(1) and p['stop']>boundary(-14) for p in read('data/promotions'))==bool(e.get("pair"))
for r in read('results/first_paid'):
 if r['first_paid_day']:assert int(r['first_paid_day'])>=int(r['first_observed_raw_day'])
for x in A:
 assert int(x['firsts'])==sum(r['id']==x['id'] and bool(r['first_paid_day']) and int(r['first_paid_day'])<=int(x['k']) for r in read('results/first_paid'))
print('Schedule and paid activation passed')
from extensions import grade,LIMITS
for k,(a,b) in LIMITS.items():
 assert [grade(k,n) for n in (a-1,a,b,b+1)]==['Standard','VIP','VIP','VVIP']
large={dt.date.fromisoformat(x['day']).isocalendar().week for x in F if x['kind'] in ('Private','Conference')}
from collections import Counter
weeks=Counter()
for x in E:
 if x['kind']!='Meetup':continue
 date=dt.date.fromisoformat(x['day']);week=date.isocalendar().week
 assert date.month>=3 and week not in large
 weeks[week]+=1
 if {week-1,week+1}&large:assert weeks[week]<=max(1,(date.month-1)//2)
assert len({(x['city'],x['day']) for x in E+slots if x['id'].startswith('M')})==85
for x in read('results/impact'):
 r=next(y for y in A if x['id']==y['id'] and y['k']=='30')
 assert abs(float(x['personal'])-float(r['delta']))<.011
 assert abs(float(x['combined'])-float(x['personal'])-float(x['partner']))<.011
for x in E:
 key=x['id']
 assert int(x['eligible'])==sum(int(y['n']) for y in read('results/migration') if y['id']==key)
 assert int(x['a'])==sum(y['id']==key for y in read('data/feedback'))
 assert float(x['low'])<=float(x['high'])
 assert sum(int(y['units']) for y in read('data/ledger') if y['item']=='Redeemed credits' and y['id']==key)==sum(y['id']==key and bool(y['first_paid_day']) for y in read('results/first_paid'))
for x in read('results/monthly_audit'):
 for t in ['current','prior']:assert grade(x['basis'],int(x[t+'_volume']))==x[t+'_tier']
assert all(x['days']=='122' for x in read('results/climate'))
print('Pilot calendar, incremental impact, monthly tiers, surveys, rewards and weather passed')
