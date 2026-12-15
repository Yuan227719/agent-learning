-- 纯教学数据。每行是一次有效的器件测试。visible_from 是可见快照序号，seq 是业务确认的测试顺序。
-- 假设测序唯一、初测齐全、两批快照均已验收，且每个产品在每个环节的器件归属稳定。
CREATE TABLE tests (
 event_id TEXT PRIMARY KEY, product TEXT, lot TEXT, stage TEXT, unit TEXT,
 seq INTEGER, result TEXT CHECK(result IN ('PASS','FAIL')), visible_from INTEGER,
 UNIQUE(product,lot,stage,unit,seq)
);
INSERT INTO tests VALUES
 ('e01','UFS','L01','S1','A',1,'PASS',1),
 ('e02','UFS','L01','S1','B',1,'PASS',1),
 ('e03','UFS','L01','S1','C',1,'PASS',1),
 ('e04','UFS','L01','S1','D',1,'PASS',1),
 ('e05','UFS','L01','S1','E',1,'PASS',1),
 ('e06','UFS','L01','S1','F',1,'PASS',1),
 ('e07','UFS','L01','S1','G',1,'PASS',1),
 ('e08','UFS','L01','S1','H',1,'PASS',1),
 ('e09','UFS','L01','S1','I',1,'FAIL',1),
 ('e10','UFS','L01','S1','J',1,'FAIL',1),
 ('e11','UFS','L01','S1','I',2,'PASS',2),
 ('e12','UFS','L01','S1','J',2,'FAIL',2),
 -- 同名批次或相同器件代号，故意跨产品、跨环节
 ('e13','eMMC','L01','S1','A',1,'FAIL',1),
 ('e14','UFS','L01','S2','A',1,'FAIL',1),
 ('e15','UFS','L02','S1','A',1,'PASS',1);

-- 每一个调查单独立绑定范围和口径。仅保存取证线索，不缓存会过期的良率。
CREATE TABLE cases (
 id TEXT PRIMARY KEY, owner TEXT, product TEXT, lot TEXT, stage TEXT,
 metric TEXT, base_snapshot INTEGER, evidence TEXT, active INTEGER
);
INSERT INTO cases VALUES ('K1','u1','UFS','L01','S1','first',1,'session-A/turn-1',1);
CREATE TABLE rights (actor TEXT, product TEXT, lot TEXT, stage TEXT,
  PRIMARY KEY(actor,product,lot,stage));
INSERT INTO rights VALUES ('u1','UFS','L01','S1'),('u1','UFS','L02','S1'),
  ('u1','eMMC','L01','S1'),('u2','UFS','L01','S1');
CREATE TABLE certified (product TEXT, lot TEXT, stage TEXT, snap INTEGER, ready INTEGER,
  PRIMARY KEY(product,lot,stage,snap));
INSERT INTO certified VALUES ('UFS','L01','S1',1,1),('UFS','L01','S1',2,1),
   ('UFS','L02','S1',1,1),('UFS','L02','S1',2,1),('eMMC','L01','S1',2,1);
