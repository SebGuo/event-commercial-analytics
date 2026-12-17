"""Calendar-month eligibility and independent commercial diagnostics."""
from pathlib import Path
import datetime as dt
from collections import Counter,defaultdict
import csv
LIMITS={'Individual':(50000000,100000000),'KOL':(500000000,1000000000)}
def grade(k,x):
 vip,vvip=LIMITS[k]
 return 'VVIP' if x>vvip else 'VIP' if x>=vip else 'Standard'

def compute(db,items,end):
 db.executescript(Path('sql/impact.sql').read_text())
 result={q:[dict(r) for r in db.execute('select * from '+q)] for q in ['service','impact','crossover','overlaps']}
 # Calendar data is generated once per customer-day. Post-event rows take precedence.
 dates={e:date for _,date,e,*_ in items}
 observed=defaultdict(dict)
 for e,u,d,v,n in db.execute('select id,uid,d,vol,network from activity order by d'):
  observed[u][dates[e]+dt.timedelta(days=d)]=(v,n)
 valid={tuple(row) for row in db.execute('select distinct id,uid from facts where ok')}
 changes=Counter()
 ledger=[]
 for u,date,e,tier,ft,owner in items:
  if (e,u) not in valid:continue
  kind='KOL' if 'KOL' in tier else 'Individual'
  start=date.replace(day=1)
  prev=(start-dt.timedelta(days=1)).replace(day=1)
  stop=(start+dt.timedelta(days=32)).replace(day=1)
  def amount(a,b):
   return sum(observed[u][a+dt.timedelta(days=i)][int(kind=='KOL')] for i in range((b-a).days))
  x=amount(prev,start);y=amount(start,stop)
  before=grade(kind,x);after=grade(kind,y)
  changes[e,kind,before,after]+=1
  ledger.append([e,u,kind,prev,start,x,y,before,after])
 with open('results/monthly_audit.csv','w',newline='') as f:
  w=csv.writer(f);w.writerow(['id','uid','basis','prior_month','event_month','prior_volume','current_volume','prior_tier','current_tier']);w.writerows(ledger)
 result['migration']=[dict(id=e,basis=k,prior=a,current=b,n=n) for (e,k,a,b),n in changes.items()]
 return result
