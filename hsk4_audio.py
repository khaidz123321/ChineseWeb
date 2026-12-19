"""
Official 《HSK标准教程 4上》 (Giáo trình chuẩn HSK 4 · Tập 1) Studio MP3 Audio Map
Source: Internet Archive verified public collections (HTTP 200, audio/mpeg, ACAO: *)
  - Textbook 课文一~五 (50 real studio recordings): https://archive.org/download/hsk4-baihoc/HSK4BH{unit:02d}-{k}.mp3
  - Workbook 听力 Part 1–3 (30 real studio recordings): https://archive.org/download/h4baitap/H4BT{unit:02d}-{part}.mp3
"""

from hsk4_wb_listening import get_track_questions

TEXTBOOK_AUDIO_BASE = "https://archive.org/download/hsk4-baihoc"
WORKBOOK_AUDIO_BASE = "https://archive.org/download/h4baitap"


def textbook_track_url(unit_no: int, kewen_no: int) -> str:
    """Return official MP3 URL for Unit `unit_no` (1..10), Text `kewen_no` (1..5)."""
    return f"{TEXTBOOK_AUDIO_BASE}/HSK4BH{unit_no:02d}-{kewen_no}.mp3"


def workbook_track_url(unit_no: int, part_no: int) -> str:
    """Return official MP3 URL for Unit `unit_no` (1..10), Workbook Listening Part `part_no` (1..3)."""
    return f"{WORKBOOK_AUDIO_BASE}/H4BT{unit_no:02d}-{part_no}.mp3"


def get_unit_workbook_audio(unit_no: int) -> list[dict]:
    return [
        {
            "unit_no": unit_no,
            "part": 1,
            "title_zh": f"第{unit_no}课 练习册听力 · 第一部分（判断对错）",
            "title_vi": f"Bài {unit_no} · Nghe Sách bài tập — Phần 1 (Đúng hay Sai · 第1–5题)",
            "desc_zh": "原版真人录音：请听录音，判断下列句子与内容是否一致。",
            "desc_vi": "Bản thu âm gốc Sách bài tập (không dùng giọng AI): nghe từng câu và chọn Đúng (√) hoặc Sai (×).",
            "audio_url": workbook_track_url(unit_no, 1),
            "questions": get_track_questions(unit_no, 1),
        },
        {
            "unit_no": unit_no,
            "part": 2,
            "title_zh": f"第{unit_no}课 练习册听力 · 第二部分（短对话）",
            "title_vi": f"Bài {unit_no} · Nghe Sách bài tập — Phần 2 (Hội thoại ngắn · 第6–12题)",
            "desc_zh": "原版真人录音：每题一段男女短对话及提问，请听录音选择正确答案。",
            "desc_vi": "Bản thu âm gốc Sách bài tập (không dùng giọng AI): mỗi câu là 1 hội thoại ngắn nam–nữ và 1 câu hỏi.",
            "audio_url": workbook_track_url(unit_no, 2),
            "questions": get_track_questions(unit_no, 2),
        },
        {
            "unit_no": unit_no,
            "part": 3,
            "title_zh": f"第{unit_no}课 练习册听力 · 第三部分（长对话与短文）",
            "title_vi": f"Bài {unit_no} · Nghe Sách bài tập — Phần 3 (Hội thoại dài & Đoạn văn · 第13–22题)",
            "desc_zh": "原版真人录音：请听较长对话和短文，理解大意与细节信息。",
            "desc_vi": "Bản thu âm gốc Sách bài tập (không dùng giọng AI): nghe hội thoại dài và đoạn văn theo đúng đề in trong sách.",
            "audio_url": workbook_track_url(unit_no, 3),
            "questions": get_track_questions(unit_no, 3),
        },
    ]
