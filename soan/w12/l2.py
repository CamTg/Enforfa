import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l2", "Ôn các âm của chặng 1, và cách đọc phiên âm",
    "Bài này gom lại những âm bạn đã tập trong mười một tuần, kèm ký hiệu phiên âm của từng âm. Hết bài, bạn nhìn phiên âm của một từ trong từ điển và biết từ ấy có âm nào, nhấn ở đâu.",
    ["doc", "lan", "minh"],
    listenNote="Ba cặp nguyên âm và bảy cặp phụ âm, đều là các cặp bạn đã học",
    realTask="Hôm nay, bạn tra một từ mới bất kỳ trong một từ điển Anh Việt trên điện thoại, tìm dòng phiên âm nằm giữa hai dấu gạch chéo, rồi chỉ ra dấu nhấn và ít nhất một ký hiệu bạn đã học trong bài này.",
    canDo=["Nhận ra mười hai ký hiệu phiên âm đã học.", "Tìm dấu nhấn ˈ trong phiên âm của một từ.", "Nghe ra các cặp âm đã học trong chặng 1."],
)

V = [("leave", "live", "/iː/", "/ɪ/"), ("late", "let", "/eɪ/", "/ɛ/"), ("bad", "bed", "/æ/", "/ɛ/")]
C = [("day", "they", "/d/", "/ð/"), ("ship", "chip", "/ʃ/", "/tʃ/"), ("light", "night", "/l/", "/n/"), ("ice", "eyes", "/s/", "/z/"),
     ("bag", "back", "/ɡ/", "/k/"), ("four", "fourth", "không có /θ/", "/θ/"), ("top", "stop", "/t/", "/st/")]
for a, b, _, _ in V + C:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b, voice="af_sarah" if a in ("bad", "late") else None)
for w in ("think", "this", "she", "chair", "job", "his", "doctor", "three", "thirteen", "thirty"):
    L.word(w)

def block(title, rows):
    return {"type": "listen", "pass": 1, "title": title, "layout": "pairs",
            "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": x, "audio": a}, {"en": b, "vi": y, "audio": b}]} for a, b, x, y in rows]}

L.part("nghe", "Nghe", [
    text("Mười cặp âm của chặng 1", "Đây là những cặp bạn đã tập ở các bài phát âm từ tuần 1 tới tuần 10. Dưới mỗi từ là ký hiệu phiên âm của âm cần để ý.",
         "Ở mỗi cặp, bạn bấm Nghe cả đoạn để nghe theo thứ tự A, B, A, B."),
    block("Ba cặp nguyên âm", V),
    block("Bảy cặp phụ âm", C),
])

L.part("hoc", "Học", [
    text("Phiên âm để làm gì",
         "Chữ viết tiếng Anh không cho biết chắc cách đọc: chữ a trong late, bad và father là ba âm khác nhau. Vì vậy từ điển ghi thêm phiên âm, nằm giữa hai dấu gạch chéo, mỗi ký hiệu là đúng một âm.",
         "Bạn không cần thuộc cả bảng ký hiệu. Biết mười hai ký hiệu dưới đây là bạn đã đọc được phần khó nhất của phiên âm, vì những ký hiệu còn lại hầu hết trông giống chữ cái thường và đọc như bạn đoán."),
    text("Năm ký hiệu nguyên âm",
         "/iː/ là âm dài trong {{leave}}. Dấu ː cho biết âm kéo dài. /ɪ/ là âm ngắn trong {{live}}.",
         "/eɪ/ là âm trong {{late}}, miệng khép dần lại. /ɛ/ là âm trong {{let}} và {{bed}}. /æ/ là âm trong {{bad}}, miệng mở rộng.",
         "Thêm một ký hiệu bạn gặp ở khắp nơi: /ə/, âm ngắn và mờ trong những âm tiết không nhấn, như âm tiết sau của {{doctor}}."),
    text("Sáu ký hiệu phụ âm",
         "/θ/ là âm th không rung trong {{think}} và {{three}}. /ð/ là âm th có rung trong {{this}}.",
         "/ʃ/ là âm đầu của {{she}}. /tʃ/ là âm đầu của {{chair}}. /dʒ/ là âm đầu của {{job}}.",
         "/z/ là âm cuối của {{his}}, dù chữ viết là s."),
    text("Dấu nhấn",
         "Dấu ˈ đứng ngay trước âm tiết được nhấn. Phiên âm của doctor là /ˈdɑːktər/: dấu nhấn đứng đầu, nên bạn nhấn DOC.",
         "Phiên âm của thirteen là /ˌθɜːrˈtiːn/, dấu nhấn đứng trước teen: {{thirteen}}. Phiên âm của thirty là /ˈθɜːrti/, dấu nhấn đứng đầu: {{thirty}}.",
         "Chỉ cần nhìn dấu này, bạn đã tránh được lỗi nhấn sai âm tiết, là lỗi làm người nghe khó hiểu nhất."),
    text("Cách dùng khi tự học",
         "Khi gặp một từ mới, bạn làm ba việc: bấm nghe từ điển đọc, nhìn phiên âm để tìm dấu nhấn, rồi tìm xem trong từ có âm nào thuộc mười hai ký hiệu này không.",
         "Các từ điển ghi hơi khác nhau ở vài nguyên âm. Chẳng hạn âm /ɛ/ của bed được nhiều từ điển ghi là /e/. Bạn chọn một từ điển và dùng quen cách ghi của nó."),
])

WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
SYM = "Ký hiệu này là âm của từ nào?"
L.part("luyen", "Luyện", [
    text("Nghe, rồi đọc ký hiệu", "Tám câu đầu là nghe và chọn từ. Sáu câu sau, bạn nhìn ký hiệu phiên âm và chọn từ có âm ấy.",
         "Mỗi lần mở một câu nghe, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["leave", "live"], 1, audio="live", row=True, vary=True, explain="live có âm /ɪ/ ngắn.", review=["w1-l4/live"]),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain="late có âm /eɪ/.", review=["w4-l2/late"]),
    choose(WORD, ["bad", "bed"], 0, audio="bad", row=True, vary=True, explain="bad có âm /æ/: miệng mở rộng.", review=["w9-l2/bad"]),
    choose(WORD, ["day", "they"], 1, audio="they", row=True, vary=True, explain="they bắt đầu bằng /ð/.", review=["w7-l2/they"]),
    choose(WORD, ["ship", "chip"], 0, audio="ship", row=True, vary=True, explain="ship bắt đầu bằng /ʃ/, không có cú chặn ở đầu.", review=["w2-l4/she"]),
    choose(WORD, ["ice", "eyes"], 0, audio="ice", row=True, vary=True, explain="ice kết thúc bằng /s/.", review=["w7-l4/eyes"]),
    choose(WORD, ["bag", "back"], 0, audio="bag", row=True, vary=True, explain="bag: nguyên âm dài, kết thúc bằng /ɡ/.", review=["w10-l4/bag"]),
    choose(WORD, ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain="fourth có /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose(SYM, ["she", "chair", "job"], 0, tag="/ʃ/", row=True, explain="/ʃ/ là âm đầu của she.", review=["w12-l2/sh-ch-j"]),
    choose(SYM, ["think", "this"], 1, tag="/ð/", row=True, explain="/ð/ là âm th có rung, như trong this.", review=["w12-l2/th"]),
    choose(SYM, ["bed", "bad", "late"], 1, tag="/æ/", row=True, explain="/æ/ là âm trong bad.", review=["w12-l2/vowels"]),
    choose(SYM, ["live", "leave"], 1, tag="/iː/", row=True, explain="Dấu ː cho biết âm dài: leave.", review=["w12-l2/vowels"]),
    choose("Theo phiên âm này, từ được nhấn ở âm tiết nào?", ["Âm tiết đầu", "Âm tiết sau"], 0, tag="/ˈdɑːktər/", row=True, explain="Dấu ˈ đứng trước âm tiết đầu: DOC-tor.", review=["w12-l2/stress"]),
    choose("Phiên âm này là của số nào?", ["13", "30"], 0, tag="/ˌθɜːrˈtiːn/", row=True, explain="Dấu nhấn đứng trước teen, và cuối từ có /n/: thirteen.", review=["w12-l2/stress", "w3-l2/13-30"]),
])

L.seq("m_v", ["leave", "live", "late", "let"])
L.seq("m_v2", ["bad", "bed"], voice="af_sarah")
L.seq("m_c", ["think", "this", "she", "chair", "job"])
L.seq("m_f", ["his", "eyes", "bag", "fourth", "stop"])
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("v", "Đọc bốn từ, hai cặp nguyên âm.", "m_v", "leave, live, late, let", focus="Nghe xem leave có dài hơn live, và late có khác let không.", check=False),
    speak("v2", "Đọc cặp /æ/ và /ɛ/.", "m_v2", "bad, bed", focus="Nghe xem miệng bạn có mở rộng hơn ở bad không.", check=False),
    speak("c", "Đọc năm từ có các âm đầu khó.", "m_c", "think, this, she, chair, job", focus="Nghe xem think và this có âm th, còn she và chair có khác nhau không.", check=False),
    speak("f", "Đọc năm từ có âm cuối và cụm phụ âm.", "m_f", "his, eyes, bag, fourth, stop", focus="Nghe xem cuối mỗi từ có đủ âm không.", check=False),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("live", "live", prompt=W, vary=True, review=["w1-l4/live"]),
    dictation("bad", "bad", prompt=W, vary=True, review=["w9-l2/bad"]),
    dictation("they", "they", prompt=W, vary=True, review=["w7-l2/they"]),
    dictation("fourth", "fourth", prompt=W, vary=True, review=["w5-l2/4th"]),
])

L.seq("c_th", ["think", "this"])
for id, en, vi, a in [
    ("vowels", "/iː/ leave · /ɪ/ live · /eɪ/ late · /ɛ/ let · /æ/ bad", "Năm ký hiệu nguyên âm của chặng 1.", "m_v"),
    ("th", "/θ/ think · /ð/ this", "Hai âm th: không rung và có rung.", "c_th"),
    ("sh-ch-j", "/ʃ/ she · /tʃ/ chair · /dʒ/ job", "Ba âm xì.", "m_c"),
    ("stress", "/ˈdɑːktər/", "Dấu ˈ đứng trước âm tiết được nhấn: DOC-tor.", "doctor"),
]:
    L.card(id, en, vi, a)
L.save()
