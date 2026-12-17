-- Campaign times use UTC. An exclusive end prevents boundary duplication.
CREATE VIEW classified AS
SELECT f.*, EXISTS(SELECT 1 FROM promotions p WHERE p.pair=f.pair
 AND f.ts>=p.start AND f.ts<p.stop) waived FROM fills f;
CREATE TABLE activity AS
SELECT id,uid,d,sum(vol*(1-waived)) vol,sum(control*(1-waived)) control,
 sum(network*(1-waived)) network,sum(vol*waived) excluded,
 sum(network*waived) excluded_book,sum(vol) gross
FROM classified GROUP BY id,uid,d;
CREATE VIEW schedule AS
WITH flags AS (SELECT id,d,exists(SELECT 1 FROM promotions p
 WHERE p.start<finish AND p.stop>beg) hit FROM calendar)
SELECT id,sum(hit*(d<0)) prior,max(hit*(d=0)) clash,
sum(hit*(d BETWEEN 1 AND 7)) week,sum(hit*(d>0)) follow FROM flags GROUP BY id;
