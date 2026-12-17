import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import daily
import periodic


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.docs = self.root/"docs/ai-short-video"
        self.docs.mkdir(parents=True)
        self.day = "2026-12-17"
        stage = self.root/".automation/ai-short-video"
        stage.mkdir(parents=True)
        (stage/"research_policy.md").write_text("policy")

    def session(self, mode):
        return daily.Session("fake",self.root,self.root/f"{mode}.log",
                             self.root/f"{mode}.json","base",self.day,mode)

    def test_shared_budget_and_replay(self):
        with patch("daily.invoke",return_value=('{"ok":true}',50000)) as invoke:
            self.session("daily").ask("scan","test")
            self.assertTrue(self.session("daily").ask("scan","test")["ok"])
            with patch("daily.confirm",return_value=False),self.assertRaises(daily.Paused):
                self.session("release").ask("review","test")
            self.assertEqual(invoke.call_count,1)
        self.assertEqual(self.session("audit").remaining,50000)

    def test_malformed_json_saved_before_parsing(self):
        with patch("daily.invoke",return_value=("{",400000)) as invoke:
            for _ in range(2):
                with self.assertRaises(json.JSONDecodeError):
                    self.session("daily").ask("test","test")
            self.assertEqual(invoke.call_count,1)
        self.assertEqual(self.session("release").remaining,400000)

    def test_expired_log_only(self):
        files = {}
        edits = []
        for name in ("demos/A.md","demos/en/A.md"):
            p = self.docs/name
            p.parent.mkdir(parents=True,exist_ok=True)
            old = "- 2026-12-14 old"
            p.write_text("## Change Log\n- "+self.day+" new\n"+old+"\n")
            edits.append(dict(path=name,old=old,new=""))
        report = dict(edits=edits,results={"general":dict(atoms=[1])})
        daily.edits(self.docs,self.day,report,files)
        self.assertNotIn(old,files["demos/A.md"])
        edits[0]["old"] = "## Change Log"
        with self.assertRaises(ValueError):
            daily.edits(self.docs,self.day,report,{})

    def test_release(self):
        path = "inbox/2026-12-16/general-01.md"
        atom = self.docs/path
        atom.parent.mkdir(parents=True)
        atom.write_text("source")
        (atom.parent/"DIGEST.md").write_text("digest")
        edits = []
        for name in ("PLAYBOOK.md","PLAYBOOK.en.md","README.md","README.en.md",
                     "CURRENT.md","CURRENT.en.md","WIKI.md"):
            (self.docs/name).write_text("old")
            edits.append(dict(path=name,old="old",new="Synced-With: "+self.day))
        session = self.session("release")
        decision = dict(dimension="general",do="do",avoid="avoid",url="https://example.org")
        session.ask = Mock(side_effect=[dict(decisions={path:decision}),dict(zh="zh",en="en",edits=edits)])
        periodic.run(session,"instructions")
        version = self.docs/"v2026.12.17"
        self.assertTrue((version/"CHANGELOG.en.md").exists())
        self.assertEqual(len(list(version.glob("dimensions/*/highlights.md"))),6)
        self.assertEqual(periodic.inventory(self.docs,"release"),{})
        self.assertEqual(periodic.audit_index(self.docs)["total"],0)

    def test_audit(self):
        session = self.session("audit")
        session.ask = Mock(return_value=dict(edits=[],findings=[
            dict(severity="high",finding="expired",evidence="source",action="review")]))
        periodic.run(session,"instructions")
        self.assertIn("expired",(self.docs/"audits"/(self.day+".md")).read_text(encoding="utf8"))

    def test_empty_release_skips_model(self):
        session = self.session("release")
        session.ask = Mock()
        periodic.run(session,"instructions")
        session.ask.assert_not_called()
