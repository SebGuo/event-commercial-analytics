-- Each partner has a disjoint book of customers outside the guest ledger.
-- A comparison book is held at the pre-period daily mean with a 2% market drift.
CREATE VIEW impact_base AS
 SELECT id,uid,
 sum(CASE WHEN d<=-15 THEN -1.875*(vol-control)*rate WHEN d>0 THEN (vol-control)*rate ELSE 0 END) personal,
 sum(CASE WHEN d<=-15 THEN -1.875*1.02*network WHEN d>0 THEN network ELSE 0 END)*0.00016*.92 partner,
 sum(CASE WHEN d>0 THEN vol*rate+network*.00016*.92 ELSE 0 END) exposure,
 max(tier LIKE '%KOL') kol
 FROM facts WHERE ok AND full_window AND control IS NOT NULL GROUP BY id,uid;
CREATE VIEW impact AS
 WITH ranked AS (SELECT *,row_number() over(partition by id order by exposure desc,uid) pos,
 count(*) over(partition by id) n FROM impact_base)
 SELECT id,count(*) sample,sum(kol) partners,round(sum(personal),2) personal,round(sum(partner),2) partner,
 round(sum(personal+partner),2) combined,
 round(sum(CASE WHEN (pos-1)*100>=n THEN personal+partner ELSE 0 END),2) trim1,
 round(sum(CASE WHEN (pos-1)*100>=5*n THEN personal+partner ELSE 0 END),2) trim5
 FROM ranked GROUP BY id;
CREATE VIEW service AS
 SELECT id,host,plan_delay,vendor_delay,count(score) responses,
 sum(score>=9) promoters,sum(score<=6) detractors,sum(contacted) calls
 FROM delivery JOIN feedback USING(id) GROUP BY id;
CREATE VIEW crossover AS
 WITH started AS (SELECT id,uid,min(d) first_free FROM facts WHERE d>=0 AND excluded>0 AND ok GROUP BY id,uid),
 outcomes AS (SELECT id,uid,first_free,min(CASE WHEN vol>0 THEN d END) first_paid,max(d) last
 FROM facts JOIN started USING(id,uid) GROUP BY id,uid)
 SELECT id,count(*) base,sum(coalesce(first_paid>first_free,0)) converted FROM outcomes
 WHERE last=30 AND (first_paid IS NULL OR first_paid>first_free) GROUP BY id;
CREATE VIEW overlaps AS
 WITH a AS (SELECT id,uid FROM guests WHERE attended=1)
 SELECT x.id,y.id other,count(*) common FROM a x JOIN a y USING(uid) WHERE x.id<y.id GROUP BY x.id,y.id;
