import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import daily
import runner


class DailyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name).resolve()
        self.docs = self.work/"docs/ai-short-video"
        (self.docs/"inbox").mkdir(parents=True)
        for name in ("CURRENT.md", "CURRENT.en.md", "inbox/README.md"):
            shutil.copyfile(runner.ROOT/"docs/ai-short-video"/name, self.docs/name)
        (self.docs/"PLAYBOOK.md").write_text("history")
        stage = self.work/".automation/ai-short-video"
        stage.mkdir(parents=True)
        (stage/"research_policy.md").write_text("policy")
        self.day = "2099-01-01"
        self.link = "https://example.com/source"
        lead = dict(title="Lead", url=self.link, region="domestic", published_at=None,
                    dimensions=["general"], summary="long"*500)
        self.data = dict(candidates=[lead,dict(lead,url=self.link+"?utm_medium=test")],
                         coverage={}, region_counts={}, errors=[])
        (stage/"candidates.json").write_text(json.dumps(self.data))
        self.scan = {d:dict(domestic="cn",overseas="en",gaps="gap",ids=[],extra=[]) for d in daily.DIMS}
        self.scan["general"]["ids"] = [0]
        self.results = {d:dict(conclusion="result",gap="gap",decisions=[],atoms=[]) for d in daily.DIMS}
        self.results["general"]["decisions"] = [["待核验","missing"]]
        self.report = dict(zh="结论",en="summary",results=self.results,edits=[])

    def execute(self, cost=100):
        def response(answer):
            events = [dict(type="item.completed",item=dict(type="agent_message",text=json.dumps(answer))),
                      dict(type="turn.completed",usage=dict(input_tokens=cost,output_tokens=20))]
            return subprocess.CompletedProcess([],0,"\n".join(map(json.dumps,events)))
        with patch("daily.subprocess.run", side_effect=[response(self.scan),response(self.report)]) as call:
            daily.run("codex",self.work,self.day,self.work/"daily.log")
            self.assertEqual(call.call_count,2)
            for args in call.call_args_list:
                self.assertIn("read-only",args.args[0])
                self.assertIn("gpt-6.3-astra",args.args[0])
                self.assertIn('model_reasoning_effort="low"',args.args[0])

    def promote(self):
        atom = dict.fromkeys(daily.FIELDS,"text")
        atom.update(主维度="general",来源URL=self.link,核验状态="已核验")
        self.results["general"].update(decisions=[["已晋升","reason"]],atoms=[atom])
        return atom

    def test_dedup(self):
        leads = daily.compact(self.data,self.docs)["leads"]
        self.assertEqual(len(leads),1)
        self.assertEqual(leads[0]["aliases"],[0,1])
        self.assertLessEqual(len(leads[0]["excerpt"]),180)

    def test_no_promotions(self):
        self.execute()
        base = self.docs/"inbox"/self.day
        for name in ("SCAN.md","DIGEST.md","README.md"):
            self.assertTrue((base/name).exists())
        self.assertEqual((base/"DIGEST.md").read_text(encoding="utf8").count("未晋升"),6)

    def test_promoted(self):
        self.promote()
        self.execute()
        self.assertTrue((self.docs/"inbox"/self.day/"general-01.md").exists())
        for name in ("CURRENT.md","CURRENT.en.md","inbox/README.md"):
            self.assertIn(self.day,(self.docs/name).read_text(encoding="utf8"))

    def test_missing_candidate(self):
        self.scan["general"]["ids"] = []
        with self.assertRaises(ValueError):
            self.execute()

    def test_missing_dimension(self):
        del self.scan["growth"]
        with self.assertRaises(ValueError):
            self.execute()

    def test_source_mismatch(self):
        self.promote()["来源URL"] = "https://example.org/other"
        with self.assertRaises(ValueError):
            self.execute()

    def test_missing_locator(self):
        self.promote()["核验位置"] = "未打开"
        with self.assertRaisesRegex(ValueError, "locator"):
            self.execute()

    def test_field_notes(self):
        self.promote()
        (self.docs/"demos").mkdir()
        demo = self.docs/"demos/test.md"
        demo.write_text("## 个人实测修正区\nold", encoding="utf8")
        self.report["edits"] = [dict(path="demos/test.md",old="old",new=self.day)]
        with self.assertRaisesRegex(ValueError, "Protected"):
            self.execute()

    def test_no_pending_promotion(self):
        self.promote()["核验状态"] = "待核验"
        with self.assertRaises(ValueError):
            self.execute()

    def test_cumulative_budget(self):
        with patch("daily.confirm", return_value=False), self.assertRaises(daily.Paused):
            self.execute(310000)
        self.assertFalse((self.docs/"inbox"/self.day).exists())
        with patch("daily.confirm", return_value=True) as consent, patch("daily.invoke") as model:
            daily.run("codex",self.work,self.day,self.work/"daily.log")
            model.assert_not_called()
            consent.assert_called_once()
            self.assertEqual(consent.call_args.args[1],620040)
        self.assertTrue((self.docs/"inbox"/self.day/"SCAN.md").exists())

    def test_resume_discovery_requires_separate_publish_consent(self):
        with patch("daily.confirm", return_value=False), self.assertRaises(daily.Paused):
            self.execute(610000)
        with patch("daily.confirm", side_effect=[True,False]) as consent, \
                patch("daily.invoke",return_value=(self.report,-50000)) as model, \
                self.assertRaises(daily.Paused):
            daily.run("codex",self.work,self.day,self.work/"daily.log")
        model.assert_called_once()
        self.assertEqual(consent.call_count,2)
        self.assertFalse((self.docs/"inbox"/self.day).exists())

    def test_reserve_approval_does_not_authorize_publish(self):
        with patch("daily.confirm",side_effect=[True,True]) as consent:
            self.execute(501000)
        self.assertEqual(consent.call_count,2)

    def test_stale_master_blocks_resume(self):
        with patch("daily.confirm",return_value=False), self.assertRaises(daily.Paused):
            self.execute(310000)
        with patch("daily.invoke") as model, self.assertRaisesRegex(ValueError,"Stale"):
            daily.run("codex",self.work,self.day,self.work/"daily.log",revision="different")
        model.assert_not_called()

    def test_no_automatic_retry(self):
        with patch("runner.AUTOMATION_DIR",self.work), patch("runner.LOCK_FILE",self.work/"lock"), \
                patch("runner.prepare_worktree") as prepare:
            day = runner.datetime.now(runner.timezone(runner.timedelta(hours=8))).date()
            (self.work/f"pending-{day}.json").write_text("{}")
            self.assertEqual(runner.main(["daily"]),0)
            prepare.assert_not_called()

    def test_dialog_fails_closed(self):
        with patch("daily.ctypes.windll",create=True) as windows:
            popup = windows.user32.MessageBoxTimeoutW
            for code in (0,2,7,32000,6):
                popup.return_value = code
                self.assertEqual(daily.confirm(self.day,610000,"test"),code==6)
            popup.side_effect = OSError()
            self.assertFalse(daily.confirm(self.day,610000,"test"))

    def test_one_sided_demo(self):
        self.promote()
        (self.docs/"demos").mkdir()
        demo = self.docs/"demos/test.md"
        demo.write_text("old")
        self.report["edits"] = [dict(path="demos/test.md",old="old",new=self.day)]
        with self.assertRaisesRegex(ValueError,"bilingual"):
            self.execute()
        self.assertEqual(demo.read_text(),"old")

    def test_out_of_scope(self):
        self.report["edits"] = [dict(path="../config",old="x",new="y")]
        with self.assertRaisesRegex(ValueError,"Illegal"):
            self.execute()
