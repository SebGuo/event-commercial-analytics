CREATE VIEW spending AS
 SELECT id,item,travel,units,currency,amount,fx,rail,usdt,
 round(amount*fx,2) approved,round(usdt*eur_rate,2) paid
 FROM ledger;
CREATE VIEW summary AS
 WITH bills AS (
 SELECT id,sum(approved) approved,sum(paid) total,sum(paid*travel) travel,
 sum(CASE WHEN item LIKE 'Guest%' THEN paid ELSE 0 END) hospitality
 FROM spending GROUP BY id),
 audience AS (
 SELECT id,sum(attended) a,sum(tier='Prospect') p,count(reg) q,
 sum(attended AND status IN ('Clear','VPN passed')) eligible
 FROM guests GROUP BY id)
 SELECT *,cast(julianday('2025-06-30')-julianday(day) as integer) age
 FROM events JOIN bills USING(id) JOIN audience USING(id);
CREATE TABLE facts AS
 SELECT g.*,min(CASE WHEN tier='Prospect' AND d>=0 AND vol>0 THEN d END)
 OVER(PARTITION BY id,uid) ft,age,d,vol,control,network,gross,excluded,excluded_book,0.92*CASE owner WHEN 'Direct' THEN 0.0004 ELSE 0.00016 END rate,
 status IN ('Clear','VPN passed') ok,
 count(*) filter(where d=30) over(partition by id,uid) full_window
 FROM guests g JOIN summary USING(id) JOIN activity USING(id,uid) WHERE d>=-30;
CREATE VIEW review AS
 WITH checkpoints(k) AS (VALUES(0),(1),(3),(7),(21),(30))
 SELECT id,k,
 sum(d=0 AND ok AND tier='Prospect') prospects,
 sum(d=0 AND ok AND coalesce(reg<=k,0)) signup,
 sum(d=0 AND ok AND coalesce(kyc<=k,0)) verified,
 sum(d=0 AND ok AND coalesce(dep<=k,0)) funded,
 sum(d=0 AND ok AND coalesce(ft<=k,0)) firsts,
 sum(d=k AND ok) observed,sum(d=k AND ok AND vol>0) active,
 sum(d=k AND ok AND coalesce(ft<k,0) AND vol>0) repeats,
 sum(d=k AND ok AND coalesce(ft<k,0)) activated,
 sum(d=k AND ok AND tier='Dormant' AND vol>0) revived,
 round(sum(CASE WHEN d between 0 and k AND ok THEN vol*rate ELSE 0 END),2) fees,
 round(sum(CASE WHEN d between 0 and k AND ok AND tier LIKE '%KOL' THEN network*0.00016*0.92 ELSE 0 END),2) network,
 round(sum(CASE WHEN d between 0 and k AND ok AND tier IN ('VIP','VVIP') THEN vol*rate ELSE 0 END),2) vip,
 round(sum(CASE WHEN d between 0 and k AND ok AND tier LIKE 'VVIP%' THEN vol*rate ELSE 0 END),2) topfees,
 round(sum(CASE WHEN k=30 AND ok AND full_window AND control IS NOT NULL AND (d BETWEEN 1 AND 30 OR d BETWEEN -30 AND -15)
 THEN (vol-control)*rate*CASE WHEN d>0 THEN 1 ELSE -1.875 END ELSE 0 END),2) delta
 FROM facts CROSS JOIN checkpoints WHERE d<=k AND k<=age GROUP BY id,k;
CREATE VIEW bridge AS
 WITH firsts AS (SELECT uid,min(day) start,e.city FROM guests JOIN events e USING(id)
 WHERE attended AND kind='Meetup' AND status IN ('Clear','VPN passed') GROUP BY uid),
 follow AS (SELECT f.uid,f.city,f.start,min(CASE WHEN kind IN ('Conference','Private') AND day>start THEN day END) next,
 sum(kind='Meetup' AND day>start)>0 repeat FROM firsts f JOIN guests USING(uid) JOIN events USING(id)
 WHERE attended AND status IN ('Clear','VPN passed') GROUP BY f.uid),
 windows(k) AS (VALUES(30),(60),(90))
 SELECT city,k,count(*) people,sum(repeat) repeats,
 sum(coalesce(julianday(next)-julianday(start)<=k,0)) converted
 FROM follow CROSS JOIN windows WHERE julianday('2025-06-30')-julianday(start)>=k GROUP BY city,k;
CREATE VIEW sponsorship AS
 WITH candidates AS (
 SELECT id,uid,tier,ok,rate,
 sum(CASE WHEN d BETWEEN -30 AND -15 THEN vol ELSE 0 END)/16.0 baseline,
 sum(CASE WHEN d BETWEEN -14 AND -1 THEN vol ELSE 0 END) recent,
 sum(CASE WHEN d BETWEEN -14 AND -1 THEN network ELSE 0 END) book,
 sum(CASE WHEN d BETWEEN 1 AND 30 THEN vol ELSE 0 END)/30.0 post
 FROM facts WHERE tier IN ('VIP','VVIP','VIP KOL','VVIP KOL') AND id IN
 (SELECT id FROM summary WHERE kind IN ('Private','Conference'))
 GROUP BY id,uid),
 ranked AS (
 SELECT *,row_number() OVER(PARTITION BY id ORDER BY tier LIKE 'VVIP%' DESC,
 CASE WHEN tier LIKE '%KOL' THEN book/500000000.0 ELSE recent/50000000.0 END DESC,uid) priority
 FROM candidates WHERE ok)
 SELECT id,uid,tier,priority,recent,book,round(baseline) pre_daily,round(post) post_daily,
 round(rate*30*(post-baseline),2) change_eur
 FROM ranked WHERE priority<=8;


CREATE VIEW pricing AS
WITH checkpoints(k) AS (VALUES(0),(1),(3),(7),(21),(30)),
guests_at_k AS (
 SELECT id,uid,k,owner,rate,tier,sum(vol) paid,sum(excluded) waived,
 sum(excluded_book) book,sum(gross) raw
 FROM facts CROSS JOIN checkpoints WHERE ok AND k<=age AND d BETWEEN 0 AND k
 GROUP BY id,uid,k)
SELECT id,k,sum(raw) raw,sum(paid) volume,sum(waived) excluded,sum(book) excluded_book,
 sum(waived>0) participants,sum(waived>0 and paid>0) mixed,
 sum(tier='Prospect' AND paid>0) paid_first,
 round(sum(paid*rate),2) retained,
 round(sum(CASE WHEN owner IN ('KOL','BD') THEN paid*.00024*.92 ELSE 0 END),2) payout
 FROM guests_at_k GROUP BY id,k;
