import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l2", "Âm /ð/ giữa từ: mother, father, brother",
    "Hết bài này, bạn đọc được âm /ð/ trong mother, father, brother, nghe ra day với they, và biết thêm bốn từ về người thân.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, sáu từ có âm /ð/ và ba cặp từ",
    realTask="Hôm nay, bạn nói to tên gọi tiếng Anh của bố, mẹ và anh chị em mình, mỗi từ năm lần, trước gương. Bạn nhìn xem đầu lưỡi có ló ra giữa hai hàm răng ở âm /ð/ không.",
    canDo=["Đọc âm /ð/ trong mother, father, brother.", "Nghe ra day với they, den với then.", "Nói This is my mother. và This is my brother."],
)

dlg = L.dialogue("Bố mẹ và anh trai", [
    ("minh", "d1", "Who's this?", [("Who's", "ai"), ("this?", "đây?")], "Đây là ai?"),
    ("lan", "d2", "This is my mother, and this is my father.", [("This is", "đây là"), ("my mother,", "mẹ tôi,"), ("and this is", "còn đây là"), ("my father.", "bố tôi.")], "Đây là mẹ tôi, còn đây là bố tôi."),
    ("minh", "d3", "And this is your brother?", [("And this is", "còn đây là"), ("your brother?", "anh trai bạn à?")], "Còn đây là anh trai bạn à?"),
    ("lan", "d4", "Yes. They live in Vietnam.", [("Yes.", "ừ."), ("They live", "họ sống"), ("in Vietnam.", "ở Việt Nam.")], "Ừ. Họ sống ở Việt Nam."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

WORDS = [("mother", "/ˈmʌðər/ · mẹ"), ("father", "/ˈfɑːðər/ · bố"), ("brother", "/ˈbrʌðər/ · anh trai, em trai"), ("grandmother", "/ˈɡrænmʌðər/ · bà"), ("grandfather", "/ˈɡrænfɑːðər/ · ông"), ("together", "/təˈɡɛðər/ · cùng nhau")]
PAIRS = [("day", "they"), ("den", "then"), ("dare", "there")]
for w, _ in WORDS:
    L.word(w, vary=w in ("mother", "father", "brother"))
L.word("sister")
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b)
for w in ("this", "that"):
    L.word(w)

L.part("nghe", "Nghe", [
    text("Thêm người trong ảnh", "Lan cho Minh xem một tấm ảnh nữa. Bạn nghe đoạn hội thoại ba lượt, rồi nghe sáu từ có âm /ð/ ở giữa và ba cặp từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Sáu từ có âm /ð/ ở giữa", "layout": "list",
     "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": vi, "audio": w}]} for w, vi in WORDS]},
    {"type": "listen", "pass": 1, "title": "Ba cặp /d/ và /ð/", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/d/", "audio": a}, {"en": b, "vi": "/ð/", "audio": b}]} for a, b in PAIRS]},
])

L.say("they_live", "They live in Vietnam.", "lan")
L.say("my_mother", "This is my mother.", "lan")
L.say("my_brother", "This is my brother.", "lan")
L.part("hoc", "Học", [
    text("Âm /ð/ bạn đã gặp",
         "Ở tuần 1 bạn đã gặp /ð/ ở đầu {{this}} và {{that}}. Trong các từ về gia đình, âm ấy nằm ở giữa từ: {{mother}}, {{father}}, {{brother}}.",
         "Chữ viết của nó luôn là th. Cùng hai chữ th ấy, trong three và fourth lại là /θ/, không rung. /ð/ thì có rung ở cổ họng."),
    text("Cách đọc",
         "Bạn đặt đầu lưỡi giữa hai hàm răng, để hơi đi qua và cho cổ họng rung. Đặt tay lên cổ, bạn thấy rung suốt lúc đọc /ð/.",
         "Ở giữa từ, lưỡi chỉ chạm răng rất nhanh rồi rút về để đọc âm tiếp theo: mo-ther, fa-ther, bro-ther. Cả ba từ nhấn ở âm tiết đầu."),
    text("/ð/ và /d/",
         "Người Việt hay thay /ð/ bằng /d/, vì đó là âm gần nhất. Với /d/, đầu lưỡi chặn hẳn hơi lại sau răng rồi bật ra. Với /ð/, hơi vẫn đi qua liên tục.",
         "Bạn nghe liền từng cặp: {{p_day}} {{p_den}} {{p_dare}}",
         "Trong câu, đổi /ð/ thành /d/ ít khi làm người nghe hiểu sai, nên bạn không cần lo quá. Bạn tập để nghe ra âm này và nói được nó trong những từ về gia đình."),
    text("Thêm từ về người thân",
         "{{mother|mẹ}} và {{father|bố}}; {{brother|anh trai hoặc em trai}} và {{sister|chị gái hoặc em gái}}. Ông bà là {{grandfather}} và {{grandmother}}.",
         "Tiếng Anh không có từ riêng cho anh và em. Muốn nói rõ, người ta thêm older (lớn hơn) hoặc younger (nhỏ hơn) ở trước; phần đó bạn sẽ học sau."),
    text("they",
         "{{they|họ}} dùng để nói về hai người trở lên: {{they_live|Họ sống ở Việt Nam.}}"),
])

for w in ("top", "stop", "four", "fourth", "late", "let", "thirteen", "thirty"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới /d/ và /ð/", "Bốn câu đầu ôn lại các cặp của những tuần trước. Sau đó là các cặp của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["top", "stop"], 0, audio="top", row=True, vary=True, explain="top bắt đầu thẳng bằng /t/.", review=["w6-l2/stop"]),
    choose(WORD, ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain="fourth có âm /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose(WORD, ["late", "let"], 1, audio="let", row=True, vary=True, explain="let có âm /ɛ/ ngắn.", review=["w4-l2/let"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["13", "30"], 0, audio="thirteen", row=True, vary=True, explain="thirteen là 13: có âm /n/ ở cuối.", review=["w3-l2/13-30"]),
    choose(WORD, ["day", "they"], 1, audio="they", row=True, vary=True, explain="they bắt đầu bằng /ð/: hơi đi qua liên tục.", review=["w7-l2/they"]),
    choose(WORD, ["day", "they"], 0, audio="day", row=True, vary=True, explain="day bắt đầu bằng /d/: hơi bị chặn rồi bật ra.", review=["w4-l2/day"]),
    choose(WORD, ["den", "then"], 1, audio="then", row=True, vary=True, explain="then bắt đầu bằng /ð/."),
    choose(WORD, ["dare", "there"], 0, audio="dare", row=True, vary=True, explain="dare bắt đầu bằng /d/."),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["mẹ", "bố", "anh trai, em trai"], 2, audio="brother", row=True, vary=True, explain="brother là anh trai hoặc em trai.", review=["w7-l2/brother"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["bà", "ông", "mẹ"], 0, audio="grandmother", row=True, explain="grandmother là bà.", review=["w7-l2/grandmother"]),
    choose("Chị gái của bạn, tiếng Anh gọi là gì?", ["my sister", "my brother", "my daughter"], 0, row=True, explain="sister là chị gái hoặc em gái.", review=["w7-l2/sister"]),
])

L.say("m_a", "mother, father, brother.", "lan")
L.seq("m_b", ["this", "that", "they", "there"])
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("a", "Đọc ba từ có âm /ð/ ở giữa.", "m_a", "mother, father, brother", focus="Nghe xem giữa mỗi từ là /ð/, có hơi đi qua, hay bạn đã đọc thành /d/.", check=False),
    speak("b", "Đọc bốn từ có âm /ð/ ở đầu.", "m_b", "this, that, they, there", focus="Nghe xem đầu mỗi từ có rung không.", check=False),
    speak("mother", "Giới thiệu mẹ của bạn.", "my_mother", "This is my mother.", focus="Nghe xem this và mother có âm /ð/ không."),
    speak("brother", "Giới thiệu anh trai hoặc em trai của bạn. Nếu không có, bạn đọc theo mẫu.", "my_brother", "This is my brother.", focus="Nghe xem đầu brother có đủ /b/ rồi /r/ không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("mother", "mother", prompt=W, vary=True, review=["w7-l2/mother"]),
    dictation("father", "father", prompt=W, vary=True, review=["w7-l2/father"]),
    dictation("brother", "brother", prompt=W, vary=True, review=["w7-l2/brother"]),
    dictation("they_live", "They live in Vietnam.", review=["w7-l2/they"]),
])

for id, en, vi, a in [
    ("mother", "mother", "mẹ /ˈmʌðər/", "mother"), ("father", "father", "bố /ˈfɑːðər/", "father"), ("brother", "brother", "anh trai, em trai /ˈbrʌðər/", "brother"),
    ("sister", "sister", "chị gái, em gái /ˈsɪstər/", "sister"), ("grandmother", "grandmother", "bà", "grandmother"), ("grandfather", "grandfather", "ông", "grandfather"),
    ("they", "they", "họ (hai người trở lên) /ðeɪ/", "they"), ("they-live", "They live in Vietnam.", "Họ sống ở Việt Nam.", "they_live"),
]:
    L.card(id, en, vi, a)
L.save()
