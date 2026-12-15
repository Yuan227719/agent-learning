import unittest
from contextlib import closing
from demo import ROOT, jsonlines, open_session, setup, ask, replay, score


class MemoryTest(unittest.TestCase):
    def setUp(self):
        self.items = jsonlines(ROOT / "cases.jsonl")

    def test_all_with_memory(self):
        self.assertEqual(len(self.items),16)
        for item in self.items:
            with self.subTest(item=item["id"]):
                self.assertEqual(replay(item,True),item["expected"])

    def test_without_memory(self):
        no={x["id"]:replay(x,False) for x in self.items}
        self.assertEqual(score(self.items,no),["M01","M02","M03","M06","M10","M11"])

    def test_late_earlier_attempt(self):
        with closing(open_session(":memory:")) as db:
            setup(db,"default")
            db.execute("INSERT INTO tests VALUES ('late','UFS','L01','S1','A',0,'FAIL',2)")
            self.assertEqual(ask(db,'u1',{'resume':True,'snap':1})['passed'],8)
            self.assertEqual(ask(db,'u1',{'resume':True,'snap':2})['passed'],7)

    def test_read_guard(self):
        for item in self.items:
            if any(e['queried'] for e in item['expected']):
                continue
            with closing(open_session(":memory:")) as db:
                setup(db,item["fixture"])
                statements=[]
                db.set_trace_callback(statements.append)
                for t in item["turns"]:
                    ask(db,item["actor"],t["intent"])
                self.assertFalse(any("from tests" in s.lower() for s in statements))

    def test_questions(self):
        inputs=jsonlines(ROOT / "questions.jsonl")
        self.assertEqual([x["id"] for x in inputs],[x["id"] for x in self.items])
        self.assertTrue(all(set(x)=={"id","questions"} for x in inputs))

    def test_attempt_denominator(self):
        with closing(open_session(":memory:")) as db:
            setup(db,"default")
            t=db.execute("SELECT SUM(result='PASS'), COUNT(*) FROM tests WHERE product='UFS' AND lot='L01' AND stage='S1'").fetchone()
            self.assertEqual(tuple(t),(9,12))


if __name__=="__main__":
    unittest.main()
