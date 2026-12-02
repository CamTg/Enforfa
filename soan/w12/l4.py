import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l4", "Ôn tuần 9 đến 11",
    "Bài này ôn ba tuần cuối chặng: thời tiết, cảm giác, các ngày trong tuần, hỏi giá và hỏi mua, nghề nghiệp và lời tự giới thiệu. Bài cũng ôn giọng lên xuống và nhịp mạnh nhẹ của câu.",
    ["doc", "lan", "staff", "minh", "anna"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và mười bốn câu ôn",
    realTask="Hôm nay, bạn nói lại lời tự giới thiệu sáu câu của mình một lần, không nhìn giấy. Rồi bạn nói thêm ba câu: hôm nay trời thế nào, bạn thấy thế nào, và ngày mai là thứ mấy.",
    canDo=["Theo được một cuộc trao đổi ở quầy: gọi món, hỏi giá, nghe tổng tiền, nói chuyện thời tiết.", "Biết những điểm nào của tuần 9 đến tuần 11 còn cần ôn."],
)

dlg = L.dialogue("Sáng Chủ nhật ở tiệm bánh", [
    ("staff", "r1", "Hi. Can I help you?", [("Hi.", "chào chị."), ("Can I help you?", "tôi giúp gì được chị?")], "Chào chị. Chị cần gì ạ?"),
    ("lan", "r2", "Can I have a small coffee, please?", [("Can I have", "cho tôi"), ("a small coffee,", "một cà phê cỡ nhỏ,"), ("please?", "được không?")], "Cho tôi một cà phê cỡ nhỏ."),
    ("staff", "r3", "Sure. Anything else?", [("Sure.", "vâng."), ("Anything else?", "còn gì nữa không ạ?")], "Vâng. Chị lấy gì nữa không ạ?"),
    ("lan", "r4", "How much are these donuts?", [("How much", "bao nhiêu tiền"), ("are these donuts?", "mấy cái bánh donut này?")], "Mấy cái bánh donut này bao nhiêu tiền?"),
    ("staff", "r5", "They're two dollars each.", [("They're", "chúng giá"), ("two dollars", "hai đô"), ("each.", "một cái.")], "Hai đô một cái."),
    ("lan", "r6", "Two donuts, please.", [("Two donuts,", "hai cái bánh donut,"), ("please.", "ạ.")], "Cho tôi hai cái."),
    ("staff", "r7", "That's six twenty-five. It's cold today!", [("That's", "tất cả là"), ("six twenty-five.", "6 đô 25."), ("It's cold", "trời lạnh"), ("today!", "hôm nay!")], "Tất cả là 6 đô 25. Hôm nay trời lạnh quá!"),
    ("lan", "r8", "Yes, it is. I'm cold and tired.", [("Yes, it is.", "vâng, lạnh thật."), ("I'm cold", "tôi thấy lạnh"), ("and tired.", "và mệt.")], "Vâng, lạnh thật. Tôi vừa lạnh vừa mệt."),
])
L.audio["r1"]["contour"] = "rise"
L.audio["r2"]["contour"] = "rise"
L.audio["r3"]["contour"] = "rise"
L.audio["r4"]["contour"] = "fall"

L.part("nghe", "Nghe", [
    text("Ba tuần cuối chặng trong một cuộc trao đổi", "Sáng Chủ nhật, Lan ghé tiệm bánh. Mọi câu trong đoạn này đều thuộc tuần 9 đến tuần 11, trừ từ each của tuần 3. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

for w in ("bed", "hat", "back"):
    L.word(w, vary=True)
L.say("s_weather", "It's sunny and seventy degrees.", "minh")
L.say("s_thirsty", "She's thirsty.", "lan")
L.say("s_thu", "See you on Thursday at ten.", "anna")
L.say("s_q", "You're hungry?", "minh", contour="rise")
L.say("s_those", "How much are those?", "lan", contour="fall")
L.say("s_work", "I work at a hotel from eight to four.", "anna")
L.say("q_do", "What do you do?", "anna", contour="fall")
L.say("s_two", "I have two jobs.", "minh")
WEEK = "Dallas · 3 days|Mon · Rain · 48° / 40°|Tue · Cloudy · 55° / 42°|Wed · Sunny · 66° / 47°"
RECEIPT = "SUNNY BAKERY|Coffee S   2.25|Donut  2 @ 2.00   4.00|Subtotal   6.25|Tax   0.52|TOTAL   6.77"
L.part("onlai", "Ôn lại", [
    text("Mười bốn câu của tuần 9 đến tuần 11", "App không chấm điểm phần này. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn."),
    choose("Nghe một câu rồi chọn ý đúng.", ["Nắng, 70 độ", "Nắng, 17 độ", "Mưa, 70 độ"], 0, audio="s_weather", row=True, explain="It's sunny and seventy degrees.", review=["w9-l1/sunny", "w9-l1/its-45"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bad", "bed"], 1, audio="bed", row=True, vary=True, explain="bed có âm /ɛ/: miệng khép hơn.", review=["w9-l2/bad"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cô ấy khát.", "Cô ấy đói.", "Cô ấy mệt."], 0, at=1, audio="s_thirsty", row=True, explain="She's thirsty.", review=["w9-l3/thirsty"]),
    choose("Nghe một câu rồi chọn: đó là câu kể hay câu hỏi?", ["Câu kể", "Câu hỏi"], 1, audio="s_q", row=True, explain="Giọng đi lên: You're hungry?", review=["w9-l4/rise"]),
    choose("Nghe một câu hẹn rồi chọn ý đúng.", ["Thứ Ba, lúc 10 giờ", "Thứ Năm, lúc 10 giờ", "Thứ Năm, lúc 2 giờ"], 1, audio="s_thu", explain="See you on Thursday at ten.", review=["w9-l5/thursday", "w9-l5/see-you"]),
    choose("Bạn nhìn dự báo rồi trả lời. Ngày nào ấm nhất?", ["Monday", "Tuesday", "Wednesday"], 2, tag=WEEK, row=True, explain="Wed có số cao nhất là 66°.", review=["w9-l6/high"]),
    choose("Nghe câu hỏi. Người hỏi nói về một món hay nhiều món?", ["Một món", "Nhiều món"], 1, audio="s_those", row=True, explain="How much are those? Are và those dùng cho nhiều món.", review=["w10-l3/these-those"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["hat", "hats"], 0, audio="hat", row=True, vary=True, explain="hat không có /s/ ở cuối.", review=["w10-l2/s"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bag", "back"], 1, audio="back", row=True, vary=True, explain="back: nguyên âm ngắn, kết thúc bằng /k/.", review=["w10-l4/bag"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Khách phải trả bao nhiêu?", ["$6.25", "$6.77", "$4.00"], 1, tag=RECEIPT, row=True, tags=True, explain="Dòng TOTAL ghi 6.77.", review=["w10-l6/total"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm a cashier.", "I'm tired.", "I work at a hotel."], 0, audio="q_do", explain="What do you do? hỏi nghề.", review=["w11-l1/what-do"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Làm ở khách sạn, từ 8 giờ tới 4 giờ", "Làm ở bệnh viện, từ 8 giờ tới 4 giờ", "Làm ở khách sạn, từ 4 giờ tới 8 giờ"], 0, audio="s_work", explain="I work at a hotel from eight to four.", review=["w11-l3/hotel", "w11-l3/nine-five"]),
    choose("Nghe một câu. Bạn nghe thấy to hay two?", ["to", "two"], 1, audio="s_two", row=True, explain="I have two jobs. Two là con số, đọc mạnh.", review=["w11-l4/to-two"]),
    choose("Câu nào đúng?", ["I'm cook.", "I'm a cook.", "I a cook."], 1, row=True, explain="Trước tên nghề cần có a.", review=["w11-l1/im-a"]),
])

L.say("m_weather", "It's cold and sunny today.", "lan")
L.say("m_full", "My name is Lan Nguyen. I'm from Vietnam. I live in Houston. I have a husband and two children. I'm a cook. I work at a restaurant.", "lan")
L.say("tell_me", "Tell me about yourself.", "staff")
L.say("q_weather", "How's the weather?", "minh", contour="fall")
L.say("q_else", "Anything else?", "staff", contour="rise")
L.say("a_no", "No, thank you.", "lan")
L.say("q_free", "Are you free on Sunday?", "anna", contour="rise")
L.say("a_free", "Yes, I am.", "lan")
L.say("p2", "They're two dollars each.", "staff")
L.say("m2", "Two dollars. I'll take them.", "lan")
L.part("noi", "Nói", [
    text(None, "Ở hai câu đầu, bạn nói thật về mình và về hôm nay. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("weather", "Nói hôm nay trời ở chỗ bạn thế nào.", "m_weather", "It's […] and […] today.", ask="q_weather", focus="Nghe xem giọng bạn có rơi xuống ở cuối câu không.", check=False),
    speak("full", "Tự giới thiệu bằng sáu câu, không nhìn giấy.", "m_full", "Tên. Quê. Nơi ở. Gia đình. Nghề. Nơi làm.", ask="tell_me", focus="Nghe xem từ mang ý có mạnh, từ nối có nhẹ không.", check=False),
    quick("bakery", ["Bây giờ bạn tập đáp ngay, trong vai Lan ở tiệm bánh: gọi một cà phê cỡ nhỏ, nghe giá bánh thì lấy, không mua gì thêm, và Chủ nhật thì rảnh."], [
        ("r1", "r2", "Can I have a small coffee, please?", ["w10-l5/can-i-have"]),
        ("p2", "m2", "Two dollars. I'll take them.", ["w10-l3/take-them"]),
        ("q_else", "a_no", "No, thank you.", ["w10-l5/anything-else"]),
        ("q_free", "a_free", "Yes, I am.", ["w9-l5/free"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("r4", "How much are these donuts?", review=["w10-l3/how-much-are"]),
    dictation("r8", "Yes, it is. I'm cold and tired.", review=["w9-l3/tired"]),
    number("r7", "6.25", prompt="Nghe câu của người bán rồi gõ lại tổng tiền bằng chữ số.", review=["w10-l5/thats-650"]),
])

L.card("two-each", "They're two dollars each.", "Hai đô một cái.", "p2")
L.save()
