import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l2", "Hai âm /æ/ và /ɛ/: bad và bed",
    "Hết bài này, bạn nghe ra và đọc được hai nguyên âm /æ/ và /ɛ/ trong các cặp bad với bed, man với men, và đọc đúng /æ/ trong sad, bad, happy.",
    ["doc", "lan", "minh"],
    listenNote="Hai câu mẫu, năm cặp từ, và sáu từ có âm /æ/",
    realTask="Hôm nay, bạn đứng trước gương và đọc năm cặp bad, bed; man, men; sad, said; pan, pen; had, head. Với từ đầu của mỗi cặp, bạn nhìn xem miệng mình có mở rộng hơn hẳn không.",
    canDo=["Nghe ra bad với bed, man với men.", "Đọc /æ/ với miệng mở rộng.", "Đọc đúng sad, bad, happy, Saturday."],
)

PAIRS = [("bad", "bed"), ("man", "men"), ("sad", "said"), ("pan", "pen"), ("had", "head")]
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b, voice="af_heart" if a == "sad" else "af_sarah")   # af_bella đọc bed, men gần như bad, man; af_sarah đọc sad gần như said
AE = [("bad", "xấu, tệ"), ("sad", "buồn"), ("happy", "vui"), ("bag", "cái túi"), ("family", "gia đình"), ("Saturday", "thứ Bảy")]
for w in ("happy", "bag", "family", "Saturday", "weather", "ten", "yes"):
    L.word(w)
L.say("s1", "The weather is bad today.", "minh")
L.say("s2", "I'm sad. My bed is wet!", "lan")

L.part("nghe", "Nghe", [
    text("Hai nguyên âm gần nhau", "Tiếng Việt có một âm \"e\" đứng giữa hai âm này, nên người Việt hay đọc cả bad lẫn bed thành một. Bạn nghe hai câu mẫu, rồi năm cặp từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    {"type": "listen", "pass": 1, "title": "Hai câu mẫu", "layout": "list",
     "lines": [{"speaker": "minh", "audio": "s1", "chunks": [{"en": "The weather is bad today.", "vi": "Hôm nay thời tiết xấu.", "audio": "s1"}]},
               {"speaker": "lan", "audio": "s2", "chunks": [{"en": "I'm sad. My bed is wet!", "vi": "Tôi buồn. Giường tôi bị ướt!", "audio": "s2"}]}]},
    {"type": "listen", "pass": 1, "title": "Năm cặp /æ/ và /ɛ/", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/æ/", "audio": a}, {"en": b, "vi": "/ɛ/", "audio": b}]} for a, b in PAIRS]},
    {"type": "listen", "pass": 1, "title": "Sáu từ có âm /æ/", "layout": "list",
     "lines": [{"speaker": "doc", "audio": w.lower() if w != "Saturday" else "Saturday", "chunks": [{"en": w, "vi": vi, "audio": w.lower() if w != "Saturday" else "Saturday"}]} for w, vi in AE]},
])

L.part("hoc", "Học", [
    text("Âm /ɛ/ bạn đã biết",
         "/ɛ/ là âm trong {{bed}}, {{ten}}, {{yes}}, và trong let, wet của tuần 4. Miệng mở vừa, giống chữ \"e\" của tiếng Việt nhưng ngắn hơn."),
    text("Âm /æ/",
         "/æ/ là âm trong {{bad}}, {{man}}, {{bag}}. Bạn hạ hàm xuống thấp hơn so với /ɛ/, kéo hai khoé miệng sang ngang, và để lưỡi nằm thấp, phẳng.",
         "Một cách tìm âm này: bạn bắt đầu nói \"e\" rồi mở miệng dần ra như sắp nói \"a\", và dừng ở giữa đường. Âm này cũng dài hơn /ɛ/ một chút."),
    text("So từng cặp",
         "Từ đầu có /æ/, miệng mở rộng. Từ sau có /ɛ/, miệng khép hơn: {{p_bad}} {{p_man}} {{p_sad}} {{p_pan}} {{p_had}}",
         "Bạn đặt một ngón tay dưới cằm. Khi đọc bad, cằm đẩy ngón tay xuống rõ hơn khi đọc bed."),
    text("Chữ viết giúp bạn đoán",
         "/æ/ hầu như luôn viết bằng chữ a: bad, man, bag, {{happy}}, {{family}}, {{Saturday}}.",
         "/ɛ/ thường viết bằng chữ e: bed, men, pen, ten. Đôi khi nó viết là ea hoặc ai: head, {{weather}}, said.",
         "Chữ a không phải lúc nào cũng là /æ/. Trong late, day nó là /eɪ/, còn trong father nó là /ɑː/."),
    text("Khi nào lẫn hai âm thì gây hiểu nhầm",
         "Man là một người đàn ông, men là nhiều người. Lẫn hai từ này là nói sai số lượng.",
         "Bad là xấu, bed là cái giường. Nếu bạn nói I have a bad back, tức là tôi đau lưng, mà đọc thành bed, người nghe phải đoán."),
])

for w in ("late", "let", "day", "they", "light", "night"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới /æ/ và /ɛ/", "Ba câu đầu ôn lại các cặp của những tuần trước. Sau đó là các cặp của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain="late có âm /eɪ/: dài, và miệng khép dần lại.", review=["w4-l2/late"]),
    choose(WORD, ["day", "they"], 1, audio="they", row=True, vary=True, explain="they bắt đầu bằng /ð/.", review=["w7-l2/they"]),
    choose(WORD, ["light", "night"], 0, audio="light", row=True, vary=True, explain="light bắt đầu bằng /l/.", review=["w7-l4/light"]),
    choose(WORD, ["bad", "bed"], 0, audio="bad", row=True, vary=True, explain="bad có âm /æ/: miệng mở rộng.", review=["w9-l2/bad"]),
    choose(WORD, ["bad", "bed"], 1, audio="bed", row=True, vary=True, explain="bed có âm /ɛ/: miệng khép hơn.", review=["w9-l2/bad"]),
    choose(WORD, ["man", "men"], 1, audio="men", row=True, vary=True, explain="men có âm /ɛ/. Đây là số nhiều của man.", review=["w9-l2/man"]),
    choose(WORD, ["man", "men"], 0, audio="man", row=True, vary=True, explain="man có âm /æ/.", review=["w9-l2/man"]),
    choose(WORD, ["sad", "said"], 0, audio="sad", row=True, vary=True, explain="sad có âm /æ/.", review=["w9-l2/sad"]),
    choose(WORD, ["pan", "pen"], 1, audio="pen", row=True, vary=True, explain="pen có âm /ɛ/.", review=["w9-l2/pan"]),
    choose(WORD, ["had", "head"], 0, audio="had", row=True, vary=True, explain="had có âm /æ/."),
    choose("Từ nào có âm /æ/?", ["weather", "happy", "ten"], 1, row=True, explain="happy viết với chữ a và đọc là /æ/. Hai từ kia có /ɛ/.", review=["w9-l2/happy"]),
])

L.seq("m_a", ["bad", "man", "sad", "happy"], voice="af_heart")
L.seq("m_e", ["bed", "men", "said", "weather"], voice="af_sarah")
L.say("m_s1", "The weather is bad today.", "lan")
L.say("m_s2", "I'm happy on Saturday.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("a", "Đọc bốn từ có âm /æ/.", "m_a", "bad, man, sad, happy", focus="Nghe xem miệng bạn có mở rộng không. Nếu nghe giống \"bed, men\", bạn hạ hàm xuống thêm.", check=False),
    speak("e", "Đọc bốn từ có âm /ɛ/.", "m_e", "bed, men, said, weather", focus="Nghe xem bốn từ này có khác hẳn nhóm trước không.", check=False),
    speak("s1", "Đọc một câu có cả hai âm.", "m_s1", "The weather is bad today.", focus="Nghe xem weather có /ɛ/, còn bad có /æ/ không."),
    speak("s2", "Đọc một câu có ba âm /æ/.", "m_s2", "I'm happy on Saturday.", focus="Nghe xem happy và Saturday có nhấn ở âm tiết đầu không."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("bad", "bad", prompt=W, vary=True, review=["w9-l2/bad"]),
    dictation("bed", "bed", prompt=W, vary=True, review=["w9-l2/bad"]),
    dictation("men", "men", prompt=W, vary=True, review=["w9-l2/man"]),
    dictation("s1", "The weather is bad today.", review=["w9-l2/bad"]),
])

for id, en, vi, a in [
    ("bad", "bad · bed", "/æ/ xấu, tệ · /ɛ/ cái giường", "p_bad"), ("man", "man · men", "/æ/ một người đàn ông · /ɛ/ nhiều người đàn ông", "p_man"),
    ("sad", "sad · said", "/æ/ buồn · /ɛ/ đã nói", "p_sad"), ("pan", "pan · pen", "/æ/ cái chảo · /ɛ/ cái bút", "p_pan"),
    ("happy", "happy", "vui /ˈhæpi/", "happy"), ("weather-bad", "The weather is bad today.", "Hôm nay thời tiết xấu.", "s1"),
]:
    L.card(id, en, vi, a)
L.save()
