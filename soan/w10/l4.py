import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l4", "Âm cuối rung và không rung: bag và back",
    "Hết bài này, bạn nghe ra và đọc được các cặp chỉ khác nhau ở âm cuối, như bag với back, cab với cap, bed với bet, nhờ để ý độ dài của nguyên âm đứng trước.",
    ["doc", "lan", "minh"],
    listenNote="Hai câu mẫu và sáu cặp từ",
    realTask="Hôm nay, bạn đọc to sáu cặp bag, back; cab, cap; bed, bet; pig, pick; robe, rope; seed, seat. Với từ đầu của mỗi cặp, bạn kéo dài nguyên âm ra. Bạn thu âm lại và nghe xem hai từ trong mỗi cặp có khác nhau không.",
    canDo=["Nghe ra bag với back, cab với cap, bed với bet.", "Kéo dài nguyên âm trước âm cuối có rung.", "Giữ được âm cuối của từ khi nói cả câu."],
)

PAIRS = [("bag", "back"), ("cab", "cap"), ("bed", "bet"), ("pig", "pick"), ("robe", "rope"), ("seed", "seat")]
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b, voice="af_sarah" if a == "bed" else None)
L.say("s1", "My bag is in the back.", "lan")
L.say("s2", "I need a cab. Where's my cap?", "minh")

L.part("nghe", "Nghe", [
    text("Âm cuối quyết định nghĩa", "Ở tuần 2 bạn đã tập giữ âm cuối của từ. Bài này đi thêm một bước: cùng một chỗ đặt lưỡi, âm cuối có rung hay không rung làm thành hai từ khác nhau.",
         "Bạn nghe hai câu mẫu, rồi sáu cặp từ. Ở mỗi cặp, bạn bấm Nghe cả đoạn để nghe theo thứ tự A, B, A, B."),
    {"type": "listen", "pass": 1, "title": "Hai câu mẫu", "layout": "list",
     "lines": [{"speaker": "lan", "audio": "s1", "chunks": [{"en": "My bag is in the back.", "vi": "Túi của tôi ở đằng sau.", "audio": "s1"}]},
               {"speaker": "minh", "audio": "s2", "chunks": [{"en": "I need a cab. Where's my cap?", "vi": "Tôi cần một chiếc taxi. Mũ lưỡi trai của tôi đâu?", "audio": "s2"}]}]},
    {"type": "listen", "pass": 1, "title": "Sáu cặp: âm cuối có rung, rồi không rung", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "có rung", "audio": a}, {"en": b, "vi": "không rung", "audio": b}]} for a, b in PAIRS]},
])

L.part("hoc", "Học", [
    text("Ba đôi âm cuối",
         "/ɡ/ và /k/ đọc cùng một chỗ, ở cuối lưỡi: {{p_bag}} /b/ và /p/ đọc bằng hai môi: {{p_cab}} /d/ và /t/ đọc bằng đầu lưỡi: {{p_bed}}",
         "Trong mỗi đôi, âm đầu có rung ở cổ, âm sau không rung."),
    text("Tiếng Việt chỉ có một nửa",
         "Cuối từ tiếng Việt chỉ có p, t, c, là những âm không rung, và chúng chỉ được chặn lại chứ không bật ra. Vì vậy người Việt hay đọc bag thành back, bed thành bet.",
         "Từ bị đổi nghĩa: bag là cái túi, back là đằng sau, cái lưng. Cab là taxi, cap là mũ lưỡi trai."),
    text("Bí quyết nằm ở nguyên âm",
         "Ở cuối từ, người bản xứ cũng không bật mạnh các âm này. Tai họ phân biệt chủ yếu nhờ độ dài của nguyên âm đứng trước: trước âm có rung, nguyên âm dài hơn hẳn.",
         "Bạn nghe lại và để ý độ dài: {{bag}} dài, {{back}} ngắn. {{bed}} dài, {{bet}} ngắn. {{seed}} dài, {{seat}} ngắn.",
         "Vậy để nói bag cho ra bag, bạn kéo dài âm /æ/ rồi mới khép lại bằng /ɡ/. Để nói back, bạn cắt nguyên âm thật gọn."),
    text("Liên hệ với chữ s của bài 2",
         "Đây cũng là lý do chữ s số nhiều có hai cách đọc. Sau âm có rung, nó là /z/: bags, beds, cabs. Sau âm không rung, nó là /s/: backs, bets, caps.",
         "Và ở tuần 7, bạn đã gặp đúng hiện tượng này với ice và eyes: nguyên âm trước /z/ dài hơn nguyên âm trước /s/."),
    text("Thêm ba cặp",
         "{{p_pig}} {{p_robe}} {{p_seed}}",
         "Pig là con lợn, pick là chọn, nhặt. Robe là áo choàng, rope là dây thừng. Seed là hạt giống, seat là chỗ ngồi."),
])

for w in ("men", "eyes", "hats"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới âm cuối", "Ba câu đầu ôn lại các cặp của những bài trước. Sau đó là các cặp của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["man", "men"], 1, audio="men", row=True, vary=True, explain="men có âm /ɛ/.", review=["w9-l2/man"]),
    choose(WORD, ["ice", "eyes"], 1, audio="eyes", row=True, vary=True, explain="eyes kết thúc bằng /z/, nguyên âm dài hơn.", review=["w7-l4/eyes"]),
    choose(WORD, ["hat", "hats"], 1, audio="hats", row=True, vary=True, explain="hats có /s/ ở cuối.", review=["w10-l2/s"]),
    choose(WORD, ["bag", "back"], 0, audio="bag", row=True, vary=True, explain="bag: nguyên âm dài, kết thúc bằng /ɡ/.", review=["w10-l4/bag"]),
    choose(WORD, ["bag", "back"], 1, audio="back", row=True, vary=True, explain="back: nguyên âm ngắn, kết thúc bằng /k/.", review=["w10-l4/bag"]),
    choose(WORD, ["cab", "cap"], 1, audio="cap", row=True, vary=True, explain="cap: nguyên âm ngắn, kết thúc bằng /p/.", review=["w10-l4/cab"]),
    choose(WORD, ["bed", "bet"], 0, audio="bed", row=True, vary=True, explain="bed: nguyên âm dài, kết thúc bằng /d/.", review=["w10-l4/bed"]),
    choose(WORD, ["pig", "pick"], 1, audio="pick", row=True, vary=True, explain="pick: nguyên âm ngắn, kết thúc bằng /k/."),
    choose(WORD, ["seed", "seat"], 0, audio="seed", row=True, vary=True, explain="seed: nguyên âm dài, kết thúc bằng /d/.", review=["w10-l4/seat"]),
    choose(WORD, ["robe", "rope"], 1, audio="rope", row=True, vary=True, explain="rope: nguyên âm ngắn, kết thúc bằng /p/."),
    choose("Trong cặp bag và back, nguyên âm của từ nào dài hơn?", ["bag", "back"], 0, row=True, explain="Trước âm cuối có rung /ɡ/, nguyên âm dài hơn.", review=["w10-l4/bag"]),
])

L.seq("m_v", ["bag", "cab", "bed", "seed"], voice="af_sarah")
L.seq("m_u", ["back", "cap", "bet", "seat"], voice="af_sarah")
L.say("m_s1", "My bag is in the back.", "lan")
L.say("m_s2", "Is this seat free?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("v", "Đọc bốn từ có âm cuối rung. Bạn kéo dài nguyên âm.", "m_v", "bag, cab, bed, seed", focus="Nghe xem nguyên âm của bạn có dài không, và cuối từ có khép lại không.", check=False),
    speak("u", "Đọc bốn từ có âm cuối không rung. Bạn cắt nguyên âm cho gọn.", "m_u", "back, cap, bet, seat", focus="Nghe xem bốn từ này có ngắn hơn hẳn nhóm trước không.", check=False),
    speak("s1", "Đọc một câu có cả bag lẫn back.", "m_s1", "My bag is in the back.", focus="Nghe xem bag và back của bạn có khác nhau không."),
    speak("s2", "Trên xe buýt, hỏi xem chỗ ngồi này có trống không.", "m_s2", "Is this seat free?", focus="Nghe xem cuối seat có âm /t/ không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("back", "back", prompt=W, vary=True, review=["w10-l4/bag"]),
    dictation("bag", "bag", prompt=W, vary=True, review=["w10-l4/bag"]),
    dictation("seat", "seat", prompt=W, vary=True, review=["w10-l4/seat"]),
    dictation("s1", "My bag is in the back.", review=["w10-l4/bag"]),
])

for id, en, vi, a in [
    ("bag", "bag · back", "cái túi (nguyên âm dài) · đằng sau, cái lưng (nguyên âm ngắn)", "p_bag"),
    ("cab", "cab · cap", "taxi · mũ lưỡi trai", "p_cab"), ("bed", "bed · bet", "cái giường · đánh cuộc", "p_bed"),
    ("seat", "seed · seat", "hạt giống · chỗ ngồi", "p_seed"), ("seat-free", "Is this seat free?", "Chỗ này có ai ngồi chưa?", "m_s2"),
]:
    L.card(id, en, vi, a)
L.save()
