import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import ORD, nth, ONES

L = Lesson(
    "w5-l2", "Số thứ tự và âm /θ/ cuối từ",
    "Hết bài này, bạn nói được các số thứ tự từ first đến tenth, đọc được âm /θ/ ở cuối fourth, fifth, sixth, và nghe ra four với fourth.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, mười số thứ tự và năm cặp từ",
    realTask="Hôm nay, bạn đếm một dãy vật theo thứ tự bằng tiếng Anh, như các bậc cầu thang hay các tầng nhà: first, second, third. Bạn giữ đầu lưỡi giữa hai hàm răng ở cuối fourth, fifth, sixth.",
    canDo=["Nói các số thứ tự từ first đến tenth.", "Đọc âm /θ/ ở cuối fourth, fifth, sixth, month.", "Nghe ra four với fourth, ten với tenth."],
)

dlg = L.dialogue("Hôm nay ngày mấy", [
    ("minh", "d1", "What's the date today?", [("What's", "là gì"), ("the date", "ngày tháng"), ("today?", "hôm nay?")], "Hôm nay ngày mấy?"),
    ("lan", "d2", "It's the fifth.", [("It's", "hôm nay là"), ("the fifth.", "ngày mùng năm.")], "Hôm nay mùng năm."),
    ("minh", "d3", "The fifth or the sixth?", [("The fifth", "mùng năm"), ("or", "hay"), ("the sixth?", "mùng sáu?")], "Mùng năm hay mùng sáu?"),
    ("lan", "d4", "The fifth. My birthday is on the sixth!", [("The fifth.", "mùng năm."), ("My birthday", "sinh nhật tôi"), ("is on the sixth!", "là vào mùng sáu!")], "Mùng năm. Sinh nhật tôi là mùng sáu!"),
])
L.audio["d1"]["contour"] = "fall"

FIRST10 = list(range(1, 11))
VI = ["thứ nhất", "thứ hai", "thứ ba", "thứ tư", "thứ năm", "thứ sáu", "thứ bảy", "thứ tám", "thứ chín", "thứ mười"]
SHOW = ["/fɜːrst/", "/ˈsɛkənd/", "/θɜːrd/", "/fɔːrθ/", "/fɪfθ/", "/sɪksθ/", "/ˈsɛvənθ/", "/eɪtθ/", "/naɪnθ/", "/tɛnθ/"]
PAIRS = [("four", "fourth"), ("six", "sixth"), ("seven", "seventh"), ("nine", "ninth"), ("ten", "tenth")]
for n in FIRST10:
    L.word(ORD[n], vary=True)
for a, b in PAIRS:
    L.word(a, vary=True)
    L.pair(f"p_{a}", a, b)
L.word("month"); L.word("months"); L.word("birth")

L.part("nghe", "Nghe", [
    text("Mùng năm hay mùng sáu", "Minh hỏi Lan hôm nay ngày mấy. Bạn nghe đoạn hội thoại ba lượt, rồi nghe mười số thứ tự và năm cặp từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Mười số thứ tự đầu tiên", "layout": "list",
     "lines": [{"speaker": "doc", "audio": ORD[n], "chunks": [{"en": ORD[n], "vi": f"{nth(n)} · {VI[n - 1]} · {SHOW[n - 1]}", "audio": ORD[n]}]} for n in FIRST10]},
    {"type": "listen", "pass": 1, "title": "Số đếm và số thứ tự", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": str(ONES.index(a)), "audio": a}, {"en": b, "vi": nth(ONES.index(a)), "audio": b}]} for a, b in PAIRS]},
])

L.say("the_fifth", "the fifth", "lan")
L.say("on_the_sixth", "on the sixth", "lan")
L.part("hoc", "Học", [
    text("Số thứ tự để làm gì",
         "Số đếm cho biết có bao nhiêu: one, two, three. Số thứ tự cho biết đứng thứ mấy: {{first}}, {{second}}, {{third}}.",
         "Tiếng Anh dùng số thứ tự để nói ngày trong tháng, tầng nhà, và lần thứ mấy. Vì vậy bạn cần chúng ngay khi nói ngày sinh."),
    text("Ba số đầu có dạng riêng",
         "Ba số thứ tự đầu tiên không giống số đếm: one thành {{first}}, two thành {{second}}, three thành {{third}}.",
         "Khi viết bằng chữ số, người ta thêm hai chữ cái cuối của từ: 1st, 2nd, 3rd."),
    text("Từ thứ tư trở đi: thêm th",
         "Từ số bốn trở đi, bạn thêm th vào số đếm: {{fourth}}, {{sixth}}, {{seventh}}, {{tenth}}. Viết bằng chữ số là 4th, 6th, 7th, 10th.",
         "Ba từ đổi chữ viết một chút: five thành {{fifth}}, eight thành {{eighth}}, nine thành {{ninth}}."),
    text("Âm /θ/ ở cuối từ",
         "th ở cuối các từ này là âm /θ/ bạn đã gặp trong three và thank you ở tuần 1. Bạn đặt đầu lưỡi giữa hai hàm răng rồi thổi hơi ra, không rung.",
         "Người Việt hay bỏ âm này, hoặc đổi nó thành /t/. Khi đó fourth nghe thành four hoặc fort, và người nghe không biết bạn nói số đếm hay số thứ tự: {{p_four}} {{p_ten}}"),
    text("Khi /θ/ đứng sau một phụ âm khác",
         "Trong {{fifth}} và {{sixth}}, /θ/ đứng ngay sau /f/ và /ks/. Bạn đọc chậm từng âm rồi nối lại, không chen nguyên âm vào giữa.",
         "{{month}} kết thúc bằng /nθ/. Dạng số nhiều {{months}} có thêm /s/, và người bản ngữ cũng thường đọc lướt /θ/ trong từ này."),
    text("the và on",
         "Khi chỉ nói ngày, không kèm tháng, bạn thêm the: {{the_fifth|ngày mùng năm}}.",
         "Trước một ngày cụ thể, bạn dùng on: {{on_the_sixth|vào mùng sáu}}."),
])

for w in ("late", "let", "half", "have", "thirteen", "thirty", "she", "see"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
TH = "có âm /θ/ ở cuối, nên là số thứ tự"
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới số đếm và số thứ tự", "Bốn câu đầu ôn lại các cặp của những tuần trước. Sau đó là các cặp của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain="late có âm /eɪ/: dài, và miệng khép dần lại.", review=["w4-l2/late"]),
    choose(WORD, ["half", "have"], 1, audio="have", row=True, vary=True, explain="have kết thúc bằng /v/: có rung.", review=["w3-l4/half"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["13", "30"], 0, audio="thirteen", row=True, vary=True, explain="thirteen là 13: có âm /n/ ở cuối và đuôi dài.", review=["w3-l2/13-30"]),
    choose(WORD, ["see", "she"], 0, audio="see", row=True, vary=True, explain="see bắt đầu bằng /s/.", review=["w2-l4/she"]),
    choose(WORD, ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain=f"fourth {TH}.", review=["w5-l2/4th"]),
    choose(WORD, ["four", "fourth"], 0, audio="four", row=True, vary=True, explain="four không có /θ/ ở cuối, nên là số đếm.", review=["w5-l2/4th"]),
    choose(WORD, ["six", "sixth"], 1, audio="sixth", row=True, vary=True, explain=f"sixth {TH}.", review=["w5-l2/6th"]),
    choose(WORD, ["ten", "tenth"], 0, audio="ten", row=True, vary=True, explain="ten không có /θ/ ở cuối, nên là số đếm.", review=["w5-l2/10th"]),
    choose(WORD, ["nine", "ninth"], 1, audio="ninth", row=True, vary=True, explain=f"ninth {TH}.", review=["w5-l2/9th"]),
    choose(WORD, ["seven", "seventh"], 1, audio="seventh", row=True, vary=True, explain=f"seventh {TH}.", review=["w5-l2/7th"]),
    choose("Nghe một số thứ tự rồi chọn cách viết bằng chữ số.", ["1st", "3rd", "5th"], 1, audio="third", row=True, vary=True, explain="third là 3rd, thứ ba.", review=["w5-l2/3rd"]),
    choose("Nghe một số thứ tự rồi chọn cách viết bằng chữ số.", ["2nd", "7th", "6th"], 0, audio="second", row=True, vary=True, explain="second là 2nd, thứ hai.", review=["w5-l2/2nd"]),
    choose("5th đọc thế nào?", ["fiveth", "fifth", "five"], 1, row=True, explain="five đổi thành fifth: chữ v thành f, rồi thêm th.", review=["w5-l2/5th"]),
])

L.say("m_a", "first, second, third.", "lan")
L.seq("m_b", ["fourth", "fifth", "sixth", "seventh"])
L.seq("m_c", ["eighth", "ninth", "tenth"], voice="am_fenrir")   # giọng đọc rõ eighth nhất
L.say("m_fifth", "It's the fifth.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("a", "Đọc ba số thứ tự đầu tiên.", "m_a", "first, second, third", focus="Nghe xem cuối first có /st/, và cuối second, third có /d/ không.", check=False),
    speak("b", "Đọc bốn số thứ tự tiếp theo.", "m_b", "fourth, fifth, sixth, seventh", focus="Nghe xem cuối mỗi từ có tiếng gió của /θ/ không.", check=False),
    speak("c", "Đọc ba số thứ tự cuối.", "m_c", "eighth, ninth, tenth", focus="Nghe xem cuối mỗi từ có /θ/, hay bạn đã đọc thành eight, nine, ten.", check=False),
    speak("fifth", "Nói rằng hôm nay là mùng năm.", "m_fifth", "It's the fifth.", focus="Nghe xem fifth có đủ /f/ rồi /θ/ ở cuối không."),
])

W = "Nghe một số thứ tự rồi gõ lại bằng chữ."
L.part("viet", "Viết", [
    dictation("first", "first", prompt=W, review=["w5-l2/1st"]),
    dictation("third", "third", prompt=W, review=["w5-l2/3rd"]),
    dictation("fifth", "fifth", prompt=W, review=["w5-l2/5th"]),
    dictation("m_fifth", "It's the fifth.", review=["w5-l2/the-fifth"]),
])

for n in FIRST10:
    L.card(nth(n), ORD[n], f"{nth(n)}, {VI[n - 1]} {SHOW[n - 1]}", ORD[n])
L.card("the-fifth", "It's the fifth.", "Hôm nay mùng năm.", "m_fifth")
L.card("on-the-sixth", "on the sixth", "vào mùng sáu", "on_the_sixth")
L.card("whats-the-date", "What's the date today?", "Hôm nay ngày mấy?", "d1")
L.save()
