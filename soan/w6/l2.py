import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w6-l2", "Hai, ba phụ âm đầu từ",
    "Hết bài này, bạn đọc được street, state, stop, school mà không bỏ âm /s/ và không chen nguyên âm vào giữa, và nghe ra top với stop.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, tám từ có cụm phụ âm đầu và bốn cặp từ",
    realTask="Hôm nay, bạn tìm quanh mình năm từ tiếng Anh bắt đầu bằng st, sp hoặc sc, như STOP trên biển báo hay store, school, rồi đọc to từng từ. Bạn kéo dài tiếng xì của /s/ rồi đi thẳng vào âm sau.",
    canDo=["Đọc street, state, stop, store, school với đủ cụm phụ âm đầu.", "Nghe ra top với stop, cool với school.", "Nói tên đường của mình với từ Street rõ ràng."],
)

dlg = L.dialogue("Đường nhà tôi", [
    ("minh", "d1", "Stop! This is my street.", [("Stop!", "dừng lại!"), ("This is", "đây là"), ("my street.", "đường nhà tôi.")], "Dừng lại! Đây là đường nhà tôi."),
    ("lan", "d2", "Oak Street?", [("Oak Street?", "đường Oak à?")], "Đường Oak à?"),
    ("minh", "d3", "Yes. The store is on my street.", [("Yes.", "ừ."), ("The store", "cửa hàng"), ("is on my street.", "nằm trên đường nhà tôi.")], "Ừ. Cửa hàng nằm trên đường nhà tôi."),
    ("lan", "d4", "And the school?", [("And the school?", "còn trường học?")], "Còn trường học?"),
    ("minh", "d5", "The school is on State Street.", [("The school", "trường học"), ("is on State Street.", "nằm trên đường State.")], "Trường học nằm trên đường State."),
])
L.audio["d2"]["contour"] = "rise"
L.audio["d4"]["contour"] = "rise"

WORDS = [("street", "/striːt/ · đường, phố"), ("state", "/steɪt/ · bang"), ("stop", "/stɑːp/ · dừng lại"), ("store", "/stɔːr/ · cửa hàng"),
         ("speak", "/spiːk/ · nói"), ("spell", "/spɛl/ · đánh vần"), ("school", "/skuːl/ · trường học"), ("stay", "/steɪ/ · ở lại")]
PAIRS = [("top", "stop"), ("tore", "store"), ("cool", "school"), ("pill", "spill")]
for w, _ in WORDS:
    L.word(w, vary=True)
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b)

L.part("nghe", "Nghe", [
    text("Minh chỉ đường", "Minh và Lan đi xe về nhà Minh. Bạn nghe đoạn hội thoại ba lượt, rồi nghe tám từ có cụm phụ âm đầu và bốn cặp từ. Khi nghe, bạn để ý tiếng xì của /s/ ở đầu mỗi từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Tám từ có cụm phụ âm đầu", "layout": "list",
     "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": vi, "audio": w}]} for w, vi in WORDS]},
    {"type": "listen", "pass": 1, "title": "Bốn cặp từ", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "không có /s/", "audio": a}, {"en": b, "vi": "có /s/ ở đầu", "audio": b}]} for a, b in PAIRS]},
])

L.say("oak_street", "Oak Street", "lan")
L.say("my_street", "This is my street.", "minh")
L.say("state_street", "State Street", "lan")
L.part("hoc", "Học", [
    text("Vì sao chỗ này khó",
         "Trong tiếng Việt, mỗi âm tiết chỉ mở đầu bằng một phụ âm. Tiếng Anh có nhiều từ mở đầu bằng hai, ba phụ âm đọc liền nhau: {{stop}}, {{school}}, {{street}}.",
         "Người Việt hay xử lý theo hai cách, và cả hai đều làm người nghe khó hiểu. Cách thứ nhất là bỏ /s/, nên stop nghe thành top: {{p_top}} Cách thứ hai là chen một nguyên âm vào giữa, nên stop thành hai âm tiết."),
    text("/s/ rồi đi thẳng vào âm sau",
         "Bạn kéo dài tiếng xì của /s/, như đang ra hiệu im lặng, rồi bật ngay âm tiếp theo mà không mở miệng ra thành nguyên âm ở giữa: {{stop}}, {{store}}, {{state}}, {{stay}}.",
         "Cả cụm chỉ là phần mở đầu của một âm tiết. stop có một âm tiết, không phải hai."),
    text("sp và sk",
         "Cách đọc ấy dùng cho cả /sp/ và /sk/: {{speak}}, {{spell}}, {{school}}.",
         "Trong school, hai chữ ch đọc là /k/. Bạn đã gặp từ này ở tuần 2, với âm /l/ ở cuối."),
    text("Ba phụ âm: street",
         "{{street}} mở đầu bằng ba phụ âm, /s/, /t/, /r/. Bạn tập từng bước: đọc tree, rồi thêm tiếng xì ở trước thành street.",
         "Đây là từ bạn cần mỗi lần nói địa chỉ: {{oak_street|đường Oak}}, {{state_street|đường State}}."),
    text("state",
         "{{state|bang}} là đơn vị lớn nhất trong một địa chỉ ở Mỹ, như Texas hay California. Bài 3 sẽ dùng từ này."),
])

for w in ("four", "fourth", "late", "let", "thirteen", "thirty", "half", "have"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
S = "có tiếng xì của /s/ ở đầu"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới cụm phụ âm đầu", "Bốn câu đầu ôn lại các cặp của những tuần trước. Sau đó là các cặp của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["four", "fourth"], 0, audio="four", row=True, vary=True, explain="four không có /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain="late có âm /eɪ/ dài.", review=["w4-l2/late"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["13", "30"], 1, audio="thirty", row=True, vary=True, explain="thirty là 30: đuôi ngắn, không có /n/.", review=["w3-l2/13-30"]),
    choose(WORD, ["half", "have"], 0, audio="half", row=True, vary=True, explain="half kết thúc bằng /f/.", review=["w3-l4/half"]),
    choose(WORD, ["top", "stop"], 1, audio="stop", row=True, vary=True, explain=f"stop {S}.", review=["w6-l2/stop"]),
    choose(WORD, ["top", "stop"], 0, audio="top", row=True, vary=True, explain="top bắt đầu thẳng bằng /t/, không có /s/.", review=["w6-l2/stop"]),
    choose(WORD, ["tore", "store"], 1, audio="store", row=True, vary=True, explain=f"store {S}.", review=["w6-l2/store"]),
    choose(WORD, ["cool", "school"], 0, audio="cool", row=True, vary=True, explain="cool bắt đầu thẳng bằng /k/, không có /s/.", review=["w2-l2/school"]),
    choose(WORD, ["cool", "school"], 1, audio="school", row=True, vary=True, explain=f"school {S}.", review=["w2-l2/school"]),
    choose(WORD, ["pill", "spill"], 1, audio="spill", row=True, vary=True, explain=f"spill {S}."),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 1, audio=["tore", "store"], row=True, vary=True, explain="Từ đầu là tore, từ sau là store."),
    choose("Nghe hai từ. Hai từ giống nhau hay khác nhau?", ["Giống", "Khác"], 0, audio=["stop", "stop"], row=True, vary=True, explain="Cả hai lần đều là stop."),
    choose("Từ stop có mấy âm tiết?", ["Một", "Hai", "Ba"], 0, row=True, explain="Cụm /st/ là phần mở đầu của cùng một âm tiết, nên stop chỉ có một âm tiết.", review=["w6-l2/stop"]),
])

L.say("m_st", "stop, store, state, stay.", "lan")
L.say("m_sp", "speak, spell, school.", "lan")
L.say("m_street", "tree, street. Oak Street.", "lan")
L.say("m_sent", "The store is on my street.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("st", "Đọc nhóm từ bắt đầu bằng /st/.", "m_st", "stop, store, state, stay", focus="Nghe xem đầu mỗi từ có tiếng xì của /s/ không, và có nguyên âm nào chen vào giữa không.", check=False),
    speak("sp", "Đọc nhóm từ bắt đầu bằng /sp/ và /sk/.", "m_sp", "speak, spell, school", focus="Nghe xem mỗi từ có đúng một âm tiết không.", check=False),
    speak("street", "Tập từ street theo hai bước, rồi đọc tên đường.", "m_street", "tree, street. Oak Street.", focus="Nghe xem street của bạn có đủ /s/, /t/, /r/ ở đầu và /t/ ở cuối không.", check=False),
    speak("sent", "Nói rằng cửa hàng nằm trên đường nhà bạn.", "m_sent", "The store is on my street.", focus="Nghe xem store và street có đủ /s/ ở đầu không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("street", "street", prompt=W, vary=True, review=["w6-l1/street"]),
    dictation("stop", "stop", prompt=W, vary=True, review=["w6-l2/stop"]),
    dictation("state", "state", prompt=W, vary=True, review=["w6-l2/state"]),
    dictation("m_sent", "The store is on my street.", review=["w6-l2/on-my-street"]),
])

for id, en, vi, a in [
    ("stop", "stop", "dừng lại /stɑːp/", "stop"), ("store", "store", "cửa hàng /stɔːr/", "store"), ("state", "state", "bang /steɪt/", "state"),
    ("stay", "stay", "ở lại /steɪ/", "stay"), ("speak", "speak", "nói /spiːk/", "speak"),
    ("on-my-street", "The store is on my street.", "Cửa hàng nằm trên đường nhà tôi.", "m_sent"), ("my-street", "This is my street.", "Đây là đường nhà tôi.", "my_street"),
]:
    L.card(id, en, vi, a)
L.save()
