-- 假设所有时间都按北京时间解释，金额以分存储。S0、S1、S2 是教学快照。
CREATE TABLE IF NOT EXISTS orders (
  snapshot TEXT, day TEXT, order_id TEXT, channel TEXT, paid_fen INTEGER,
  is_test INTEGER, pay_status TEXT, PRIMARY KEY (snapshot, order_id)
);
INSERT OR IGNORE INTO orders VALUES
  ('S0','2026-12-11','01','A',60000,0,'paid'),
  ('S0','2026-12-11','02','B',40000,0,'paid'),
  ('S1','2026-12-12','03','A',60000,0,'paid'),
  ('S1','2026-12-12','05','A',20000,1,'paid'),
  ('S1','2026-12-12','06','A',30000,0,'cancelled'),
  ('S2','2026-12-12','03','A',60000,0,'paid'),
  ('S2','2026-12-12','04','B',40000,0,'paid'),
  ('S2','2026-12-12','05','A',20000,1,'paid'),
  ('S2','2026-12-12','06','A',30000,0,'cancelled');

-- 每条事件都是该指标、日期、批次的完整状态。run_no 是上游分配的递增发布代次。
CREATE TABLE IF NOT EXISTS events (
  id TEXT PRIMARY KEY, occurred_at TEXT NOT NULL, received_at TEXT NOT NULL,
  metric TEXT NOT NULL, day TEXT NOT NULL, run_no INTEGER NOT NULL, revision INTEGER NOT NULL,
  snapshot TEXT NOT NULL, complete INTEGER NOT NULL CHECK(complete IN (0,1)),
  quality TEXT NOT NULL CHECK(quality IN ('pending','pass','fail')),
  UNIQUE(metric,day,run_no,revision)
);
CREATE VIEW IF NOT EXISTS latest AS
  WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (
      PARTITION BY metric,day ORDER BY run_no DESC,revision DESC
    ) AS rn FROM events
  )
  SELECT metric,day,run_no,revision,snapshot,
    CASE WHEN quality='fail' THEN 'failed'
         WHEN complete=0 THEN 'incomplete'
         WHEN quality='pass' THEN 'ready'
         ELSE 'pending' END AS state
  FROM ranked WHERE rn=1;
