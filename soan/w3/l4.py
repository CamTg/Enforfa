import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w3-l4", "Âm /f/ cuối từ",
    "Hết bài này, bạn đọc đủ âm /f/ cuối của half và off, nghe ra half với have, và đọc đủ hai âm cuối của twelve.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và mười từ xếp theo âm cuối",
    realTask="Hôm nay, bạn tìm một biển giảm giá có chữ OFF, trong cửa hàng hoặc trên một tờ quảng cáo, rồi đọc to biển ấy và giữ đủ âm /f/ ở cuối.",
    canDo=["Đọc đủ âm /f/ ở cuối half, off.", "Nghe ra half với have, safe với save.", "Hiểu và nói được It's half off."],
)

dlg = L.dialogue("Giảm nửa giá", [
    ("minh", "d1", "Nice bag!", [("Nice bag!", "túi đẹp đấy!")], "Túi đẹp đấy!"),
    ("lan", "d2", "Thanks. It's half off.", [("Thanks.", "cảm ơn."), ("It's", "nó đang"), ("half off.", "giảm nửa giá.")], "Cảm ơn. Nó đang giảm nửa giá."),
    ("minh", "d3", "Half off?", [("Half off?", "giảm nửa giá à?")], "Giảm nửa giá à?"),
    ("lan", "d4", "Yes. It's twelve dollars.", [("Yes.", "ừ."), ("It's", "giá là"), ("twelve dollars.", "mười hai đô.")], "Ừ. Giá là mười hai đô."),
])
L.audio["d3"]["contour"] = "rise"

GROUPS = [
    ("/f/", [("half", "/hæf/ · một nửa"), ("off", "/ɔːf/ · giảm; tắt"), ("safe", "/seɪf/ · an toàn"), ("wife", "/waɪf/ · vợ")]),
    ("/v/", [("five", "/faɪv/ · số năm"), ("have", "/hæv/ · có"), ("twelve", "/twɛlv/ · số mười hai")]),
    ("/l/", [("total", "/ˈtoʊtəl/ · tổng cộng"), ("bill", "/bɪl/ · tờ tiền; hóa đơn"), ("call", "/kɔːl/ · gọi điện")]),
]
for _, ws in GROUPS:
    for w, _ in ws:
        L.word(w, vary=w in ("half", "have", "safe"))
L.word("save", vary=True)
L.word("of")
L.pair("p_half", "half", "have")
L.pair("p_safe", "safe", "save")

def wordlist(title, groups):
    return {"type": "listen", "pass": 1, "title": title, "layout": "list",
            "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": vi, "audio": w}]} for _, ws in groups for w, vi in ws]}

L.part("nghe", "Nghe", [
    text("Giảm nửa giá", "Minh khen cái túi mới của Lan. Bạn nghe đoạn hội thoại ba lượt, rồi nghe mười từ xếp theo âm cuối. Khi nghe, bạn để ý âm đứng cuối mỗi từ."),
    *dlg,
    wordlist("Âm cuối /f/", GROUPS[:1]),
    wordlist("Ôn âm cuối /v/ và /l/", GROUPS[1:]),
])

L.say("half_off", "half off", "lan")
L.say("five_off", "five dollars off", "lan")
L.say("five_bill", "a five-dollar bill", "lan")
L.part("hoc", "Học", [
    text("Âm /f/ ở cuối từ",
         "Tiếng Việt có âm /f/ ở đầu âm tiết, như trong \"phở\", nhưng không có ở cuối. Vì vậy người Việt hay bỏ âm này: half thành \"ha\", off thành \"o\".",
         "Để đọc /f/, răng trên chạm nhẹ môi dưới và bạn thổi hơi ra. Ở cuối từ, bạn giữ tiếng gió ấy cho tới khi nghe rõ: {{half}}, {{off}}, {{safe}}, {{wife}}."),
    text("/f/ và /v/",
         "/f/ và /v/ đặt môi và răng giống nhau. /v/ có rung ở cổ họng, còn /f/ chỉ có hơi. Bạn nghe liền từng cặp: {{p_half}} {{p_safe}}",
         "Như với bed và bet ở tuần 2, nguyên âm đứng trước /v/ đọc dài hơn nguyên âm đứng trước /f/."),
    text("Chữ viết và cách đọc",
         "{{half}} viết có chữ l, nhưng chữ l ấy không được đọc.",
         "{{off}} kết thúc bằng /f/. Còn {{of|của}}, viết chỉ khác một chữ f, lại kết thúc bằng /v/."),
    text("half off",
         "{{half_off|giảm nửa giá}} là cụm bạn sẽ thấy trên biển giảm giá. Hai âm /f/ đứng cuối hai từ liền nhau, và bạn đọc đủ cả hai.",
         "Đứng sau một số tiền, off nghĩa là giảm chừng ấy: {{five_off|giảm năm đô}}."),
    text("Ôn /v/ và /l/ cuối",
         "Hai âm cuối này bạn đã luyện ở tuần 2. Tuần này chúng nằm trong những từ về tiền: {{five}}, {{total}}, {{bill}}.",
         "{{twelve}} kết thúc bằng hai âm liền nhau, /l/ rồi /v/. Bạn đưa đầu lưỡi lên cho /l/, rồi để răng trên chạm môi dưới cho /v/."),
    text("bill",
         "{{bill}} có hai nghĩa hay gặp. Nghĩa thứ nhất là tờ tiền giấy: {{five_bill|một tờ năm đô}}.",
         "Nghĩa thứ hai là hóa đơn phải trả, như hóa đơn tiền điện."),
])

for w in ("thirteen", "thirty", "fifteen", "fifty", "bag", "back", "leave", "live"):
    L.word(w, vary=True)
L.say("its_half_off", "It's half off.", "lan")
L.say("its_half_off__2", "It's half off.", "minh")
L.say("its_half_off__3", "It's half off.", "staff")
HEAR = "Nghe một số rồi chọn số bạn vừa nghe."
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
F = "kết thúc bằng /f/: chỉ có hơi, không rung"
V = "kết thúc bằng /v/: có rung, và nguyên âm dài hơn"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới /f/ và /v/", "Bốn câu đầu ôn lại các cặp số của bài 2 và hai cặp từ của tuần 1, tuần 2. Sau đó là các cặp từ của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(HEAR, ["13", "30"], 0, audio="thirteen", row=True, vary=True, explain="thirteen là 13: có âm /n/ ở cuối và đuôi dài.", review=["w3-l2/13-30"]),
    choose(HEAR, ["15", "50"], 1, audio="fifty", row=True, vary=True, explain="fifty là 50: đuôi ngắn, không có /n/.", review=["w3-l2/50", "w3-l2/13-30"]),
    choose(WORD, ["bag", "back"], 1, audio="back", row=True, vary=True, explain="back có nguyên âm ngắn hơn và kết thúc bằng /k/.", review=["w2-l2/bag"]),
    choose(WORD, ["leave", "live"], 1, audio="live", row=True, vary=True, explain="live có âm /ɪ/ ngắn.", review=["w1-l4/live"]),
    choose(WORD, ["half", "have"], 0, audio="half", row=True, vary=True, explain=f"half {F}.", review=["w3-l4/half"]),
    choose(WORD, ["half", "have"], 1, audio="have", row=True, vary=True, explain=f"have {V}.", review=["w3-l4/half"]),
    choose(WORD, ["safe", "save"], 0, audio="safe", row=True, vary=True, explain=f"safe {F}."),
    choose(WORD, ["safe", "save"], 1, audio="save", row=True, vary=True, explain=f"save {V}."),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 1, audio=["half", "have"], row=True, vary=True, explain="Từ đầu là half, từ sau là have."),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 0, audio=["safe", "safe"], row=True, vary=True, explain="Cả hai lần đều là safe."),
    choose("Nghe câu dưới đây. Câu ấy nghĩa là gì?", ["Nó đang giảm nửa giá.", "Nó có một nửa.", "Nó đã tắt."], 0, audio="its_half_off", vary=True,
           explain="It's half off nghĩa là món ấy đang giảm nửa giá.", review=["w3-l4/half-off"]),
])

L.say("m_f", "half, off, safe, wife.", "lan")
L.say("m_vl", "five, twelve, total, bill.", "lan")
L.say("m_12", "It's twelve dollars.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm từ theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("f", "Đọc nhóm từ có âm cuối /f/.", "m_f", "half, off, safe, wife", focus="Nghe xem cuối mỗi từ có tiếng gió của /f/ không.", check=False),
    speak("vl", "Đọc nhóm từ ôn âm cuối /v/ và /l/.", "m_vl", "five, twelve, total, bill", focus="Nghe xem twelve có đủ /l/ rồi /v/ ở cuối không.", check=False),
    speak("halfoff", "Nói rằng món đồ đang giảm nửa giá.", "its_half_off", "It's half off.", focus="Nghe xem bạn có đọc đủ cả hai âm /f/ không."),
    speak("twelve", "Nói giá của món đồ: mười hai đô.", "m_12", "It's twelve dollars.", focus="Nghe xem cuối twelve có âm /v/ không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("half", "half", prompt=W, vary=True, review=["w3-l4/half"]),
    dictation("off", "off", prompt=W, review=["w3-l4/off"]),
    dictation("twelve", "twelve", prompt=W, review=["w3-l1/12"]),
    dictation("its_half_off", "It's half off.", review=["w3-l4/half-off"]),
])

for id, en, vi, a in [
    ("half", "half", "một nửa /hæf/ (chữ l không đọc)", "half"), ("off", "off", "giảm; tắt /ɔːf/", "off"),
    ("half-off", "half off", "giảm nửa giá", "half_off"), ("of", "of", "của /əv/ (chữ f đọc là /v/)", "of"),
    ("bill", "bill", "tờ tiền giấy; hóa đơn /bɪl/", "bill"), ("total", "total", "tổng cộng /ˈtoʊtəl/", "total"),
    ("five-off", "five dollars off", "giảm năm đô", "five_off"),
]:
    L.card(id, en, vi, a)
L.save()
