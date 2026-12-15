"""加练。按结束时间统计 5 分钟内技术失败的任务。所有时间均为合成的同一天北京时间。"""
import sqlite3
from contextlib import closing

# 唯一终态事件 ID、任务、任务结束时间、消息到达时间、技术状态。重试在任务内部完成。
MESSAGES = [
    ("e1", "t1", "09:00:20", "09:00:21", "ok"),
    ("e2", "t2", "09:02:34", "09:02:35", "error"),
    ("e2", "t2", "09:02:34", "09:02:38", "error"),
    ("e3", "t3", "09:06:05", "09:06:06", "ok"),
    ("e4", "t4", "09:04:30", "09:06:40", "error"),
    ("e5", "t5", "09:08:00", "09:08:01", "ok"),
    ("e6", "t6", "09:03:45", "09:08:10", "ok"),
]
WINDOW = 300


def seconds(time_text):
    h, m, s = map(int, time_text.split(":"))
    return 3600 * h + 60 * m + s


def consume(db, items, lateness=120, verbose=True):
    # 该练习采用显式关窗策略。水位线超过窗口末端后，迟到记录保留给批核对。
    db.execute("""CREATE TABLE IF NOT EXISTS terminal(
        event_id TEXT PRIMARY KEY, task_id TEXT UNIQUE,
        ended_at INTEGER, received_at INTEGER, status TEXT, late INTEGER
    )""")
    maximum = db.execute("SELECT COALESCE(MAX(ended_at), -1) FROM terminal").fetchone()[0]
    for eid, tid, end, arrival, status in items:
        ts = seconds(end)
        old = db.execute("SELECT task_id,ended_at,status FROM terminal WHERE event_id=?", (eid,)).fetchone()
        if old:
            if tuple(old) != (tid, ts, status):
                raise ValueError("重复事件载荷不一致")
            if verbose:
                print(arrival, tid, "重复投递，跳过")
            continue
        window_end = (ts // WINDOW + 1) * WINDOW
        late = window_end <= maximum - lateness
        with db:
            db.execute("INSERT INTO terminal VALUES (?,?,?,?,?,?)",
                       (eid, tid, ts, seconds(arrival), status, int(late)))
        maximum = max(maximum, ts)
        if verbose:
            print(arrival, tid, "结束于", end, "已关窗，仅入批核对" if late else "计入实时统计")
    return maximum - lateness


def aggregate(db, include_late=False):
    # 统计粒度为每个完成的任务。demo 要求每个任务只发一个不可变的终态事件。
    return db.execute("""
        WITH dwd AS (
          SELECT task_id, ended_at - ended_at % :width AS start_s,
                 CASE WHEN status='error' THEN 1 ELSE 0 END AS failed
          FROM terminal WHERE late=0 OR :include_late=1
        )
        SELECT start_s, COUNT(*) AS n, SUM(failed) AS errors
        FROM dwd GROUP BY start_s ORDER BY start_s
    """, dict(width=WINDOW, include_late=int(include_late))).fetchall()


def clock(sec):
    return "%02d:%02d" % (sec // 3600, sec % 3600 // 60)


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as conn:
        watermark = consume(conn, MESSAGES)
        print("当前水位线", clock(watermark))
        for full in (False, True):
            for start, total, failed in aggregate(conn, full):
                stage = "已关窗" if start + WINDOW <= watermark else "尚未关窗"
                print("全量复算" if full else "实时统计", "[%s, %s)" % (clock(start), clock(start + WINDOW)),
                      stage, "技术失败 %d/%d" % (failed, total))
