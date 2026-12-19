import json
import os
import tempfile
import threading
import unittest
import urllib.request
from wsgiref.simple_server import make_server

import db
from app import LightweightLocalSpeechProvider, app
from hsk4_ingest import ingest_hsk4_curriculum
from seed_data import seed_all


class CoreLogicAndAPITest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        cls.tmp.close()
        db.DB_PATH = cls.tmp.name
        seed_all(cls.tmp.name)
        ingest_hsk4_curriculum(cls.tmp.name, force=True)

        cls.server = make_server("127.0.0.1", 0, app)
        cls.port = cls.server.server_port
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        try:
            os.remove(cls.tmp.name)
        except OSError:
            pass

    def _get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def _post(self, path, payload):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}{path}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_seed_has_15_particles_and_6_lessons(self):
        status, data = self._get("/api/particles")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(data["particles"]), 15)

        status, dash = self._get("/api/dashboard")
        self.assertEqual(status, 200)
        lessons = [
            ls
            for lv in dash["levels"]
            for tp in lv["topics"]
            for ls in tp["lessons"]
        ]
        self.assertGreaterEqual(len(lessons), 6)

    def test_sm2_requeues_again_and_grows_interval_on_good(self):
        again = db.compute_sm2(quality=1, repetitions=2, interval_days=6, ease_factor=2.5, lapses=0)
        self.assertEqual(again["repetitions"], 0)
        self.assertEqual(again["lapses"], 1)
        self.assertEqual(again["interval_days"], 0.0)

        good1 = db.compute_sm2(quality=3, repetitions=0, interval_days=0, ease_factor=2.5, lapses=0)
        self.assertEqual(good1["repetitions"], 1)
        self.assertEqual(good1["interval_days"], 1.0)

        good2 = db.compute_sm2(quality=3, repetitions=1, interval_days=1, ease_factor=2.5, lapses=0)
        self.assertEqual(good2["repetitions"], 2)
        self.assertEqual(good2["interval_days"], 6.0)

    def test_speech_scoring_marks_wrong_character(self):
        scorer = LightweightLocalSpeechProvider()
        res = scorer.score("我昨天在家吃饭", "Wǒ zuótiān zài jiā chī fàn", "我昨天在家吃", pitch_score=85)
        self.assertGreater(res["total_score"], 50)
        statuses = {c["char"]: c["status"] for c in res["char_scores"]}
        self.assertEqual(statuses["我"], "good")
        self.assertEqual(statuses["饭"], "error")
        self.assertTrue(len(res["advice_vi"]) > 5)

    def test_lesson_detail_dict_and_completion_flow(self):
        status, ls = self._get("/api/lessons/1")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(ls["words"]), 5)
        self.assertGreaterEqual(len(ls["sentences"]), 3)
        self.assertGreaterEqual(len(ls["exercises"]), 3)
        self.assertIsNotNone(ls["particle"])

        status, d = self._get("/api/dict?q=%E5%AD%A6%E7%94%9F")
        self.assertEqual(status, 200)
        self.assertEqual(d["matches"][0]["han_viet"], "HỌC SINH")

        status, comp = self._post("/api/lessons/1/complete", {"score": 92, "avg_reflex_ms": 2100})
        self.assertEqual(status, 200)
        self.assertTrue(comp["passed"])

    def test_progress_and_sources(self):
        status, prog = self._get("/api/progress")
        self.assertEqual(status, 200)
        self.assertEqual(len(prog["kpis"]), 4)

        status, src = self._get("/api/sources")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(src["sources"]), 5)

    def test_hsk4_curriculum_and_4_skills(self):
        status, ov = self._get("/api/hsk4/overview")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(ov["stats"]["hsk4_v2"], 590)
        self.assertGreaterEqual(ov["stats"]["hsk4_v3"], 900)
        self.assertEqual(len(ov["units"]), 10)

        status, u1 = self._get("/api/book/units/1")
        self.assertEqual(status, 200)
        self.assertEqual(u1["unit"]["title_zh"], "简单的爱情")
        self.assertGreaterEqual(len(u1["vocab"]), 20)
        for sk in ("listening", "speaking", "reading", "writing"):
            self.assertEqual(len(u1["skills_items"][sk]), 3)
            self.assertEqual(u1["skill_stats"][sk]["total_items"], 3)
        self.assertGreaterEqual(len(u1["dynamic_listening"]), 1)
        self.assertGreaterEqual(len(u1["stroke_chars"]), 6)

        # Personal Vocabulary Notes CRUD + Auto-fill from SQLite 3,317-word DB + SRS push
        status, created = self._post("/api/notes", {"hanzi": "印象", "note_text": "Nhớ từ Bài 3 phỏng vấn!", "tag": "Bài 3", "add_to_srs": True})
        self.assertEqual(status, 200)
        self.assertEqual(created["note"]["han_viet"], "ẤN TƯỢNG")
        self.assertTrue(len(created["note"]["pinyin"]) > 0)
        self.assertTrue(created["note"]["in_srs"])

        status, listed = self._get("/api/notes")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(listed["notes"]), 1)

        # Highlight-to-Translate API: exact word + multi-word Chinese phrase segmentation
        status, tr1 = self._get("/api/translate?q=%E5%8D%B0%E8%B1%A1")
        self.assertEqual(status, 200)
        self.assertIsNotNone(tr1["exact"])
        self.assertEqual(tr1["exact"]["han_viet"], "ẤN TƯỢNG")

        status, tr2 = self._get("/api/translate?q=%E4%BB%96%E4%BB%AC%E4%BF%A9%E6%80%A7%E6%A0%BC%E5%BE%88%E5%90%88%E9%80%82")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(tr2["segments"]), 3)

        status, v = self._get("/api/hsk4/vocab?level=4&std=hsk2&limit=12")
        self.assertEqual(status, 200)
        self.assertEqual(len(v["items"]), 12)
        first_id = v["items"][0]["id"]

        status, add_res = self._post(f"/api/hsk4/vocab/{first_id}/srs", {})
        self.assertEqual(status, 200)
        self.assertTrue(add_res["ok"])

        status, gr = self._get("/api/hsk4/grammar")
        self.assertEqual(status, 200)
        self.assertEqual(len(gr["grammar"]), 50)
        for g_item in gr["grammar"]:
            self.assertTrue(len(g_item.get("explanation_zh", "")) > 0)
            self.assertTrue(len(g_item.get("formula_zh", "")) > 0)
            self.assertIn("q_zh", g_item.get("quiz") or {})

        status, gr_u1 = self._get("/api/hsk4/grammar?unit=1")
        self.assertEqual(status, 200)
        self.assertEqual(len(gr_u1["grammar"]), 5)

        for sk in ("listening", "speaking", "reading", "writing"):
            status, sk_data = self._get(f"/api/skills/{sk}")
            self.assertEqual(status, 200)
            self.assertEqual(len(sk_data["items"]), 30)

        # Chapter-filtered skill endpoint must return exact 3 items for that chapter
        status, u5_read = self._get("/api/skills/reading?unit=5")
        self.assertEqual(status, 200)
        self.assertEqual(len(u5_read["items"]), 3)
        self.assertTrue(all(it["unit_no"] == 5 for it in u5_read["items"]))

        # Completing a Bài 1 reading item must sync across both Textbook Overview and Skill Hub
        u1_read_item_id = u1["skills_items"]["reading"][0]["id"]
        status, att = self._post("/api/skills/attempt", {"skill": "reading", "item_id": u1_read_item_id, "score": 100, "is_correct": True})
        self.assertEqual(status, 200)
        self.assertTrue(att["ok"])

        status, ov2 = self._get("/api/hsk4/overview")
        self.assertEqual(status, 200)
        self.assertEqual(ov2["units"][0]["skill_progress"]["reading"]["done"], 1)
        self.assertEqual(ov2["units"][0]["total_items"], 12)

    def test_detailed_fair_speaking_and_writing_rubrics(self):
        # 1. Speaking homophone forgiveness (她/他 and 再/在 spoken identically -> NOT punished!)
        status, sp_homo = self._post("/api/speech/score", {
            "target_hanzi": "他昨天在家吃饭",
            "target_pinyin": "Tā zuótiān zài jiā chī fàn",
            "recognized_text": "她昨天再家吃饭",
            "pitch_score": 88,
            "duration_ms": 2400,
            "mode": "repeat",
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(sp_homo["total_score"], 85)
        self.assertEqual(len(sp_homo["rubric"]), 4)
        st_map = {c["char"]: c["status"] for c in sp_homo["char_scores"]}
        self.assertEqual(st_map["他"], "good")
        self.assertEqual(st_map["在"], "good")

        # 2. Speaking Open Q&A rewards original ideas + keywords + HSK 4 connectors
        status, sp_qa = self._post("/api/speech/score", {
            "target_hanzi": "",
            "recognized_text": "我认为理想的伴侣不仅性格合适，而且懂得互相理解。",
            "pitch_score": 86,
            "duration_ms": 6000,
            "mode": "qa",
            "keywords": ["性格合适 (hợp tính)", "理解 (thấu hiểu)"],
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(sp_qa["total_score"], 85)
        self.assertTrue(sp_qa["passed"])

        # 3. Writing Sentence: HSK 4 connector + separable verb (离合词) + forgiving missing period
        status, wr_great = self._post("/api/writing/score", {
            "kind": "sentence",
            "keyword": "安排",
            "text": "虽然工作很忙，但是我已经安排好下周的旅行计划了。",
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(wr_great["total_score"], 90)
        self.assertIn("虽然……但是", wr_great["detected_patterns"])

        status, wr_sep = self._post("/api/writing/score", {
            "kind": "sentence",
            "keyword": "见面",
            "text": "我们昨天在咖啡馆见了一面",  # separable verb + missing period -> still fair high score!
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(wr_sep["total_score"], 82)
        self.assertIn("离合词", wr_sep["detected_patterns"])

        status, wr_miss = self._post("/api/writing/score", {
            "kind": "sentence",
            "keyword": "安排",
            "text": "今天天气很好我想去公园散步。",
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(wr_miss["passed"])
        self.assertLessEqual(wr_miss["total_score"], 62)

        # 4. Writing Handwriting (田字格): fair neat trace passes high; scribble caught honestly
        status, hw_good = self._post("/api/writing/score", {
            "kind": "handwriting",
            "hanzi": "爱",
            "coverage_ratio": 0.78,
            "precision_ratio": 0.80,
            "center_offset_ratio": 0.08,
            "size_ratio": 1.02,
            "stroke_count": 6,
            "user_ink_pixels": 4200,
            "quadrant_hits": [0.85, 0.82, 0.76, 0.79],
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(hw_good["total_score"], 88)
        self.assertTrue(hw_good["passed"])

        status, hw_scribble = self._post("/api/writing/score", {
            "kind": "handwriting",
            "hanzi": "爱",
            "coverage_ratio": 0.90,
            "precision_ratio": 0.22,
            "center_offset_ratio": 0.12,
            "size_ratio": 2.4,
            "stroke_count": 1,
            "user_ink_pixels": 18000,
            "quadrant_hits": [0.9, 0.9, 0.9, 0.9],
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(hw_scribble["passed"])
        self.assertLessEqual(hw_scribble["total_score"], 58)

    def test_textbook_baikhua_monologue_and_stroke_order(self):
        # 1. All 10 textbook chapters return 3 core dialogues + 2 core passages = 5 课文, questions, warmup, collocations, culture, 5 grammar, >=30 core 生词
        for uno in range(1, 11):
            status, detail = self._get(f"/api/book/units/{uno}")
            self.assertEqual(status, 200)
            texts = detail.get("texts") or {}
            self.assertEqual(len(texts.get("dialogues", [])), 3)
            self.assertEqual(len(texts.get("passages", [])), 2)
            for item in texts["dialogues"] + texts["passages"]:
                self.assertGreaterEqual(len(item.get("questions", [])), 1)
            self.assertGreaterEqual(len((texts.get("warmup") or {}).get("pairs", [])), 4)
            self.assertEqual(len(texts.get("collocations", [])), 4)
            self.assertGreaterEqual(len((texts.get("culture") or {}).get("sentences", [])), 3)
            self.assertEqual(len(detail.get("grammar", [])), 5)
            core_words = [w for w in detail.get("vocab", []) if w.get("is_core")]
            self.assertGreaterEqual(len(core_words), 30)

        # Speaking skill returns all 50 dynamic textbook dialogues & passages
        status, sp_skill = self._get("/api/skills/speaking")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(sp_skill.get("dynamic_drills", [])), 50)

        # 2. Dedicated monologue/passage read-aloud scoring (pass vs partial/missed)
        passage_zh = "真正的幸福不是你有多少钱，而是每天下班回家后，有人问你累不累。"
        status, mono_good = self._post("/api/speech/score", {
            "target_hanzi": passage_zh,
            "target_pinyin": "zhēn zhèng de xìng fú...",
            "recognized_text": passage_zh,
            "pitch_score": 88,
            "duration_ms": 8500,
            "mode": "monologue",
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(mono_good["total_score"], 85)
        self.assertTrue(mono_good["passed"])
        self.assertEqual(len(mono_good["rubric"]), 4)

        status, mono_short = self._post("/api/speech/score", {
            "target_hanzi": passage_zh,
            "recognized_text": "真正的幸福",
            "pitch_score": 78,
            "duration_ms": 2000,
            "mode": "monologue",
        })
        self.assertEqual(status, 200)
        self.assertLess(mono_short["total_score"], 70)

        # 3. Rule-based stroke-order & direction scoring
        status, so_great = self._post("/api/writing/score", {
            "kind": "stroke_order",
            "hanzi": "国",
            "total_strokes": 8,
            "completed_strokes": 8,
            "order_errors": 0,
            "direction_errors": 0,
            "shape_accuracy": 0.90,
            "hint_uses": 0,
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertGreaterEqual(so_great["total_score"], 90)
        self.assertTrue(so_great["passed"])
        self.assertEqual(len(so_great["rubric"]), 4)

        status, so_missing = self._post("/api/writing/score", {
            "kind": "stroke_order",
            "hanzi": "对",
            "total_strokes": 5,
            "completed_strokes": 3,
            "order_errors": 0,
            "direction_errors": 0,
            "shape_accuracy": 0.85,
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(so_missing["passed"])
        self.assertLessEqual(so_missing["total_score"], 62)

        status, so_wrong_order = self._post("/api/writing/score", {
            "kind": "stroke_order",
            "hanzi": "对",
            "total_strokes": 5,
            "completed_strokes": 5,
            "order_errors": 2,
            "direction_errors": 0,
            "shape_accuracy": 0.85,
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(so_wrong_order["passed"])
        self.assertLessEqual(so_wrong_order["total_score"], 58)

        status, so_bad_dir = self._post("/api/writing/score", {
            "kind": "stroke_order",
            "hanzi": "对",
            "total_strokes": 5,
            "completed_strokes": 5,
            "order_errors": 0,
            "direction_errors": 2,
            "shape_accuracy": 0.85,
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(so_bad_dir["passed"])
        self.assertLessEqual(so_bad_dir["total_score"], 58)

        status, sent_frag = self._post("/api/writing/score", {
            "kind": "sentence",
            "keyword": "安排",
            "text": "我安排",
            "log_attempt": False,
        })
        self.assertEqual(status, 200)
        self.assertFalse(sent_frag["passed"])
        self.assertLessEqual(sent_frag["total_score"], 45)

        # 4. Stroke-order dataset integrity (Make Me a Hanzi)
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        strokes_path = os.path.join(root_dir, "static", "data", "strokes.json")
        self.assertTrue(os.path.exists(strokes_path))
        with open(strokes_path, encoding="utf-8") as f:
            strokes_data = json.load(f)
        self.assertGreaterEqual(len(strokes_data), 150)
        for sample_ch in ["十", "人", "三", "好", "问", "国", "小"]:
            self.assertIn(sample_ch, strokes_data)
            self.assertGreater(len(strokes_data[sample_ch]["s"]), 0)


if __name__ == "__main__":
    unittest.main()
