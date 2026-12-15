import asyncio
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from windows import MESSAGES, aggregate, consume, seconds
from evaluate import batch, compare, index, run_tool
from replay import ROOT, YESTERDAY, ingest, lookup, open_lab, paid_fen, replay, rows


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.db = open_lab()
        self.addCleanup(self.db.close)
        self.events = rows(ROOT / "events.jsonl")

    def test_status(self):
        result = []
        for e in self.events:
            ingest(self.db, e)
            s = lookup(self.db, YESTERDAY)
            result.append(s["state"] if s else None)
        self.assertEqual(result, [None, "incomplete", "failed", "failed", "pending", "ready", "ready"])
        self.assertEqual(lookup(self.db, YESTERDAY)["snapshot"], "S2")

    def test_different_delivery_order(self):
        for e in reversed(self.events):
            ingest(self.db, e)
        self.assertEqual(lookup(self.db, YESTERDAY)["state"], "ready")
        self.assertEqual(lookup(self.db, "2026-12-11")["snapshot"], "S0")

    def test_order_filters(self):
        self.assertEqual(paid_fen(self.db, YESTERDAY, "S1"), 60000)
        self.assertEqual(paid_fen(self.db, YESTERDAY, "S2"), 100000)
        self.assertIsNone(paid_fen(self.db, YESTERDAY, "S0"))

    def test_collision(self):
        ingest(self.db, self.events[0])
        with self.assertRaises(ValueError):
            ingest(self.db, dict(self.events[0], complete=0))
        with self.assertRaises(sqlite3.IntegrityError):
            ingest(self.db, dict(self.events[0], id="changed"))

    def test_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "lab.db"
            with closing(open_lab(path)) as db:
                replay(db, 4)
                self.assertEqual(lookup(db, YESTERDAY)["state"], "failed")
            with closing(open_lab(path)) as db:
                replay(db)
                replay(db)
                self.assertEqual(db.execute("SELECT COUNT(*) FROM events").fetchone()[0], 6)
                self.assertEqual(lookup(db, YESTERDAY)["state"], "ready")


class WindowTests(unittest.TestCase):
    def test_late_events(self):
        with closing(sqlite3.connect(":memory:")) as db:
            mark = consume(db, MESSAGES, verbose=False)
            self.assertEqual(mark, seconds("09:06:00"))
            self.assertEqual(aggregate(db)[0], (seconds("09:00:00"), 3, 2))
            self.assertEqual(aggregate(db, True)[0], (seconds("09:00:00"), 4, 2))
            consume(db, MESSAGES, verbose=False)
            self.assertEqual(aggregate(db, True)[0][1], 4)

    def test_longer_wait(self):
        with closing(sqlite3.connect(":memory:")) as db:
            mark = consume(db, MESSAGES, lateness=300, verbose=False)
            self.assertLess(mark, seconds("09:05:00"))
            self.assertEqual(aggregate(db), aggregate(db, True))


class EvalTests(unittest.TestCase):
    def test_mismatch_same_money(self):
        a = dict(day="2026-12-11", amount_fen=100000)
        self.assertEqual(compare(a, dict(a, day=YESTERDAY)), ["day"])
        self.assertEqual(compare({"queried": False}, {"queried": 0}), ["queried"])
        self.assertTrue(compare({"action": "hold"}, {"action": "hold", "amount_fen": 60000}))
        self.assertTrue(compare(a, None))

    def test_guard(self):
        cases = rows(ROOT / "cases.jsonl")
        plans = index(rows(ROOT / "plans.jsonl"))
        for guard, mistakes in ((False, ["Q01", "Q02", "Q03", "Q09"]), (True, ["Q09"])):
            bad = [c["id"] for c in cases if compare(c["expected"], run_tool(c, plans[c["id"]], guard))]
            self.assertEqual(bad, mistakes)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            index([dict(id="a"), dict(id="a")])

    def test_async_errors_isolated(self):
        async def fake(request):
            self.assertNotIn("expected", request)
            self.assertNotIn("group", request)
            if request["id"] == 0:
                await asyncio.sleep(1)
            if request["id"] == 1:
                raise RuntimeError()
            return dict(action="deny")
        cases = [dict(id=i, expected=dict(action="deny")) for i in range(3)]
        self.assertEqual(asyncio.run(batch(cases, fake, timeout=0.05)), [["超时"], ["RuntimeError"], []])


if __name__ == "__main__":
    unittest.main()
