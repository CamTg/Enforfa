import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w4-l2", "Hai âm /eɪ/ và /ɛ/",
    "Hết bài này, bạn nghe ra late với let, wait với wet, và đọc được âm /eɪ/ trong eight, late, wait, today.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, mười hai từ xếp theo hai âm, và sáu cặp từ",
    realTask="Hôm nay, bạn tìm quanh mình năm từ tiếng Anh có chữ a đi với e cuối từ, như late, sale, name, hoặc có ai, ay, như wait, day. Bạn đọc to từng từ và để ý miệng mình khép dần lại ở âm /eɪ/.",
    canDo=["Nghe ra late với let, wait với wet.", "Đọc âm /eɪ/ có hai phần trong eight, late, today.", "Nói được I'm late. và Wait!"],
)

dlg = L.dialogue("Tám giờ mười", [
    ("lan", "d1", "What time is it?", [("What time", "mấy giờ"), ("is it?", "rồi?")], "Mấy giờ rồi?"),
    ("minh", "d2", "It's eight ten.", [("It's", "bây giờ là"), ("eight ten.", "tám giờ mười.")], "Tám giờ mười rồi."),
    ("lan", "d3", "Oh no! I'm late.", [("Oh no!", "ôi không!"), ("I'm", "tôi bị"), ("late.", "trễ rồi.")], "Ôi không! Tôi trễ rồi."),
    ("minh", "d4", "Wait! Your bag!", [("Wait!", "khoan đã!"), ("Your bag!", "túi của bạn này!")], "Khoan đã! Túi của bạn này!"),
    ("lan", "d5", "Thanks. Bye!", [("Thanks.", "cảm ơn."), ("Bye!", "chào nhé!")], "Cảm ơn. Chào nhé!"),
])
L.audio["d1"]["contour"] = "fall"

GROUPS = [
    ("/eɪ/", [("eight", "/eɪt/ · số tám"), ("late", "/leɪt/ · trễ"), ("wait", "/weɪt/ · đợi"), ("day", "/deɪ/ · ngày"), ("today", "/təˈdeɪ/ · hôm nay"), ("sale", "/seɪl/ · đợt giảm giá")]),
    ("/ɛ/", [("ten", "/tɛn/ · số mười"), ("seven", "/ˈsɛvən/ · số bảy"), ("let", "/lɛt/ · để cho"), ("wet", "/wɛt/ · ướt"), ("when", "/wɛn/ · khi nào"), ("sell", "/sɛl/ · bán")]),
]
PAIRS = [("late", "let"), ("wait", "wet"), ("pain", "pen"), ("gate", "get"), ("taste", "test"), ("sale", "sell")]
for _, ws in GROUPS:
    for w, _ in ws:
        L.word(w)
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b)

def wordlist(title, group):
    return {"type": "listen", "pass": 1, "title": title, "layout": "list",
            "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": vi, "audio": w}]} for w, vi in group[1]]}

L.part("nghe", "Nghe", [
    text("Lan bị trễ", "Sáng nay Lan lại vội. Bạn nghe đoạn hội thoại ba lượt, rồi nghe mười hai từ xếp theo hai âm và sáu cặp từ. Khi nghe, bạn để ý nguyên âm ở giữa mỗi từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    *dlg,
    wordlist("Âm /eɪ/", GROUPS[0]),
    wordlist("Âm /ɛ/", GROUPS[1]),
    {"type": "listen", "pass": 1, "title": "Sáu cặp từ", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/eɪ/", "audio": a}, {"en": b, "vi": "/ɛ/", "audio": b}]} for a, b in PAIRS]},
])

L.say("im_late", "I'm late.", "lan")
L.say("wait_excl", "Wait!", "minh")
L.part("hoc", "Học", [
    text("Vì sao cặp âm này đáng luyện",
         "Nhiều từ chỉ khác nhau ở hai âm này: {{p_late}} {{p_wait}}",
         "Người Việt hay đọc cả hai thành một âm e ngắn, nên late nghe thành let, và người nghe phải đoán."),
    text("Âm /ɛ/",
         "/ɛ/ là một âm ngắn, miệng mở vừa và đứng yên từ đầu tới cuối: {{ten}}, {{seven}}, {{let}}, {{wet}}.",
         "Âm này gần với âm e của tiếng Việt, nên bạn đọc không khó."),
    text("Âm /eɪ/",
         "/eɪ/ có hai phần đọc liền nhau. Miệng bắt đầu ở vị trí gần /ɛ/ rồi khép dần lại và lưỡi nâng lên, về phía âm /ɪ/: {{eight}}, {{late}}, {{wait}}, {{day}}.",
         "Âm này dài hơn /ɛ/. Bạn đặt một ngón tay dưới cằm khi đọc late: cằm đi lên trong lúc đọc nguyên âm. Với let, cằm đứng yên."),
    text("Nhìn chữ để đoán âm",
         "/eɪ/ thường viết bằng chữ a có chữ e ở cuối từ, như {{late}}, {{gate}}, {{sale}}; bằng ai, như {{wait}}, {{pain}}; hoặc bằng ay, như {{day}}, {{today}}. {{eight}} là một cách viết ít gặp.",
         "/ɛ/ thường viết bằng một chữ e đứng giữa hai phụ âm: {{let}}, {{pen}}, {{test}}.",
         "Tên của chữ cái A cũng chính là âm /eɪ/."),
    text("Hai câu để dùng ngay",
         "{{im_late|Tôi trễ rồi.}} là câu bạn nói khi đến muộn. Khuôn câu là I'm cộng với một từ tả tình trạng của mình.",
         "{{wait_excl|Khoan đã!}} dùng để gọi ai dừng lại một chút."),
])

for w in ("thirteen", "thirty", "half", "have", "leave", "live", "she", "see"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
AY = "có âm /eɪ/: dài, và miệng khép dần lại"
EH = "có âm /ɛ/: ngắn, và miệng đứng yên"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới /eɪ/ và /ɛ/", "Bốn câu đầu ôn lại các cặp của ba tuần trước. Sau đó là các cặp từ của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["13", "30"], 1, audio="thirty", row=True, vary=True, explain="thirty là 30: đuôi ngắn, không có /n/.", review=["w3-l2/13-30"]),
    choose(WORD, ["half", "have"], 1, audio="have", row=True, vary=True, explain="have kết thúc bằng /v/: có rung, và nguyên âm dài hơn.", review=["w3-l4/half"]),
    choose(WORD, ["leave", "live"], 0, audio="leave", row=True, vary=True, explain="leave có âm /iː/ dài.", review=["w1-l4/leave"]),
    choose(WORD, ["see", "she"], 1, audio="she", row=True, vary=True, explain="she bắt đầu bằng /ʃ/.", review=["w2-l4/she"]),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain=f"late {AY}.", review=["w4-l2/late"]),
    choose(WORD, ["late", "let"], 1, audio="let", row=True, vary=True, explain=f"let {EH}.", review=["w4-l2/let"]),
    choose(WORD, ["wait", "wet"], 1, audio="wet", row=True, vary=True, explain=f"wet {EH}.", review=["w4-l2/wet"]),
    choose(WORD, ["wait", "wet"], 0, audio="wait", row=True, vary=True, explain=f"wait {AY}.", review=["w4-l2/wait"]),
    choose(WORD, ["pain", "pen"], 0, audio="pain", row=True, vary=True, explain=f"pain {AY}.", review=["w2-l1/pen"]),
    choose(WORD, ["gate", "get"], 1, audio="get", row=True, vary=True, explain=f"get {EH}."),
    choose(WORD, ["taste", "test"], 0, audio="taste", row=True, vary=True, explain=f"taste {AY}."),
    choose(WORD, ["sale", "sell"], 1, audio="sell", row=True, vary=True, explain=f"sell {EH}.", review=["w3-l6/sale"]),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 1, audio=["wait", "wet"], row=True, vary=True, explain="Từ đầu là wait, từ sau là wet."),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 0, audio=["late", "late"], row=True, vary=True, explain="Cả hai lần đều là late."),
])

L.say("m_ay", "eight, late, wait, today.", "lan")
L.say("m_eh", "ten, seven, let, wet.", "lan")
L.say("m_time", "It's eight ten.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm từ theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("ay", "Đọc nhóm từ có âm /eɪ/.", "m_ay", "eight, late, wait, today", focus="Nghe xem nguyên âm của bạn có hai phần, phần sau khép lại, hay chỉ là một âm e ngắn.", check=False),
    speak("eh", "Đọc nhóm từ có âm /ɛ/.", "m_eh", "ten, seven, let, wet", focus="Nghe xem các nguyên âm này có ngắn và gọn không.", check=False),
    speak("time", "Nói giờ: tám giờ mười. Câu này có cả hai âm.", "m_time", "It's eight ten.", tag="8:10", focus="Nghe xem eight và ten của bạn có hai nguyên âm khác nhau không."),
    speak("late", "Nói rằng bạn bị trễ.", "im_late", "I'm late.", focus="Nghe xem late có âm /eɪ/ dài và âm /t/ ở cuối không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("late", "late", prompt=W, review=["w4-l2/late"]),
    dictation("wait", "wait", prompt=W, review=["w4-l2/wait"]),
    dictation("let", "let", prompt=W, review=["w4-l2/let"]),
    dictation("im_late", "I'm late.", review=["w4-l2/im-late"]),
])

for id, en, vi, a in [
    ("late", "late", "trễ, muộn /leɪt/", "late"), ("wait", "wait", "đợi /weɪt/", "wait"), ("let", "let", "để cho /lɛt/", "let"),
    ("wet", "wet", "ướt /wɛt/", "wet"), ("today", "today", "hôm nay /təˈdeɪ/", "today"), ("day", "day", "ngày /deɪ/", "day"),
    ("im-late", "I'm late.", "Tôi trễ rồi.", "im_late"), ("wait-excl", "Wait!", "Khoan đã!", "wait_excl"),
]:
    L.card(id, en, vi, a)
L.save()
