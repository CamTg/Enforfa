import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import clock as say_time

L = Lesson(
    "w4-l4", "Seven fifteen hay seven fifty?",
    "Hết bài này, bạn nghe ra seven fifteen với seven fifty khi người ta nói giờ, hỏi lại được khi chưa chắc, và đọc đủ âm cuối của close, closed, o'clock.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, ba cặp giờ dễ lẫn và sáu từ có âm cuối cần giữ",
    realTask="Hôm nay, mỗi lần nghe một giờ có fifteen hoặc fifty, thirteen hoặc thirty, bạn nhắc lại giờ ấy và thêm hai chữ số, như Seven fifteen. One five? Bạn làm vậy cả khi đã nghe rõ, để thành thói quen.",
    canDo=["Nghe ra 7:15 với 7:50, 8:13 với 8:30.", "Hỏi lại: Seven fifteen or seven fifty?", "Đọc đủ âm cuối của close, closed, o'clock."],
)

dlg = L.dialogue("Xe buýt mấy giờ", [
    ("minh", "d1", "What time is the bus?", [("What time", "mấy giờ"), ("is the bus?", "xe buýt chạy?")], "Xe buýt mấy giờ chạy?"),
    ("lan", "d2", "It's at seven fifteen.", [("It's", "nó chạy"), ("at seven fifteen.", "lúc bảy giờ mười lăm.")], "Lúc bảy giờ mười lăm."),
    ("minh", "d3", "Seven fifteen or seven fifty?", [("Seven fifteen", "bảy giờ mười lăm"), ("or", "hay"), ("seven fifty?", "bảy giờ năm mươi?")], "Bảy giờ mười lăm hay bảy giờ năm mươi?"),
    ("lan", "d4", "Seven fifteen. One five.", [("Seven fifteen.", "bảy giờ mười lăm."), ("One five.", "một, năm.")], "Bảy giờ mười lăm. Một, năm."),
    ("minh", "d5", "OK. Thanks!", [("OK.", "được rồi."), ("Thanks!", "cảm ơn!")], "Được rồi. Cảm ơn!"),
])
L.audio["d1"]["contour"] = "fall"
for k, t in [("d2", "It's at seven fifteen."), ("d3", "Seven fifteen or seven fifty?"), ("d4", "Seven fifteen. One five.")]:
    L.audio[k]["ipa"] = teen_ipa(t)

TIMES = [((7, 15), (7, 50)), ((8, 13), (8, 30)), ((6, 14), (6, 40))]
def tid(h, m): return f"t{h}{m:02d}"
for a, b in TIMES:
    for h, m in (a, b):
        L.say(tid(h, m), say_time(h, m), "af_bella", teen=m < 20)
        L.say(tid(h, m) + "__2", say_time(h, m), "minh", teen=m < 20)
        L.say(tid(h, m) + "__3", say_time(h, m), "boss", teen=m < 20)
ENDS = [("close", "/kloʊz/ · đóng cửa"), ("closed", "/kloʊzd/ · đã đóng cửa"), ("open", "/ˈoʊpən/ · mở cửa"), ("o'clock", "/əˈklɑːk/ · giờ chẵn"), ("five", "/faɪv/ · số năm"), ("nine", "/naɪn/ · số chín")]
for w, _ in ENDS:
    L.word(w.replace("'", ""), w)

L.part("nghe", "Nghe", [
    text("Mười lăm hay năm mươi", "Minh hỏi giờ xe buýt và nghe chưa rõ số phút. Bạn nghe đoạn hội thoại ba lượt, rồi nghe ba cặp giờ dễ lẫn và sáu từ có âm cuối cần giữ."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Ba cặp giờ dễ lẫn", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": tid(*x), "chunks": [{"en": say_time(*x), "vi": f"{x[0]}:{x[1]:02d}", "audio": tid(*x)}]} for pair in TIMES for x in pair]},
    {"type": "listen", "pass": 1, "title": "Sáu từ có âm cuối cần giữ", "layout": "list",
     "lines": [{"speaker": "doc", "audio": w.replace("'", ""), "chunks": [{"en": w, "vi": vi, "audio": w.replace("'", "")}]} for w, vi in ENDS]},
])

L.say("ask", "Seven fifteen or seven fifty?", "lan", teen=True)
L.say("one_five", "One five?", "lan", contour="rise")
L.say("were_closed", "We're closed.", "lan")
L.say("we_close", "We close at nine.", "lan")
L.part("hoc", "Học", [
    text("Cặp số cũ, chỗ dùng mới",
         "Ở tuần 3 bạn đã luyện thirteen với thirty trong giá tiền. Với giờ, cặp này còn quan trọng hơn: nghe nhầm {{t715|7:15}} thành {{t750|7:50}} thì trễ xe buýt.",
         "Cách nghe vẫn như cũ. Số có teen có âm /n/ ở cuối và đuôi dài. Số tròn chục có đuôi ngắn và không có /n/."),
    text("Chỉ ba cặp là lẫn được",
         "Số phút không bao giờ quá 59. Vì vậy sau số giờ, bạn chỉ có thể lẫn ba cặp: thirteen với thirty, fourteen với forty, fifteen với fifty.",
         "Còn seven sixteen thì chắc chắn là 7:16, vì không có phút thứ 60."),
    text("Hỏi lại",
         "Bạn hỏi lại theo cách đã học, đọc cả hai giờ ra: {{ask|Bảy giờ mười lăm hay bảy giờ năm mươi?}}",
         "Một cách ngắn hơn là đọc hai chữ số của phút với giọng lên: {{one_five|Một, năm à?}}"),
    text("close và closed",
         "{{close}} kết thúc bằng /z/. {{closed|đã đóng cửa}} có thêm âm /d/ ngay sau /z/, và hai âm ấy đọc liền nhau, không chen nguyên âm vào giữa.",
         "Hai từ này cho hai nghĩa khác nhau: {{we_close|Chúng tôi đóng cửa lúc chín giờ.}} nói về giờ đóng cửa, còn {{were_closed|Chúng tôi đóng cửa rồi.}} nói rằng bây giờ không vào được."),
    text("Âm cuối trong các từ về giờ",
         "Bạn giữ đủ âm cuối của những từ hay dùng khi nói giờ: /k/ trong {{oclock}}, /v/ trong {{five}}, /n/ trong {{nine}} và {{open}}.",
         "Bỏ âm cuối thì five và nine nghe gần giống nhau, mà đó lại là hai giờ khác nhau."),
])

for w in ("late", "let", "wait", "wet", "sixteen", "sixty", "half", "have"):
    L.word(w, vary=True)
L.say("s715", "It's at seven fifteen.", "lan", teen=True)
L.say("s750", "It's at seven fifty.", "lan")
L.say("s830", "It's eight thirty.", "minh")
L.say("s813", "It's eight thirteen.", "minh", teen=True)
L.say("s640", "We open at six forty.", "boss")
L.say("s614", "We open at six fourteen.", "boss", teen=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
TIME = "Nghe một giờ rồi chọn đồng hồ đúng."
SENT = "Nghe một câu rồi chọn đồng hồ đúng."
TEEN = "có âm /n/ ở cuối và đuôi dài"
TY = "đuôi ngắn, không có /n/"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới các cặp giờ", "Bốn câu đầu ôn lại các cặp của bài 2 và của tuần 3. Sau đó là các cặp giờ của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["late", "let"], 1, audio="let", row=True, vary=True, explain="let có âm /ɛ/: ngắn, và miệng đứng yên.", review=["w4-l2/let"]),
    choose(WORD, ["wait", "wet"], 0, audio="wait", row=True, vary=True, explain="wait có âm /eɪ/: dài, và miệng khép dần lại.", review=["w4-l2/wait"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["16", "60"], 1, audio="sixty", row=True, vary=True, explain=f"sixty là 60: {TY}.", review=["w3-l2/60", "w3-l2/13-30"]),
    choose(WORD, ["half", "have"], 0, audio="half", row=True, vary=True, explain="half kết thúc bằng /f/: chỉ có hơi, không rung.", review=["w3-l4/half"]),
    choose(TIME, ["7:15", "7:50"], 0, audio="t715", row=True, tags=True, vary=True, explain=f"seven fifteen: fifteen {TEEN}.", review=["w4-l4/715-750"]),
    choose(TIME, ["7:15", "7:50"], 1, audio="t750", row=True, tags=True, vary=True, explain=f"seven fifty: fifty có {TY}.", review=["w4-l4/715-750"]),
    choose(TIME, ["8:13", "8:30"], 1, audio="t830", row=True, tags=True, vary=True, explain=f"eight thirty: thirty có {TY}.", review=["w4-l4/715-750", "w3-l2/13-30"]),
    choose(TIME, ["8:13", "8:30"], 0, audio="t813", row=True, tags=True, vary=True, explain=f"eight thirteen: thirteen {TEEN}.", review=["w4-l4/715-750", "w3-l2/13-30"]),
    choose(TIME, ["6:14", "6:40"], 1, audio="t640", row=True, tags=True, vary=True, explain=f"six forty: forty có {TY}.", review=["w4-l4/715-750"]),
    choose(TIME, ["6:14", "6:40"], 0, audio="t614", row=True, tags=True, vary=True, explain=f"six fourteen: fourteen {TEEN}.", review=["w4-l4/715-750"]),
    choose(SENT, ["7:15", "7:50"], 1, audio="s750", row=True, tags=True, explain=f"It's at seven fifty: fifty có {TY}.", review=["w4-l4/715-750"]),
    choose(SENT, ["8:13", "8:30"], 0, audio="s813", row=True, tags=True, explain=f"It's eight thirteen: thirteen {TEEN}.", review=["w4-l4/715-750"]),
    choose(SENT, ["6:14", "6:40"], 1, audio="s640", row=True, tags=True, explain=f"We open at six forty: forty có {TY}.", review=["w4-l4/715-750"]),
    choose("Bạn nghe \"nine sixteen\". Đó là mấy giờ?", ["9:16", "9:60", "Chưa chắc, phải hỏi lại"], 0, row=True,
           explain="Số phút không quá 59, nên đây chỉ có thể là 9:16.", review=["w3-l1/16"]),
    choose("Nghe câu dưới đây. Câu ấy nghĩa là gì?", ["Bây giờ không vào được.", "Chín giờ thì đóng cửa.", "Bây giờ đang mở cửa."], 0, at=1, audio="were_closed",
           explain="We're closed: chúng tôi đóng cửa rồi.", review=["w4-l4/were-closed"]),
])

L.say("m_ends", "close, closed, open, o'clock.", "lan")
L.say("m_715", "It's at seven fifteen.", "lan", teen=True)
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("t715", "Nói giờ xe buýt: bảy giờ mười lăm.", "m_715", "It's at seven fifteen.", tag="7:15", focus="Nghe xem fifteen của bạn có âm /n/ ở cuối và đuôi dài không."),
    speak("ask", "Bạn nghe chưa rõ số phút. Bạn hỏi lại: bảy giờ mười lăm hay bảy giờ năm mươi?", "ask", "Seven fifteen or seven fifty?", ask="d2",
          focus="Nghe xem hai số phút của bạn có khác nhau rõ không: fifteen có /n/, fifty thì không."),
    speak("ends", "Đọc nhóm từ có âm cuối cần giữ.", "m_ends", "close, closed, open, o'clock", focus="Nghe xem closed có đủ /z/ rồi /d/ ở cuối không.", check=False),
    speak("closed", "Nói rằng cửa hàng đóng cửa rồi.", "were_closed", "We're closed.", focus="Nghe xem cuối closed có âm /d/ không."),
])

L.part("viet", "Viết", [
    clock("t750", "7:50", vary=True, review=["w4-l4/715-750"]),
    clock("t813", "8:13", vary=True, review=["w4-l4/715-750"]),
    clock("s640", "6:40", prompt="Nghe một câu rồi gõ lại giờ bằng chữ số.", review=["w4-l4/715-750"]),
    dictation("were_closed", "We're closed.", review=["w4-l4/were-closed"]),
])

for id, en, vi, a in [
    ("715-750", "seven fifteen, seven fifty", "7:15 và 7:50 (fifteen có /n/ ở cuối)", "t715"),
    ("ask", "Seven fifteen or seven fifty?", "Bảy giờ mười lăm hay bảy giờ năm mươi?", "ask"),
    ("one-five-q", "One five?", "Một, năm à? (đọc hai chữ số để kiểm tra)", "one_five"),
    ("what-time-bus", "What time is the bus?", "Xe buýt mấy giờ chạy?", "d1"),
    ("closed", "closed", "đã đóng cửa /kloʊzd/", "closed"),
    ("were-closed", "We're closed.", "Chúng tôi đóng cửa rồi.", "were_closed"),
    ("we-close", "We close at nine.", "Chúng tôi đóng cửa lúc chín giờ.", "we_close"),
]:
    L.card(id, en, vi, a)
L.save()
