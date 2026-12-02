import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l4", "Âm /z/ cuối từ, và /l/ với /n/ đầu từ",
    "Hết bài này, bạn đọc được âm /z/ ở cuối he's, she's, his, và nghe ra, nói ra được light với night, low với no.",
    ["doc", "lan", "minh"],
    listenNote="Hai câu mẫu, ba cặp /s/ và /z/, bốn cặp /l/ và /n/",
    realTask="Hôm nay, bạn đọc to ba câu He's my son. She's my daughter. This is his phone. và kéo dài âm /z/ ở cuối he's, she's, his. Nếu ở vùng quê bạn /l/ và /n/ hay lẫn nhau, bạn đọc thêm bốn cặp của bài này trước gương.",
    canDo=["Đọc âm /z/ ở cuối he's, she's, his.", "Nghe ra ice với eyes.", "Nghe ra và nói ra light với night, low với no."],
)

ZP = [("ice", "eyes"), ("hiss", "his"), ("rice", "rise")]
LN = [("light", "night"), ("low", "no"), ("line", "nine"), ("let", "net")]
for a, b in ZP + LN:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b, voice="af_sarah" if a == "let" else None)
for w in ("is", "lot", "not", "name"):
    L.word(w)
L.word("hes", "he's"); L.word("shes", "she's")
L.say("s1", "He's my son. She's my daughter.", "lan")
L.say("s2", "This is his phone.", "minh")

L.part("nghe", "Nghe", [
    text("Hai âm của bài này", "Bài này có hai phần. Phần đầu là âm /z/ ở cuối từ, có trong he's, she's, his. Phần sau là hai âm đầu /l/ và /n/.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    {"type": "listen", "pass": 1, "title": "Hai câu có âm /z/ cuối từ", "layout": "list",
     "lines": [{"speaker": "lan", "audio": "s1", "chunks": [{"en": "He's my son. She's my daughter.", "vi": "Nó là con trai tôi. Nó là con gái tôi.", "audio": "s1"}]},
               {"speaker": "minh", "audio": "s2", "chunks": [{"en": "This is his phone.", "vi": "Đây là điện thoại của anh ấy.", "audio": "s2"}]}]},
    {"type": "listen", "pass": 1, "title": "Ba cặp /s/ và /z/ cuối từ", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/s/", "audio": a}, {"en": b, "vi": "/z/", "audio": b}]} for a, b in ZP]},
    {"type": "listen", "pass": 1, "title": "Bốn cặp /l/ và /n/ đầu từ", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/l/", "audio": a}, {"en": b, "vi": "/n/", "audio": b}]} for a, b in LN]},
])

L.part("hoc", "Học", [
    text("Âm /z/",
         "/z/ đọc với lưỡi và môi y như /s/, chỉ thêm rung ở cổ họng. Bạn kéo dài sss rồi bật giọng lên thành zzz, và đặt tay lên cổ để thấy chỗ khác nhau.",
         "Tiếng Việt miền Bắc có âm này ở đầu chữ \"da\", \"gia\". Tiếng Việt không có nó ở cuối từ, nên người Việt hay bỏ mất hoặc đọc thành /s/."),
    text("Chữ s đọc là /z/",
         "Trong nhiều từ rất hay gặp, chữ s ở cuối đọc là /z/: {{hes}}, {{shes}}, {{his}}, {{is}}.",
         "Bạn so từng cặp, từ đầu kết thúc bằng /s/, từ sau bằng /z/: {{p_ice}} {{p_hiss}} {{p_rice}}",
         "Nguyên âm đứng trước /z/ nghe dài hơn nguyên âm đứng trước /s/. Tai người bản xứ dựa nhiều vào độ dài ấy, nên bạn cứ kéo dài nguyên âm ra một chút: eyes dài hơn ice."),
    text("Vì sao cần âm cuối này",
         "He's và she's chỉ khác he và she ở âm /z/. Bỏ âm ấy thì câu He's six thành \"he six\", người nghe vẫn đoán được nhưng phải cố.",
         "Khi từ sau bắt đầu bằng một nguyên âm, /z/ nối sang từ đó: his‿address, she's‿eight."),
    text("/l/ và /n/ ở đầu từ",
         "Với /n/, đầu lưỡi chặn kín sau răng trên và hơi đi ra đằng mũi. Với /l/, đầu lưỡi cũng chạm chỗ ấy nhưng hơi đi ra đằng miệng, qua hai bên lưỡi.",
         "Bạn bịt mũi lại rồi đọc: /l/ vẫn đọc được bình thường, còn /n/ thì bị nghẹt. Đó là cách thử nhanh nhất.",
         "Bạn nghe từng cặp: {{p_light}} {{p_low}} {{p_line}} {{p_let}}",
         "Ở một số vùng miền Bắc, hai âm này hay lẫn nhau trong tiếng Việt. Nếu bạn không lẫn trong tiếng Việt thì trong tiếng Anh cũng không lẫn, và bạn chỉ cần làm lướt phần này."),
    text("Những từ bạn đã biết",
         "{{name}}, nine, no, {{not}} bắt đầu bằng /n/. Tên Lan, late, let, live, {{lot}} bắt đầu bằng /l/.",
         "Lẫn hai âm này có thể đổi nghĩa cả câu: I have no light là \"tôi không có đèn\", còn I have no night thì không ai hiểu."),
])

for w in ("day", "they", "tore", "store"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới các cặp mới", "Hai câu đầu ôn lại cặp của những bài trước. Sau đó là /s/ với /z/, rồi /l/ với /n/.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["day", "they"], 0, audio="day", row=True, vary=True, explain="day bắt đầu bằng /d/.", review=["w7-l2/they"]),
    choose(WORD, ["tore", "store"], 1, audio="store", row=True, vary=True, explain="store có /s/ ở đầu.", review=["w6-l2/store"]),
    choose(WORD, ["ice", "eyes"], 1, audio="eyes", row=True, vary=True, explain="eyes kết thúc bằng /z/, và nguyên âm dài hơn.", review=["w7-l4/eyes"]),
    choose(WORD, ["ice", "eyes"], 0, audio="ice", row=True, vary=True, explain="ice kết thúc bằng /s/, và nguyên âm ngắn hơn.", review=["w7-l4/eyes"]),
    choose(WORD, ["rice", "rise"], 1, audio="rise", row=True, vary=True, explain="rise kết thúc bằng /z/."),
    choose(WORD, ["hiss", "his"], 1, audio="his", row=True, vary=True, explain="his kết thúc bằng /z/.", review=["w7-l1/his"]),
    choose(WORD, ["light", "night"], 0, audio="light", row=True, vary=True, explain="light bắt đầu bằng /l/: hơi ra đằng miệng.", review=["w7-l4/light"]),
    choose(WORD, ["light", "night"], 1, audio="night", row=True, vary=True, explain="night bắt đầu bằng /n/: hơi ra đằng mũi.", review=["w7-l4/light"]),
    choose(WORD, ["low", "no"], 1, audio="no", row=True, vary=True, explain="no bắt đầu bằng /n/.", review=["w7-l4/light"]),
    choose(WORD, ["line", "nine"], 0, audio="line", row=True, vary=True, explain="line bắt đầu bằng /l/.", review=["w7-l4/light"]),
    choose(WORD, ["let", "net"], 1, audio="net", row=True, vary=True, explain="net bắt đầu bằng /n/.", review=["w7-l4/light"]),
])

L.seq("m_z", ["he's", "she's", "his", "is"])
L.say("m_ln", "light, night. low, no. line, nine.", "lan")
L.say("m_his", "His name is Nam.", "lan")
L.say("m_eight", "She's eight.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("z", "Đọc bốn từ kết thúc bằng /z/.", "m_z", "he's, she's, his, is", focus="Nghe xem cuối mỗi từ có tiếng zzz có rung, hay chỉ là tiếng xì của /s/.", check=False),
    speak("ln", "Đọc ba cặp /l/ và /n/.", "m_ln", "light, night. low, no. line, nine.", focus="Nghe xem hai từ trong mỗi cặp có khác nhau rõ không.", check=False),
    speak("his", "Đọc một câu có ba âm /z/.", "m_his", "His name is Nam.", focus="Nghe xem his và is có âm /z/, và name có bắt đầu bằng /n/ không."),
    speak("eight", "Đọc một câu có /z/ nối sang nguyên âm.", "m_eight", "She's eight.", focus="Nghe xem /z/ có nối liền sang eight không: she's‿eight."),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("his", "his", prompt=W, vary=True, review=["w7-l1/his"]),
    dictation("light", "light", prompt=W, vary=True, review=["w7-l4/light"]),
    dictation("night", "night", prompt=W, vary=True, review=["w7-l4/light"]),
    dictation("m_his", "His name is Nam.", review=["w7-l1/his-name"]),
])

for id, en, vi, a in [
    ("z", "he's · she's · his · is", "Chữ s cuối đọc là /z/, có rung ở cổ.", "m_z"),
    ("eyes", "ice · eyes", "/aɪs/ nước đá · /aɪz/ đôi mắt", "p_ice"),
    ("light", "light · night", "/l/ hơi ra miệng: đèn · /n/ hơi ra mũi: đêm", "p_light"),
    ("low", "low · no", "thấp · không", "p_low"),
]:
    L.card(id, en, vi, a)
L.save()
