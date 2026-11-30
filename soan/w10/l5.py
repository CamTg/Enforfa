import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l5", "Can I have a coffee, please?",
    "Hết bài này, bạn hỏi mua được một món ở quầy với Can I have…, please?, nói được số lượng, hiểu câu Anything else? và trả lời được.",
    ["lan", "staff"],
    realTask="Hôm nay, ở một quầy cà phê, tiệm bánh hay quầy đồ ăn, bạn gọi một món bằng tiếng Anh: Can I have a…, please? Khi được hỏi Anything else?, bạn đáp No, thank you. hoặc gọi thêm một món.",
    canDo=["Hỏi mua bằng Can I have…, please?", "Nói số lượng: a coffee, two donuts.", "Hiểu Anything else? và đáp lại."],
)

dlg = L.dialogue("Ở tiệm bánh", [
    ("staff", "d1", "Hi. Can I help you?", [("Hi.", "chào chị."), ("Can I help you?", "tôi giúp gì được chị?")], "Chào chị. Chị cần gì ạ?"),
    ("lan", "d2", "Hi. Can I have a coffee, please?", [("Hi.", "chào chị."), ("Can I have", "cho tôi"), ("a coffee,", "một cà phê,"), ("please?", "được không?")], "Chào chị. Cho tôi một cà phê."),
    ("staff", "d3", "Sure. Anything else?", [("Sure.", "vâng."), ("Anything else?", "còn gì nữa không ạ?")], "Vâng. Chị lấy gì nữa không ạ?"),
    ("lan", "d4", "Yes. Two donuts, please.", [("Yes.", "có."), ("Two donuts,", "hai cái bánh donut,"), ("please.", "ạ.")], "Có. Cho tôi hai cái bánh donut."),
    ("staff", "d5", "A coffee and two donuts. That's six fifty.", [("A coffee", "một cà phê"), ("and two donuts.", "và hai bánh donut."), ("That's", "tất cả là"), ("six fifty.", "6 đô 50.")], "Một cà phê và hai bánh donut. Tất cả là 6 đô 50."),
    ("lan", "d6", "Here you go.", [("Here you go.", "tôi gửi chị.")], "Tôi gửi chị."),
    ("staff", "d7", "Thank you. Have a nice day!", [("Thank you.", "cảm ơn chị."), ("Have a nice day!", "chúc chị một ngày vui!")], "Cảm ơn chị. Chúc chị một ngày vui!"),
])
L.audio["d1"]["contour"] = "rise"
L.audio["d2"]["contour"] = "rise"
L.audio["d3"]["contour"] = "rise"

for w in ("coffee", "donut", "donuts", "small", "large"):
    L.word(w)
L.say("can_i_have", "Can I have a coffee, please?", "lan", contour="rise")
L.say("can_i_help", "Can I help you?", "staff", contour="rise")
L.say("anything_else", "Anything else?", "staff", contour="rise")
L.say("no_thanks", "No, thank you.", "lan")
L.say("thats_all", "That's all.", "lan")
L.say("two_donuts", "Two donuts, please.", "lan")
L.say("thats_650", "That's six fifty.", "staff")
L.say("a_bag", "Can I have a bag, please?", "lan", contour="rise")
for w in ("water", "tea", "sandwich"):
    L.word(w)
L.say("small_coffee", "a small coffee", "lan")
L.say("sure", "Sure.", "staff")

L.part("nghe", "Nghe", [
    text("Lan mua cà phê", "Sáng thứ Bảy, Lan ghé một tiệm bánh. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Can I have…, please?",
         "Đây là câu lịch sự và thông dụng nhất để hỏi mua hoặc xin một thứ: {{can_i_have|Cho tôi một cà phê.}}",
         "Sau Can I have là món bạn muốn, cuối câu thêm please. Về hình thức đây là câu hỏi, nên giọng đi lên ở cuối. Ở tuần 4, bạn đã nghe nhân viên dùng đúng khuôn này: Can I have your last name, please?",
         "Tiếng Việt nói \"cho tôi…\". Nếu dịch thẳng thành Give me… thì trong tiếng Anh nghe như ra lệnh. Bạn dùng Can I have… để tránh điều đó."),
    text("Người bán mở lời",
         "Người bán thường mở đầu bằng {{can_i_help|Tôi giúp gì được bạn?}} Bạn không cần đáp yes; bạn nói luôn món mình muốn."),
    text("Số lượng",
         "Một món thì dùng a hoặc an: a coffee, an orange juice. Từ hai món trở lên thì nói số và thêm s: {{two_donuts|Cho tôi hai cái bánh donut.}}",
         "Khi đã rõ là bạn đang gọi món, bạn có thể bỏ Can I have và chỉ nói món cộng với please, như Lan làm ở câu thứ hai."),
    text("Vài món ở quầy",
         "{{coffee|cà phê}}, {{tea|trà}}, {{water|nước}}, {{donut|bánh donut}}, {{sandwich|bánh mì kẹp}}.",
         "Đồ uống thường có cỡ: {{small_coffee|một cà phê cỡ nhỏ}}. Bạn đặt small, medium hoặc large trước tên món."),
    text("Anything else?",
         "Sau mỗi món, người bán hỏi {{anything_else|Còn gì nữa không?}} Nếu đủ rồi, bạn đáp {{no_thanks|Không, cảm ơn.}} hoặc {{thats_all|Vậy thôi.}}",
         "Nếu muốn thêm, bạn nói Yes rồi gọi món tiếp theo."),
    text("Nghe tổng tiền",
         "Người bán nhắc lại các món rồi báo tiền: {{thats_650|Tất cả là 6 đô 50.}} That's ở đây có cùng nghĩa với Your total is của tuần 3.",
         "Câu Can I have… dùng được ở mọi nơi bạn cần xin một thứ: {{a_bag|Cho tôi xin một cái túi.}}"),
])

L.say("o1", "Can I have two coffees, please?", "minh", contour="rise")
L.say("o2", "Can I have a large tea, please?", "lan", contour="rise")
L.say("o3", "A sandwich and a water, please.", "minh")
L.say("t1", "That's eight twenty-five.", "staff")
L.say("t2", "That's four fifteen.", "staff", teen=True)
L.part("luyen", "Luyện", [
    choose("Bạn muốn mua một cốc cà phê. Câu nào lịch sự?", ["Give me a coffee.", "Can I have a coffee, please?", "I have a coffee."], 1, explain="Can I have…, please? là cách hỏi mua lịch sự.", review=["w10-l5/can-i-have"]),
    choose("Nghe một câu gọi món rồi chọn ý đúng.", ["Một cà phê", "Hai cà phê", "Hai trà"], 1, audio="o1", row=True, explain="Can I have two coffees, please?", review=["w10-l5/can-i-have", "w10-l2/z"]),
    choose("Nghe một câu gọi món rồi chọn ý đúng.", ["Một trà cỡ lớn", "Một trà cỡ nhỏ", "Một cà phê cỡ lớn"], 0, audio="o2", explain="Can I have a large tea, please?", review=["w10-l5/tea", "w10-l3/sml"]),
    choose("Nghe một câu gọi món rồi chọn ý đúng.", ["Một bánh mì kẹp và một cà phê", "Hai bánh mì kẹp và một nước", "Một bánh mì kẹp và một nước"], 2, audio="o3", explain="A sandwich and a water, please.", review=["w10-l5/sandwich", "w10-l5/water"]),
    choose("Bạn đã gọi đủ món. Nghe câu hỏi rồi chọn câu đáp đúng.", ["No, thank you.", "Yes, I do.", "It's a coffee."], 0, at=1, audio="anything_else", row=True, explain="Anything else? hỏi bạn lấy gì nữa không.", review=["w10-l5/anything-else"]),
    choose("Người bán nói Can I help you? Bạn đáp thế nào?", ["Yes, you can.", "Can I have a tea, please?", "I'm fine, thank you."], 1, explain="Bạn nói luôn món mình muốn.", review=["w10-l5/can-i-help"]),
    choose("Nghe tổng tiền rồi chọn số đúng.", ["$8.25", "$8.52", "$18.25"], 0, audio="t1", row=True, tags=True, explain="eight twenty-five: 8 đô 25.", review=["w3-l3/twelve-fifty"]),
    choose("Nghe tổng tiền rồi chọn số đúng.", ["$4.50", "$4.15", "$14.15"], 1, audio="t2", row=True, tags=True, explain="four fifteen: 4 đô 15.", review=["w3-l2/13-30"]),
    choose("Chọn từ đúng: Can I have two ___, please?", ["donut", "donuts"], 1, row=True, explain="Hai cái thì thêm s.", review=["w10-l5/two-donuts"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Cho tôi một cà phê.\"", ["have", "coffee", "Can", "a", "I", "please"], ["Can", "I", "have", "a", "coffee", "please"], "can_i_have", "Cho tôi một cà phê.", review=["w10-l5/can-i-have"]),
])

L.say("m_order", "Can I have a small coffee and a donut, please?", "lan", contour="rise")
L.say("m_two", "Yes. Two donuts, please.", "lan")
L.say("q_size", "Small, medium, or large?", "staff")
L.say("a_small", "Small, please.", "lan")
L.say("q_here", "For here or to go?", "staff")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("order", "Người bán hỏi bạn cần gì. Bạn gọi một món bạn thật sự hay mua.", "m_order", "Can I have [a / an / số] […], please?", ask="can_i_help",
          focus="Nghe xem bạn có nói please ở cuối, và giọng có đi lên không.", check=False),
    speak("bag", "Xin một cái túi.", "a_bag", "Can I have a bag, please?", focus="Nghe xem bag có nguyên âm dài và khép lại bằng /ɡ/ không."),
    quick("counter", ["Bây giờ bạn tập đáp ngay, trong vai Lan ở quầy: một cà phê cỡ nhỏ, không lấy gì thêm.",
                      "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("can_i_help", "can_i_have", "Can I have a coffee, please?", ["w10-l5/can-i-have"]),
        ("q_size", "a_small", "Small, please.", ["w10-l3/sml"]),
        ("anything_else", "no_thanks", "No, thank you.", ["w10-l5/anything-else"]),
        ("q_here", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị dùng ở đây hay mang đi?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
])

L.part("viet", "Viết", [
    dictation("can_i_have", "Can I have a coffee, please?", review=["w10-l5/can-i-have"]),
    dictation("anything_else", "Anything else?", review=["w10-l5/anything-else"]),
    dictation("two_donuts", "Two donuts, please.", review=["w10-l5/two-donuts"]),
    number("t1", "8.25", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", review=["w3-l3/twelve-fifty"]),
])

for id, en, vi, a in [
    ("can-i-have", "Can I have a coffee, please?", "Cho tôi một cà phê.", "can_i_have"), ("can-i-help", "Can I help you?", "Tôi giúp gì được bạn?", "can_i_help"),
    ("anything-else", "Anything else?", "Còn gì nữa không?", "anything_else"), ("thats-all", "That's all.", "Vậy thôi.", "thats_all"),
    ("two-donuts", "Two donuts, please.", "Cho tôi hai cái bánh donut.", "two_donuts"), ("thats-650", "That's six fifty.", "Tất cả là 6 đô 50.", "thats_650"),
    ("coffee", "coffee", "cà phê", "coffee"), ("tea", "tea", "trà", "tea"), ("water", "water", "nước", "water"), ("sandwich", "sandwich", "bánh mì kẹp", "sandwich"),
]:
    L.card(id, en, vi, a)
L.save()
