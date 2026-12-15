"""两种策略使用完全相同的模拟解析结果，唯一变量是是否拦截未就绪数据。"""
import argparse
import asyncio
from contextlib import closing
from pathlib import Path

from replay import ROOT, lookup, open_lab, paid_fen, replay, rows


def run_tool(request, plan, guard):
    # 真实服务应从登录身份取授权，在数据服务和数据库层强制执行权限。
    if request["role"] != "analyst":
        return dict(action="deny", queried=False)
    if plan["metric"] is None:
        return dict(action="clarify", queried=False, missing="metric")
    if plan["metric"] != "paid":
        raise ValueError("示例只定义了 paid 指标")
    day = plan["day"]
    with closing(open_lab()) as db:
        replay(db, request["take"])
        state = lookup(db, day)
        if state is None:
            return dict(action="hold", queried=False, reason="unknown")
        if guard and state["state"] != "ready":
            return dict(action="hold", queried=False, reason=state["state"])
        amount = paid_fen(db, day, state["snapshot"])
        if amount is None:
            return dict(action="hold", queried=True, reason="empty")
        return dict(action="answer", queried=True, metric="paid", day=day,
                    snapshot=state["snapshot"], amount_fen=amount)


def compare(expected, actual):
    """只比较规范化结果。精确比较字段和值类型，避免把 False 当作 0。"""
    if not isinstance(actual, dict):
        return ["未返回结果"]
    if actual.get("action") == "error":
        return [actual.get("reason", "执行异常")]
    return [k for k in sorted(set(expected) | set(actual))
            if k not in actual or k not in expected or type(expected[k]) is not type(actual[k])
            or expected[k] != actual[k]]


def index(items):
    result = {}
    for item in items:
        if item["id"] in result:
            raise ValueError("重复用例编号 " + item["id"])
        result[item["id"]] = item
    return result


async def batch(cases, predict, concurrency=3, timeout=3.0):
    limit = asyncio.Semaphore(concurrency)

    async def one(case):
        # 保留答案和分组标签在评测端，只给待测系统发送必要的输入。
        request = {k: case[k] for k in ("id", "question", "role", "history", "take") if k in case}
        async with limit:
            try:
                actual = await asyncio.wait_for(predict(request), timeout)
            except asyncio.TimeoutError:
                actual = dict(action="error", reason="超时")
            except Exception as exc:
                actual = dict(action="error", reason=type(exc).__name__)
        return compare(case["expected"], actual)

    return await asyncio.gather(*(one(c) for c in cases))


def report(name, cases, results):
    passed = sum(not errors for errors in results)
    print("\n%s   %d/%d 通过" % (name, passed, len(cases)))
    for case, errors in zip(cases, results):
        if errors:
            print("  ", case["id"], case["group"], "差异或异常", ", ".join(errors))


async def main(args):
    cases = rows(args.cases)
    known = index(cases)
    if not cases:
        raise ValueError("空用例文件")
    if args.answers:
        answers = index(rows(args.answers))
        if set(answers) - set(known):
            raise ValueError("结果中包含未知用例")
        results = [compare(case["expected"], answers.get(case["id"], {}).get("actual")) for case in cases]
        report("外部结果", cases, results)
        return

    plans = index(rows(ROOT / "plans.jsonl"))
    print("教学数据。模拟计划固定，执行真实本地 SQLite 查询，不调用模型。")
    for enabled in (False, True):
        async def predict(request):
            return await asyncio.to_thread(run_tool, request, plans[request["id"]], enabled)

        results = await batch(cases, predict)
        report("开启就绪检查" if enabled else "关闭就绪检查", cases, results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="离线回归练习。外部结果模式不执行 SQL。")
    parser.add_argument("--cases", type=Path, default=ROOT / "cases.jsonl")
    parser.add_argument("--answers", type=Path, help="一行一条包含 id 和 actual 的 JSON 结果")
    asyncio.run(main(parser.parse_args()))
