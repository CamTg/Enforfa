import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một lần đi mua hàng, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "minh", "staff"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn làm trọn một lần mua hàng bằng tiếng Anh: hỏi giá một món, nhắc lại con số, nói I'll take it., trả tiền, rồi xin hoá đơn. Về nhà, bạn đọc lại hoá đơn và tìm dòng Subtotal, Tax, Total.",
    canDo=["Hỏi giá một món và nhiều món.", "Hỏi mua bằng Can I have…, please?", "Đọc được hoá đơn.", "Biết những phần nào của tuần 10 còn cần ôn."],
)

dlg = L.dialogue("Mua ô và cốc", [
    ("lan", "r1", "Excuse me. How much is this umbrella?", [("Excuse me.", "xin lỗi chị."), ("How much", "bao nhiêu tiền"), ("is this umbrella?", "cái ô này?")], "Xin lỗi chị. Cái ô này bao nhiêu tiền?"),
    ("staff", "r2", "It's nine dollars.", [("It's", "nó giá"), ("nine dollars.", "chín đô.")], "Chín đô."),
    ("lan", "r3", "And how much are these cups?", [("And how much", "còn bao nhiêu tiền"), ("are these cups?", "mấy cái cốc này?")], "Còn mấy cái cốc này bao nhiêu tiền?"),
    ("staff", "r4", "They're two for five dollars.", [("They're", "chúng giá"), ("two for", "hai cái"), ("five dollars.", "năm đô.")], "Hai cái năm đô."),
    ("lan", "r5", "OK. I'll take the umbrella and two cups.", [("OK.", "được."), ("I'll take", "tôi lấy"), ("the umbrella", "cái ô"), ("and two cups.", "và hai cái cốc.")], "Được. Tôi lấy cái ô và hai cái cốc."),
    ("staff", "r6", "That's fourteen dollars, plus tax. Anything else?", [("That's", "tất cả là"), ("fourteen dollars,", "mười bốn đô,"), ("plus tax.", "chưa thuế."), ("Anything else?", "còn gì nữa không ạ?")], "Mười bốn đô, chưa thuế. Chị lấy gì nữa không ạ?"),
    ("lan", "r7", "No, thank you. Can I have a receipt, please?", [("No, thank you.", "không, cảm ơn chị."), ("Can I have", "cho tôi xin"), ("a receipt,", "hoá đơn,"), ("please?", "được không?")], "Không, cảm ơn chị. Cho tôi xin hoá đơn."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "fall"
L.audio["r6"]["ipa"] = teen_ipa("That's fourteen dollars, plus tax. Anything else?")

L.part("nghe", "Nghe", [
    text("Một lần mua hàng trọn vẹn", "Bài này ôn lại cả tuần qua một lần mua hàng. Trời sắp mưa nên Lan mua một cái ô, tiện mua thêm mấy cái cốc. Bạn nghe ba lượt như mọi bài.",
         "Cụm two for five dollars và plus tax là của tuần 3."),
    *dlg,
])

for w in ("bag", "back", "hats", "hat", "boxes", "box", "these", "this"):
    L.word(w, vary=w in ("bag", "back", "hats", "hat", "boxes", "box"))
L.say("h1", "How much are those?", "minh", contour="fall")
L.say("h2", "They're sixteen dollars.", "staff", teen=True)
L.say("h3", "Can I have two teas, please?", "minh", contour="rise")
L.say("q_else", "Anything else?", "staff", contour="rise")
RECEIPT = "CORNER STORE|Umbrella   9.00|Cups  2 @ 2.50   5.00|Subtotal   14.00|Tax   1.16|TOTAL   15.16"
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Bạn cầm một cái mũ trên tay. Bạn hỏi giá bằng câu nào?", ["How much is this?", "How much are these?", "How much is that?"], 0, at=1, explain="Một món, ở gần: is this.", review=["w10-l1/how-much", "w10-l1/this-that"]),
    choose("Nghe câu hỏi. Người hỏi nói về món ở gần hay ở xa?", ["Ở gần", "Ở xa"], 1, audio="h1", row=True, explain="How much are those? Those chỉ nhiều món ở xa.", review=["w10-l3/these-those"]),
    choose("Nghe câu báo giá rồi chọn nhãn đúng.", ["$16", "$60"], 0, audio="h2", row=True, tags=True, explain="sixteen: 16. Có /n/ ở cuối và đuôi dài.", review=["w3-l2/13-30", "w10-l3/theyre"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["hat", "hats"], 1, audio="hats", row=True, vary=True, explain="hats có /s/ ở cuối.", review=["w10-l2/s"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["box", "boxes"], 0, audio="box", row=True, vary=True, explain="box chỉ có một âm tiết.", review=["w10-l2/iz"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bag", "back"], 1, audio="back", row=True, vary=True, explain="back: nguyên âm ngắn, kết thúc bằng /k/.", review=["w10-l4/bag"]),
    choose("Nghe một câu gọi món rồi chọn ý đúng.", ["Một trà", "Hai trà", "Hai cà phê"], 1, audio="h3", row=True, explain="Can I have two teas, please?", review=["w10-l5/can-i-have", "w10-l5/tea"]),
    choose("Bạn muốn gọi thêm một món. Nghe câu hỏi rồi chọn câu đáp đúng.", ["No, thank you.", "Yes. A donut, please.", "That's all."], 1, audio="q_else", explain="Bạn nói Yes rồi gọi món tiếp theo.", review=["w10-l5/anything-else"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Một cái cốc giá bao nhiêu?", ["$2.50", "$5.00", "$2.00"], 0, tag=RECEIPT, row=True, tags=True, explain="2 @ 2.50: hai cái, mỗi cái 2.50.", review=["w10-l6/two-at"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Khách phải trả bao nhiêu?", ["$14.00", "$1.16", "$15.16"], 2, tag=RECEIPT, row=True, tags=True, explain="Dòng TOTAL ghi 15.16.", review=["w10-l6/total"]),
])

L.say("m_ask", "Excuse me. How much is this?", "lan", contour="fall")
L.say("m_have", "Can I have a coffee, please?", "lan", contour="rise")
L.say("p9", "It's nine dollars.", "staff")
L.say("m9", "Nine. I'll take it.", "lan")
L.say("p5", "They're two for five dollars.", "staff")
L.say("m5", "Two for five. I'll take them.", "lan")
L.say("m_no", "No, thank you.", "lan")
L.say("q_rewards", "Do you have a rewards card?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Ở hai câu đầu, bạn nói như khi đi mua hàng thật. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("ask", "Bạn cầm một món đồ không có nhãn giá. Hỏi người bán.", "m_ask", "Excuse me. How much is this?", focus="Nghe xem cuối much có âm /tʃ/, và this có /s/ ở cuối không."),
    speak("have", "Ở quầy, gọi một món bạn hay mua.", "m_have", "Can I have [a / an / số] […], please?", focus="Nghe xem giọng bạn có đi lên ở please không.", check=False),
    quick("shop", ["Bây giờ bạn tập đáp ngay, trong vai Lan: nghe giá thì nhắc lại rồi nói lấy, và không mua gì thêm.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("p9", "m9", "Nine. I'll take it.", ["w10-l1/ill-take-it"]),
        ("p5", "m5", "Two for five. I'll take them.", ["w10-l3/take-them", "w3-l6/two-for-five"]),
        ("q_else", "m_no", "No, thank you.", ["w10-l5/anything-else"]),
        ("q_rewards", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị có thẻ tích điểm không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với đầu tuần", "first": "w10-l1/ask", "latest": "w10-l7/ask", "firstLabel": "Bản thu ở bài 1: How much is this?", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu câu hỏi giá ở bài 1, rồi nghe bản vừa thu. Để ý xem hôm nay các âm cuối của much, is, this có rõ hơn không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "shop", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w10-l1/how-much", "w10-l6/can-receipt"], "lines": [
        {"speaker": "lan", "audio": "r1", "text": "Excuse me. How [[1:much]] is [[2:this]] umbrella?"},
        {"speaker": "staff", "audio": "r2", "text": "It's [[1:nine]] dollars."},
        {"speaker": "lan", "audio": "r3", "text": "And how much [[2:are]] [[1:these]] cups?"},
        {"speaker": "staff", "audio": "r4", "text": "[[2:They're]] two for [[1:five]] dollars."},
        {"speaker": "lan", "audio": "r5", "text": "OK. I'll [[1:take]] the umbrella and two [[2:cups]]."},
        {"speaker": "staff", "audio": "r6", "text": "That's [[1:fourteen]] dollars, plus tax. [[2:Anything]] else?"},
        {"speaker": "lan", "audio": "r7", "text": "No, thank you. Can I [[1:have]] a [[2:receipt]], please?"},
    ]},
])

V23 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-23-what-do-you-want/3413753.html"
V11 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-11-this-is-my-neighborhood/3293986.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week10", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi hỏi được giá một món với How much is this?", "Tôi dùng đúng this, that, these, those.",
               "Tôi hỏi mua được bằng Can I have…, please?", "Tôi đọc ra chữ s khi nói về từ hai món trở lên.",
               "Tôi đọc được Subtotal, Tax, Total trên hoá đơn.", "Tôi nghe ra bag với back."]},
    {"type": "goal", "key": "w10", "week": 10, "showGoal": "w9", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau bạn ghép mọi thứ đã học thành một lời tự giới thiệu đầy đủ, có cả nghề nghiệp, và điền trọn một mẫu đăng ký."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: tự giới thiệu được bằng năm câu; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem một bài của VOA Learning English về chuyện đi mua đồ: "
         "[Lesson 23: What Do You Want?](" + V23 + ")",
         "Bài [Lesson 11: This Is My Neighborhood](" + V11 + ") mà tuần 8 đã dẫn cũng có cảnh đi mua hàng. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("two-cups", "I'll take the umbrella and two cups.", "Tôi lấy cái ô và hai cái cốc.", "r5")
L.card("how-much-umbrella", "How much is this umbrella?", "Cái ô này bao nhiêu tiền?", "r1x")
L.say("r1x", "How much is this umbrella?", "lan", contour="fall")
L.save()
