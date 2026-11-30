import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import SHOW

L = Lesson(
    "w3-l2", "Thirteen hay thirty?",
    "Hết bài này, bạn đếm được các số tròn chục tới 100, nghe ra thirteen với thirty, và hỏi lại được khi chưa chắc.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, chín số tròn chục và bảy cặp số dễ lẫn",
    realTask="Hôm nay, mỗi lần nghe một con số có teen hoặc ty, như giá tiền, số phòng hay số xe buýt, bạn nhẩm lại xem đó là số nào. Nếu chưa chắc, bạn hỏi lại bằng câu vừa học, như Fifteen or fifty?",
    canDo=["Đếm các số tròn chục từ 20 đến 100.", "Nghe ra thirteen với thirty, fifteen với fifty.", "Hỏi lại khi chưa chắc: Fifteen or fifty?"],
)

dlg = L.dialogue("Mười lăm hay năm mươi", [
    ("staff", "d1", "Your total is fifteen dollars.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("fifteen dollars.", "mười lăm đô.")], "Tổng cộng của chị là mười lăm đô."),
    ("lan", "d2", "Sorry? Fifteen or fifty?", [("Sorry?", "chị nói gì cơ?"), ("Fifteen", "mười lăm"), ("or", "hay"), ("fifty?", "năm mươi?")], "Chị nói gì cơ? Mười lăm hay năm mươi?"),
    ("staff", "d3", "Fifteen. One five.", [("Fifteen.", "mười lăm."), ("One five.", "một, năm.")], "Mười lăm. Một, năm."),
    ("lan", "d4", "OK. Thank you.", [("OK.", "vâng."), ("Thank you.", "cảm ơn chị.")], "Vâng. Cảm ơn chị."),
])
# Trong câu hỏi lại, hai số được đọc tách bạch: số có teen nhấn ở teen.
L.audio["d2"]["ipa"] = "sˈɑːɹi? fˌɪftˈiːn ɔːɹ fˈɪfti?"
# Giọng af_jessica thêm âm "s" sau five khi có dấu chấm cuối, nên phiên âm bỏ dấu ấy.
L.audio["d3"]["ipa"] = "fˌɪftˈiːn. wˈʌn fˈaɪv"

TENS = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
TEENS = ["thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
PAIRS = list(zip(TEENS, TENS[1:]))
for w in TENS + TEENS:
    L.word(w, vary=True)
L.say("one_hundred", "one hundred", "af_bella", ipa="wˈʌn hˈʌndɹəd")
for a, b in PAIRS:
    L.pair(f"p_{a}", a, b)

L.part("nghe", "Nghe", [
    text("Mười lăm hay năm mươi", "Ở quầy tính tiền, Lan nghe chưa rõ tổng tiền nên hỏi lại. Bạn nghe đoạn hội thoại ba lượt, rồi nghe các số tròn chục và bảy cặp số dễ lẫn.",
         "Ở phần các cặp số, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B. Bạn cũng bấm được vào từng số để nghe riêng."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Các số tròn chục", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": f"{n} · {SHOW[w]}", "audio": w}]} for n, w in zip(range(20, 100, 10), TENS)]
              + [{"speaker": "doc", "audio": "one_hundred", "chunks": [{"en": "one hundred", "vi": "100 · /wʌn ˈhʌndrəd/", "audio": "one_hundred"}]}]},
    {"type": "listen", "pass": 1, "title": "Bảy cặp số dễ lẫn", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": str(n), "audio": a}, {"en": b, "vi": str((n - 10) * 10), "audio": b}]} for n, (a, b) in enumerate(PAIRS, start=13)]},
])

L.say("one_five_q", "One five or five zero?", "lan")
L.part("hoc", "Học", [
    text("Vì sao cặp này đáng luyện",
         "{{fifteen}} và {{fifty}} nghe gần giống nhau, mà nghe nhầm thì 15 đô thành 50 đô.",
         "Chính người nói tiếng Anh cũng hay phải hỏi lại những cặp số này, nên hỏi lại là chuyện bình thường."),
    text("Các số tròn chục",
         "Số tròn chục kết thúc bằng ty: {{twenty}}, {{thirty}}, {{forty}}, {{fifty}}, {{sixty}}, {{seventy}}, {{eighty}}, {{ninety}}. Một trăm là {{one_hundred}}.",
         "Về chữ viết, forty không có chữ u, dù four và fourteen có."),
    text("teen dài, ty ngắn",
         "Đuôi teen đọc dài và có âm /n/ ở cuối: {{thirteen}}. Đuôi ty đọc ngắn, nhẹ, và không có /n/: {{thirty}}.",
         "Bạn nghe liền từng cặp: {{p_thirteen}} {{p_fifteen}} {{p_eighteen}}"),
    text("Chỗ nhấn",
         "Số tròn chục luôn nhấn ở âm tiết đầu: THIR-ty, FIF-ty. Số có teen, khi đứng riêng, nhấn ở teen: thir-TEEN, fif-TEEN.",
         "Trong một câu dài, người nói có lúc nhấn số có teen ở âm tiết đầu. Vì vậy khi nghe, bạn dựa trước hết vào âm /n/ cuối và độ dài của đuôi."),
    text("Chữ t đọc rất nhẹ",
         "Nhiều người Mỹ đọc chữ t trong {{thirty}}, {{forty}}, {{eighty}} rất nhẹ, gần như /d/. Ngoài đời bạn cũng sẽ gặp người đọc twenty gần như không có chữ t thứ hai.",
         "Bạn chỉ cần nhận ra điều này khi nghe, chưa cần đọc theo."),
    text("Hỏi lại",
         "Khi chưa chắc, bạn hỏi lại bằng cách nêu cả hai số: {{d2|Chị nói gì cơ? Mười lăm hay năm mươi?}}",
         "Người kia thường đáp bằng cách đọc từng chữ số: {{d3|Mười lăm. Một, năm.}} Bạn cũng tự hỏi theo cách ấy được: {{one_five_q|Một năm hay năm không?}}"),
])

for w in ("sit", "seat", "bed", "bet", "ship", "chip", "three", "tree"):
    L.word(w, vary=True)
L.say("t40", "Your total is forty dollars.", "staff")
L.say("t13", "Your total is thirteen dollars.", "staff")
HEAR = "Nghe một số rồi chọn số bạn vừa nghe."
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
TEEN = "có âm /n/ ở cuối và đuôi dài"
TY = "đuôi ngắn, không có /n/"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới các cặp số", "Bốn câu đầu ôn lại những cặp từ của tuần 1 và tuần 2. Sau đó là các cặp số của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau, giọng nam hoặc giọng nữ."),
    choose(WORD, ["seat", "sit"], 1, audio="sit", row=True, vary=True, explain="sit có âm /ɪ/ ngắn.", review=["w1-l4/sit"]),
    choose(WORD, ["bed", "bet"], 1, audio="bet", row=True, vary=True, explain="bet có nguyên âm ngắn hơn và kết thúc bằng /t/.", review=["w2-l2/bed"]),
    choose(WORD, ["ship", "chip"], 1, audio="chip", row=True, vary=True, explain="chip bắt đầu bằng /tʃ/, có một cú chặn ở đầu.", review=["w2-l4/she"]),
    choose(WORD, ["three", "tree"], 0, audio="three", row=True, vary=True, explain="three có âm /θ/: đầu lưỡi giữa hai hàm răng.", review=["w1-l6/3"]),
    choose(HEAR, ["13", "30"], 1, audio="thirty", row=True, vary=True, explain=f"thirty là 30: {TY}.", review=["w3-l2/30", "w3-l2/13-30"]),
    choose(HEAR, ["14", "40"], 0, audio="fourteen", row=True, vary=True, explain=f"fourteen là 14: {TEEN}.", review=["w3-l1/14", "w3-l2/13-30"]),
    choose(HEAR, ["15", "50"], 0, audio="fifteen", row=True, vary=True, explain=f"fifteen là 15: {TEEN}.", review=["w3-l1/15", "w3-l2/13-30"]),
    choose(HEAR, ["16", "60"], 1, audio="sixty", row=True, vary=True, explain=f"sixty là 60: {TY}.", review=["w3-l2/60", "w3-l2/13-30"]),
    choose(HEAR, ["17", "70"], 0, audio="seventeen", row=True, vary=True, explain=f"seventeen là 17: {TEEN}.", review=["w3-l1/17", "w3-l2/13-30"]),
    choose(HEAR, ["18", "80"], 1, audio="eighty", row=True, vary=True, explain=f"eighty là 80: {TY}.", review=["w3-l2/80", "w3-l2/13-30"]),
    choose(HEAR, ["19", "90"], 1, audio="ninety", row=True, vary=True, explain=f"ninety là 90: {TY}.", review=["w3-l2/90", "w3-l2/13-30"]),
    choose("Nghe hai số. Hai số giống nhau hay khác nhau?", ["Giống", "Khác"], 1, audio=["fifteen", "fifty"], row=True, vary=True, explain="Số đầu là fifteen (15), số sau là fifty (50)."),
    choose("Nghe người thu ngân rồi chọn tổng tiền.", ["$14", "$40"], 1, audio="t40", row=True, tags=True, explain="Your total is forty dollars: 40 đô.", review=["w3-l2/40"]),
    choose("Nghe người thu ngân rồi chọn tổng tiền.", ["$13", "$30"], 0, audio="t13", row=True, tags=True, explain="Your total is thirteen dollars: 13 đô. Bạn nghe được âm /n/ trước dollars.", review=["w3-l1/13"]),
])

L.audio["m_tens"] = {"text": "twenty, thirty, forty, fifty, sixty, seventy, eighty, ninety, one hundred.", "voice": "af_bella",
                     "spell": [IPA[w] + "." for w in TENS] + ["wˈʌn hˈʌndɹəd."], "gap": 0.3}
L.say("m_ask", "Sorry? Fifteen or fifty?", "lan", ipa="sˈɑːɹi? fˌɪftˈiːn ɔːɹ fˈɪfti?")
PAIR_FOCUS = "Nghe xem số có teen có âm /n/ ở cuối và dài hơn số có ty không."
L.part("noi", "Nói", [
    text(None, "Bạn đọc theo mẫu, thu âm lại, rồi nghe bản thu. Với các cặp số, bạn đọc số có teen dài và rõ âm /n/, số có ty ngắn và gọn."),
    speak("tens", "Đọc các số tròn chục.", "m_tens", "twenty, thirty, forty, fifty, sixty, seventy, eighty, ninety, one hundred",
          focus="Nghe xem mỗi số tròn chục có nhấn ở âm tiết đầu không.", check=False),
    speak("p13", "Đọc cặp thirteen và thirty.", "p_thirteen", "thirteen, thirty, thirteen, thirty", focus=PAIR_FOCUS, check=False),
    speak("p15", "Đọc cặp fifteen và fifty.", "p_fifteen", "fifteen, fifty, fifteen, fifty", focus=PAIR_FOCUS, check=False),
    speak("p18", "Đọc cặp eighteen và eighty.", "p_eighteen", "eighteen, eighty, eighteen, eighty", focus=PAIR_FOCUS, check=False),
    speak("ask", "Người thu ngân báo tổng tiền mà bạn nghe chưa rõ. Bạn hỏi lại.", "m_ask", "Sorry? Fifteen or fifty?", ask="d1",
          focus="Nghe xem hai số trong câu của bạn có khác nhau rõ không."),
])

L.say("w_ask", "Fifteen or fifty?", "lan", ipa="fˌɪftˈiːn ɔːɹ fˈɪfti?")
L.say("one_five", "One five.", "staff", ipa="wˈʌn fˈaɪv")
NUM = "Nghe một số rồi gõ lại bằng chữ số."
L.part("viet", "Viết", [
    number("forty", "40", prompt=NUM, vary=True, review=["w3-l2/40"]),
    number("sixteen", "16", prompt=NUM, vary=True, review=["w3-l1/16"]),
    number("ninety", "90", prompt=NUM, vary=True, review=["w3-l2/90"]),
    dictation("w_ask", "Fifteen or fifty?", review=["w3-l2/fifteen-or-fifty"]),
])

for n, w in zip(range(30, 100, 10), TENS[1:]):
    L.card(str(n), w, f"{n} {SHOW[w]}", w)
for id, en, vi, a in [
    ("100", "one hundred", "100 /wʌn ˈhʌndrəd/", "one_hundred"),
    ("13-30", "thirteen, thirty", "13 và 30: teen dài, có /n/ cuối; ty ngắn", "p_thirteen"),
    ("fifteen-or-fifty", "Fifteen or fifty?", "Mười lăm hay năm mươi? (hỏi lại)", "w_ask"),
    ("one-five", "One five.", "Một, năm. (đọc từng chữ số của 15)", "one_five"),
]:
    L.card(id, en, vi, a)
L.save()
