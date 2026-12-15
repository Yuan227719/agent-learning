-- 先限制当时可见的信息，再在同一产品、批次、环节、器件内排序。
WITH ranked AS (
  SELECT unit, result, seq,
    ROW_NUMBER() OVER (PARTITION BY product,lot,stage,unit ORDER BY seq ASC) AS first_rank,
    ROW_NUMBER() OVER (PARTITION BY product,lot,stage,unit ORDER BY seq DESC) AS last_rank
  FROM tests
  WHERE product=:product AND lot=:lot AND stage=:stage AND visible_from<=:snap
), selected AS (
  SELECT unit, result FROM ranked
  WHERE (:metric='first' AND first_rank=1) OR (:metric='latest' AND last_rank=1)
)
SELECT SUM(CASE WHEN result='PASS' THEN 1 ELSE 0 END) AS passed, COUNT(*) AS total
FROM selected;
