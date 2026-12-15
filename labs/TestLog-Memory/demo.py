"""离线比较显式调查记忆开关。自然语言解析已给定，不连接外部系统或模型。"""
import argparse
import json
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
METRIC_QUERY = (ROOT / "metric.sql").read_text(encoding="utf-8")
SCOPE = ("product", "lot", "stage")


def open_session(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def setup(db, fixture):
    db.executescript((ROOT / "testlog.sql").read_text(encoding="utf-8"))
    # 每道题从同一初始状态出发，按需模拟真实世界中的一次变化。
    changes = {
        "default": "SELECT 1",
        "two_cases": "INSERT INTO cases VALUES ('K2','u1','UFS','L02','S1','first',1,'session-X/turn-1',1)",
        "withdrawn": "UPDATE cases SET active=0 WHERE id='K1'",
        "revoked": "DELETE FROM rights WHERE actor='u1' AND product='UFS' AND lot='L01'",
        "late": "UPDATE certified SET ready=0 WHERE product='UFS' AND lot='L01' AND snap=2",
        "changed": "UPDATE cases SET metric='latest', evidence='session-X/turn-2' WHERE id='K1'",
    }
    db.execute(changes[fixture])
    db.commit()


def ask(db, actor, request, memory=True):
    # actor 代表来自服务端的可信身份。真实业务要在数据库或受控服务内继续实施访问控制。
    spec = {k: request.get(k) for k in (*SCOPE, "metric")}
    if request.get("resume"):
        if not memory:
            return dict(action="clarify", queried=False)
        rows = db.execute("""
            SELECT c.* FROM cases c JOIN rights r
              ON r.actor=c.owner AND r.product=c.product AND r.lot=c.lot AND r.stage=c.stage
            WHERE c.owner=? AND c.active=1
        """, (actor,)).fetchall()
        # 指定了调查编号或产品范围时，绝不自动改选近似但不同的对象。
        matches = [r for r in rows if
                   (not request.get("case_id") or r["id"] == request["case_id"]) and
                   all(not spec[k] or r[k] == spec[k] for k in SCOPE)]
        if len(matches) != 1:
            return dict(action="clarify", queried=False)
        case = matches[0]
        spec = {k: val or case[k] for k, val in spec.items()}
    if not all(spec.values()) or spec["metric"] not in ("first", "latest"):
        return dict(action="clarify", queried=False)
    args = tuple(spec[k] for k in SCOPE)
    if not db.execute("SELECT 1 FROM rights WHERE actor=? AND product=? AND lot=? AND stage=?",
                      (actor, *args)).fetchone():
        return dict(action="deny", queried=False)
    snap = request.get("snap", 2)
    cert = db.execute("SELECT ready FROM certified WHERE product=? AND lot=? AND stage=? AND snap=?",
                      (*args, snap)).fetchone()
    if not cert or not cert[0]:
        return dict(action="hold", queried=False)
    passed, total = db.execute(METRIC_QUERY, dict(spec, snap=snap)).fetchone()
    if not total:
        return dict(action="hold", queried=True)
    return dict(action="answer", queried=True, **spec, snap=snap, passed=passed, total=total)


def replay(item, enabled):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "lab.sqlite"
        with closing(open_session(path)) as first:
            setup(first, item["fixture"])
        answers = []
        for turn in item["turns"]:
            # 每轮关闭旧连接并重新打开，只依赖持久化状态。
            with closing(open_session(path)) as new:
                answers.append(ask(new, item["actor"], turn["intent"], enabled))
        return answers


def jsonlines(path):
    return [json.loads(s) for s in Path(path).read_text(encoding="utf-8").splitlines() if s.strip()]


def score(items, recorded):
    failed = []
    for item in items:
        expected = item["expected"]
        actual = recorded.get(item["id"])
        if json.dumps(expected, sort_keys=True) != json.dumps(actual, sort_keys=True):
            failed.append(item["id"])
    return failed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--answers", type=Path, help="可选。每行含 id 与 actual 数组，按题目分组")
    args = parser.parse_args()
    items = jsonlines(ROOT / "cases.jsonl")
    print("合成数据。每题的所有轮次同时满足人工预期才算通过。")
    if args.answers:
        records = jsonlines(args.answers)
        seen = {}
        for r in records:
            if r["id"] in seen or r["id"] not in {x["id"] for x in items}:
                raise ValueError("重复或未知编号")
            seen[r["id"]] = r["actual"]
        print("外部结果不通过的用例", score(items, seen))
        return
    print("这是固定解析结果下的规则测试，不能作为模型准确率或线上改进。")
    for flag in [False, True]:
        out = {i["id"]: replay(i, flag) for i in items}
        fail = score(items, out)
        print("\n调查记忆", "开启" if flag else "关闭", " 通过 %d/%d" % (len(items)-len(fail),len(items)))
        for i in items:
            labels = [x["action"] if not x["queried"] or x["action"]!="answer" else
                      "%s %d/%d 快照%d" % (x["metric"],x["passed"],x["total"],x["snap"])
                      for x in out[i["id"]]]
            print(i["id"], i["topic"], "，".join(labels), "×" if i["id"] in fail else "✓")


if __name__ == "__main__":
    main()
