"""按到达顺序回放状态事件。不会连接任何外部系统。"""
import argparse
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YESTERDAY = "2026-12-12"


def rows(path):
    return [json.loads(s) for s in Path(path).read_text(encoding="utf-8").splitlines() if s.strip()]


def open_lab(path=":memory:"):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript((ROOT / "fixture.sql").read_text(encoding="utf-8"))
    return db


def ingest(db, event):
    """收到相同 id 的重投时只允许接收时间改变。版本冲突交给调用方处理。"""
    with db:
        old = db.execute("SELECT * FROM events WHERE id=?", (event["id"],)).fetchone()
        if old:
            if any(old[k] != event[k] for k in old.keys() if k != "received_at"):
                raise ValueError("同一个事件 ID 的内容发生变化，需要人工核对")
            return False
        db.execute("""INSERT INTO events VALUES
            (:id,:occurred_at,:received_at,:metric,:day,:run_no,:revision,:snapshot,:complete,:quality)
        """, event)
    return True


def lookup(db, day, metric="paid"):
    return db.execute("SELECT * FROM latest WHERE metric=? AND day=?", (metric, day)).fetchone()


def paid_fen(db, day, snapshot):
    """只读指标工具，按已选定的快照和业务日取数。没有行时保留 NULL。"""
    return db.execute("""
        SELECT sum(paid_fen) FROM orders
        WHERE day=? AND snapshot=? AND is_test=0 AND pay_status='paid'
    """, (day, snapshot)).fetchone()[0]


def replay(db, count=None, verbose=False):
    events = rows(ROOT / "events.jsonl")
    if count is not None and not 0 <= count <= len(events):
        raise ValueError("回放条数必须在 0 到 %d 之间" % len(events))
    for i, event in enumerate(events[:count], 1):
        fresh = ingest(db, event)
        if not verbose:
            continue
        state = lookup(db, YESTERDAY)
        label = "去重" if not fresh else "写入"
        if not state:
            print(i, event["received_at"], event["id"], label, "昨日状态未知，暂缓")
            continue
        old = (event["run_no"], event["revision"]) < (state["run_no"], state["revision"])
        if fresh and event["day"] == YESTERDAY and old:
            label = "旧版本仅归档"
        decision = "暂缓报数"
        if state["state"] == "ready":
            amount = paid_fen(db, YESTERDAY, state["snapshot"])
            decision = "无明细，待核验" if amount is None else "可回答 %.2f 元" % (amount / 100)
        print(i, event["received_at"], event["id"], label, state["snapshot"], state["state"], decision)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="按接收顺序消费前 N 条消息，可对同一个实验库反复执行")
    parser.add_argument("--take", type=int, help="只消费前 N 条，省略则全部消费")
    parser.add_argument("--db", default=":memory:", help="实验专用 SQLite 文件，默认仅在内存运行")
    args = parser.parse_args()
    conn = open_lab(args.db)
    try:
        replay(conn, args.take, verbose=True)
        print("唯一事件数", conn.execute("SELECT count(*) FROM events").fetchone()[0])
    finally:
        conn.close()
