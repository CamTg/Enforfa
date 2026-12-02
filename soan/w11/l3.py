import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l3", "I work at a restaurant.",
    "Hết bài này, bạn nói được mình làm ở đâu với I work at…, hỏi được Where do you work?, và nói được ngày làm, giờ làm của mình.",
    ["lan", "anna"],
    realTask="Hôm nay, bạn nói to ba câu thật về công việc của mình: bạn làm ở đâu, làm những ngày nào, từ mấy giờ tới mấy giờ. Nếu bạn không đi làm, bạn nói về một người trong nhà: My husband works at…, My daughter works at…",
    canDo=["Nói nơi làm việc: I work at…", "Hỏi Where do you work?", "Nói ngày và giờ làm: from Monday to Friday, from nine to five."],
)

dlg = L.dialogue("Chuyện công việc", [
    ("anna", "d1", "Where do you work, Lan?", [("Where", "ở đâu"), ("do you work,", "chị làm việc,"), ("Lan?", "Lan?")], "Chị làm ở đâu vậy, Lan?"),
    ("lan", "d2", "I work at a restaurant. It's on Main Street.", [("I work", "tôi làm"), ("at a restaurant.", "ở một nhà hàng."), ("It's", "nó ở"), ("on Main Street.", "trên đường Main.")], "Tôi làm ở một nhà hàng. Nó ở trên đường Main."),
    ("anna", "d3", "Do you work on weekends?", [("Do you work", "chị có làm"), ("on weekends?", "vào cuối tuần không?")], "Chị có làm cuối tuần không?"),
    ("lan", "d4", "Yes, I do. I work from Tuesday to Saturday.", [("Yes, I do.", "có."), ("I work", "tôi làm"), ("from Tuesday", "từ thứ Ba"), ("to Saturday.", "tới thứ Bảy.")], "Có. Tôi làm từ thứ Ba tới thứ Bảy."),
    ("anna", "d5", "I work at the hospital, from seven to three.", [("I work", "tôi làm"), ("at the hospital,", "ở bệnh viện,"), ("from seven", "từ bảy giờ"), ("to three.", "tới ba giờ.")], "Tôi làm ở bệnh viện, từ bảy giờ tới ba giờ."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

for w in ("restaurant", "hotel", "factory", "hospital", "work"):
    L.word(w)
L.say("nail_salon", "nail salon", "lan")
L.say("i_work_at", "I work at a restaurant.", "lan")
L.say("where_work", "Where do you work?", "anna", contour="fall")
L.say("at_home", "I work at home.", "lan")
L.say("at_city", "I work at City Market.", "lan")
L.say("mon_fri", "I work from Monday to Friday.", "anna")
L.say("nine_five", "I work from nine to five.", "anna")
L.say("do_you_work", "Do you work on weekends?", "anna", contour="rise")
L.say("yes_i_do", "Yes, I do.", "lan")
L.say("no_i_dont", "No, I don't.", "lan")
L.say("he_works", "My husband works at a factory.", "lan")
L.say("i_dont_work", "I don't work on Sunday.", "lan")

L.part("nghe", "Nghe", [
    text("Anna hỏi tiếp", "Hai người hàng xóm nói chuyện thêm về công việc. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("I work at…",
         "Để nói nơi làm việc, bạn dùng I work at rồi tới nơi ấy: {{i_work_at|Tôi làm ở một nhà hàng.}}",
         "At là từ bạn đã dùng trong at home, at work, at the store ở tuần 2. Nó chỉ một điểm, một nơi cụ thể.",
         "Câu I'm a cook nói bạn là ai. Câu I work at a restaurant nói bạn làm ở đâu. Hai câu thường đi liền nhau."),
    text("Vài nơi làm việc",
         "{{restaurant|nhà hàng}}, {{hotel|khách sạn}}, {{factory|nhà máy}}, {{hospital|bệnh viện}}, {{nail_salon|tiệm làm móng}}.",
         "Nói chung chung thì dùng a: at a hotel. Nói tên riêng của nơi ấy thì không có a: {{at_city|Tôi làm ở City Market.}}",
         "Làm tại nhà thì nói {{at_home|Tôi làm việc ở nhà.}}"),
    text("Where do you work?",
         "{{where_work|Bạn làm ở đâu?}} Câu hỏi này có do, giống Do you have…? của tuần 2 và What do you do? của bài 1.",
         "Câu hỏi có hoặc không cũng mở bằng Do: {{do_you_work|Bạn có làm cuối tuần không?}} Bạn đáp {{yes_i_do|Có.}} hoặc {{no_i_dont|Không.}}"),
    text("Ngày làm và giờ làm",
         "Khuôn from… to… của tuần 4 dùng được cho cả ngày lẫn giờ: {{mon_fri|Tôi làm từ thứ Hai tới thứ Sáu.}} {{nine_five|Tôi làm từ chín giờ tới năm giờ.}}",
         "Để nói ngày nghỉ, bạn dùng don't: {{i_dont_work|Chủ nhật tôi không làm.}}"),
    text("Nói về người khác: works",
         "Khi nói về he, she hoặc một người khác, động từ có thêm s: {{he_works|Chồng tôi làm ở một nhà máy.}}",
         "Chữ s này đọc là /s/ sau work, theo đúng quy tắc của tuần 10. Người Việt hay quên nó vì tiếng Việt không đổi động từ theo người. Chặng 2 có bài riêng về điểm này; lúc này bạn chỉ cần nhận ra nó khi nghe."),
])

L.say("a1", "I work at a hotel.", "minh")
L.say("a2", "I work from Monday to Thursday.", "anna")
L.say("a3", "I work from eight to four.", "minh")
L.say("a4", "My wife works at a nail salon.", "minh")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["nhà hàng", "nhà máy", "khách sạn"], 1, audio="factory", row=True, explain="factory là nhà máy.", review=["w11-l3/factory"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Minh làm ở khách sạn.", "Minh làm ở bệnh viện.", "Minh làm ở nhà."], 0, audio="a1", explain="I work at a hotel.", review=["w11-l3/hotel"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Từ thứ Hai tới thứ Ba", "Từ thứ Hai tới thứ Năm", "Từ thứ Hai tới thứ Sáu"], 1, audio="a2", explain="from Monday to Thursday.", review=["w11-l3/mon-fri", "w9-l5/thursday"]),
    choose("Nghe một câu rồi chọn giờ làm đúng.", ["8:00 – 4:00", "8:00 – 5:00", "9:00 – 4:00"], 0, audio="a3", row=True, tags=True, explain="from eight to four.", review=["w11-l3/nine-five"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Vợ Minh làm ở tiệm làm móng.", "Minh làm ở tiệm làm móng.", "Vợ Minh làm ở nhà hàng."], 0, at=1, audio="a4", explain="My wife works at a nail salon.", review=["w11-l3/nail-salon", "w11-l3/he-works"]),
    choose("Chọn từ đúng: I work ___ a restaurant.", ["on", "at", "from"], 1, row=True, explain="Trước nơi làm việc dùng at.", review=["w11-l3/i-work-at"]),
    choose("Chọn từ đúng: I work ___ Monday ___ Friday.", ["at … on", "from … to", "in … at"], 1, row=True, explain="from… to…: từ… tới…", review=["w11-l3/mon-fri"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm a cook.", "I work at a restaurant.", "I'm from Vietnam."], 1, audio="where_work", explain="Where do you work? hỏi nơi làm việc.", review=["w11-l3/where-work"]),
    choose("Bạn không làm cuối tuần. Nghe câu hỏi rồi chọn câu đáp đúng.", ["No, I'm not.", "No, it isn't.", "No, I don't."], 2, audio="do_you_work", row=True, explain="Câu hỏi mở bằng Do, nên bạn đáp No, I don't.", review=["w11-l3/do-you-work"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Bạn làm ở đâu?\"", ["you", "Where", "work", "do"], ["Where", "do", "you", "work"], "where_work", "Bạn làm ở đâu?", review=["w11-l3/where-work"]),
])

L.say("m_full", "I work at a restaurant, from Tuesday to Saturday.", "lan")
L.say("q_what", "What do you do?", "anna", contour="fall")
L.say("a_cook", "I'm a cook.", "lan")
L.say("a_tue_sat", "Yes, I do. I work from Tuesday to Saturday.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nói về công việc thật của mình, hoặc của một người trong nhà. Câu mẫu là của Lan."),
    speak("where", "Anna hỏi bạn làm ở đâu. Bạn trả lời thật.", "i_work_at", "I work at [nơi làm việc].", ask="where_work", focus="Nghe xem cuối work có âm /k/, và at có đọc nhẹ không.", check=False),
    speak("when", "Nói bạn làm từ ngày nào tới ngày nào, hoặc từ mấy giờ tới mấy giờ.", "mon_fri", "I work from […] to […].", focus="Nghe xem from và to có nhẹ hơn tên ngày không.", check=False),
    speak("ask", "Hỏi một người mới quen xem họ làm ở đâu.", "where_work", "Where do you work?", focus="Nghe xem giọng bạn có đi xuống ở cuối câu không."),
    quick("work", ["Bây giờ bạn tập đáp ngay, trong vai Lan: đầu bếp, làm ở một nhà hàng, từ thứ Ba tới thứ Bảy."], [
        ("q_what", "a_cook", "I'm a cook.", ["w11-l1/im-a"]),
        ("where_work", "i_work_at", "I work at a restaurant.", ["w11-l3/i-work-at"]),
        ("do_you_work", "a_tue_sat", "Yes, I do. I work from Tuesday to Saturday.", ["w11-l3/mon-fri"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("i_work_at", "I work at a restaurant.", review=["w11-l3/i-work-at"]),
    dictation("where_work", "Where do you work?", review=["w11-l3/where-work"]),
    dictation("mon_fri", "I work from Monday to Friday.", review=["w11-l3/mon-fri"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ một câu thật về nơi bạn làm việc, hoặc nơi một người trong nhà làm việc.", "example": "I work at a restaurant.",
     "pattern": "^(i work|my [a-z]+ works) (at|in|from) [a-z0-9 ]+$", "patternOk": "Đúng khuôn rồi: work at, rồi tới nơi làm việc.",
     "patternHelp": "Bạn bắt đầu bằng I work at, rồi tới nơi làm việc. Ví dụ:"},
])

for id, en, vi, a in [
    ("i-work-at", "I work at a restaurant.", "Tôi làm ở một nhà hàng.", "i_work_at"), ("where-work", "Where do you work?", "Bạn làm ở đâu?", "where_work"),
    ("restaurant", "restaurant", "nhà hàng", "restaurant"), ("hotel", "hotel", "khách sạn", "hotel"), ("factory", "factory", "nhà máy", "factory"), ("nail-salon", "nail salon", "tiệm làm móng", "nail_salon"),
    ("mon-fri", "I work from Monday to Friday.", "Tôi làm từ thứ Hai tới thứ Sáu.", "mon_fri"), ("nine-five", "I work from nine to five.", "Tôi làm từ chín giờ tới năm giờ.", "nine_five"),
    ("do-you-work", "Do you work on weekends?", "Bạn có làm cuối tuần không?", "do_you_work"), ("he-works", "My husband works at a factory.", "Chồng tôi làm ở một nhà máy.", "he_works"),
]:
    L.card(id, en, vi, a)
L.save()
