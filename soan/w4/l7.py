import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w4-l7", "Ôn bốn tuần: nói và tự đánh giá",
    "Bài này khép lại bốn tuần đầu. Bạn nghe một cuộc gọi, đóng vai trong hai tình huống, điền chỗ trống, rồi tự đánh giá cả bốn tuần và đặt mục tiêu cho tuần sau.",
    ["lan", "minh", "staff"],
    listenNote="Một cuộc gọi điện nghe ba lượt",
    realTask="Tuần này, bạn chọn một trong hai việc. Một là gọi tới một nơi bạn hay tới và hỏi What time do you close today?, rồi nhắc lại giờ họ nói. Hai là tự giới thiệu với một người mới bằng ba câu: tên bạn, bạn từ đâu tới, và bạn sống ở đâu.",
    canDo=["Giữ được một cuộc gọi ngắn về nơi mình đang ở và giờ giấc.", "Trả lời được các câu hỏi ở quầy tiếp đón.", "Biết mình đã làm được gì sau bốn tuần."],
)

dlg = L.dialogue("Lan sắp trễ xe", [
    ("minh", "r1", "Hi. Where are you?", [("Hi.", "chào."), ("Where", "ở đâu"), ("are you?", "bạn đang?")], "Chào. Bạn đang ở đâu?"),
    ("lan", "r2", "I'm at the store. I have an umbrella. It's half off!", [("I'm", "tôi đang"), ("at the store.", "ở cửa hàng."), ("I have", "tôi có"), ("an umbrella.", "một cái ô."), ("It's", "nó đang"), ("half off!", "giảm nửa giá!")], "Tôi đang ở cửa hàng. Tôi có một cái ô. Nó đang giảm nửa giá!"),
    ("minh", "r3", "Nice! What time is your bus?", [("Nice!", "hay quá!"), ("What time", "mấy giờ"), ("is your bus?", "xe buýt của bạn chạy?")], "Hay quá! Xe buýt của bạn mấy giờ chạy?"),
    ("lan", "r4", "It's at six fifteen.", [("It's", "nó chạy"), ("at six fifteen.", "lúc sáu giờ mười lăm.")], "Lúc sáu giờ mười lăm."),
    ("minh", "r5", "Six fifteen or six fifty?", [("Six fifteen", "sáu giờ mười lăm"), ("or", "hay"), ("six fifty?", "sáu giờ năm mươi?")], "Sáu giờ mười lăm hay sáu giờ năm mươi?"),
    ("lan", "r6", "Six fifteen. One five. What time is it now?", [("Six fifteen.", "sáu giờ mười lăm."), ("One five.", "một, năm."), ("What time", "mấy giờ"), ("is it", "rồi"), ("now?", "bây giờ?")], "Sáu giờ mười lăm. Một, năm. Bây giờ mấy giờ rồi?"),
    ("minh", "r7", "It's six ten.", [("It's", "bây giờ là"), ("six ten.", "sáu giờ mười.")], "Sáu giờ mười rồi."),
    ("lan", "r8", "Oh no! I'm late. Bye!", [("Oh no!", "ôi không!"), ("I'm late.", "tôi trễ rồi."), ("Bye!", "chào nhé!")], "Ôi không! Tôi trễ rồi. Chào nhé!"),
])
L.audio["r1"]["contour"] = "fall"
for k, t in [("r4", "It's at six fifteen."), ("r5", "Six fifteen or six fifty?"), ("r6", "Six fifteen. One five. What time is it now?")]:
    L.audio[k]["ipa"] = teen_ipa(t)

L.part("nghe", "Nghe", [
    text("Một cuộc gọi", "Minh gọi cho Lan lúc Lan đang ở cửa hàng. Cuộc gọi này dùng lại các khuôn câu của tuần 2, tuần 3 và tuần 4. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

L.say("m_intro", "I'm Lan. I'm from Vietnam. I live in Houston.", "lan")
L.say("m_bus", "It's at six fifteen.", "lan", teen=True)
L.say("m_ask", "Six fifteen or six fifty?", "lan", teen=True)
L.say("q_appt", "Do you have an appointment?", "staff", contour="rise")
L.say("yes_i_do", "Yes, I do.", "lan")
L.say("q_appt_time", "What time is your appointment?", "staff", contour="fall")
L.say("a_appt_time", "It's at ten fifteen.", "lan", teen=True)
L.say("q_from", "Where are you from?", "staff", contour="fall")
L.say("a_from", "I'm from Vietnam.", "lan")
L.say("q_cash", "Cash or card?", "staff")
L.say("a_card", "Card, please.", "lan")
L.say("q_form", "Can you fill out this form?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.say("q_where", "Where are you?", "minh", contour="fall")
L.say("a_store", "I'm at the store.", "lan")
L.say("q_time", "What time is it?", "minh", contour="fall")
L.say("a_time", "It's six ten.", "lan")
L.say("q_open", "Is the store open now?", "minh", contour="rise")
L.say("yes_it_is", "Yes, it is.", "lan")
L.say("q_umbrella", "Do you have an umbrella?", "minh", contour="rise")
L.say("q_pick", "Should I pick you up?", "minh", contour="rise")
L.part("noi", "Nói", [
    text(None, "Phần này có ba câu thu âm và hai lượt đáp nhanh. Bạn nói với tên và nơi ở thật của mình."),
    speak("intro", "Tự giới thiệu bằng ba câu: tên bạn, bạn từ đâu tới, và bạn sống ở đâu.", "m_intro", "I'm [tên bạn]. I'm from [nơi bạn sinh ra]. I live in [nơi bạn sống].",
          focus="Nghe xem ba câu của bạn có liền mạch không, và live có âm /ɪ/ ngắn không.", check=False),
    speak("bus", "Minh hỏi giờ xe buýt. Xe của bạn chạy lúc 6:15.", "m_bus", "It's at six fifteen.", ask="r3", tag="6:15", focus="Nghe xem fifteen của bạn có âm /n/ ở cuối và đuôi dài không."),
    speak("ask", "Bạn nghe chưa rõ số phút. Bạn hỏi lại: sáu giờ mười lăm hay sáu giờ năm mươi?", "m_ask", "Six fifteen or six fifty?",
          focus="Nghe xem hai số phút của bạn có khác nhau rõ không."),
    quick("desk", ["Lượt đáp nhanh thứ nhất. Bạn là Lan, đang ở quầy tiếp đón của phòng khám. Bạn có hẹn lúc 10:15, bạn từ Việt Nam tới, và bạn trả bằng thẻ. Nhân viên hỏi theo thứ tự bất kỳ.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_appt", "yes_i_do", "Yes, I do.", ["w2-l3/yes-i-do"]),
        ("q_appt_time", "a_appt_time", "It's at ten fifteen.", ["w4-l6/at-1015"]),
        ("q_from", "a_from", "I'm from Vietnam.", ["w1-l5/im-from"]),
        ("q_cash", "a_card", "Card, please.", ["w3-l5/card-please"]),
        ("q_form", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị điền mẫu đơn này được không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    quick("call", ["Lượt đáp nhanh thứ hai. Bạn là Lan, đang ở cửa hàng lúc 6:10. Cửa hàng còn mở, và bạn có một cái ô. Minh gọi điện và hỏi theo thứ tự bất kỳ.",
                   "Lượt này cũng có một câu bạn chưa học."], [
        ("q_where", "a_store", "I'm at the store.", ["w2-l5/at-the-store"]),
        ("q_time", "a_time", "It's six ten.", ["w4-l1/its-730"]),
        ("q_open", "yes_it_is", "Yes, it is.", ["w4-l5/is-open"]),
        ("q_umbrella", "yes_i_do", "Yes, I do.", ["w2-l3/yes-i-do"]),
        ("q_pick", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Tôi tới đón bạn nhé?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với tuần 1", "first": "w1-l1/intro", "latest": "w4-l7/intro", "firstLabel": "Bản thu ở bài đầu tiên: Hi. My name is…", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu lời tự giới thiệu ở bài đầu tiên của tuần 1, rồi nghe bản vừa thu. Bốn tuần trước bạn nói được một câu. Hôm nay bạn nói ba câu, và bạn để ý xem các âm cuối có rõ hơn không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "call", "prompt": "Nghe lại cuộc gọi rồi gõ những chữ còn trống.", "review": ["w4-l1/what-time-bus", "w4-l2/im-late"], "lines": [
        {"speaker": "minh", "audio": "r1", "text": "Hi. [[2:Where]] are you?"},
        {"speaker": "lan", "audio": "r2", "text": "I'm [[2:at]] the store. I have an [[1:umbrella]]. It's [[1:half]] off!"},
        {"speaker": "minh", "audio": "r3", "text": "Nice! What [[1:time]] is your [[2:bus]]?"},
        {"speaker": "lan", "audio": "r4", "text": "It's at six [[1:fifteen]]."},
        {"speaker": "minh", "audio": "r5", "text": "Six fifteen [[2:or]] six [[1:fifty]]?"},
        {"speaker": "lan", "audio": "r6", "text": "Six fifteen. One [[2:five]]. What time is it [[1:now]]?"},
        {"speaker": "minh", "audio": "r7", "text": "It's six [[1:ten]]."},
        {"speaker": "lan", "audio": "r8", "text": "Oh no! I'm [[1:late]]. Bye!"},
    ]},
])

VOA = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-8-are-you-busy/3253185.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "month1", "prompt": "Bốn tuần đầu: bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại tuần có việc ấy trước khi học tiếp.",
     "items": ["Tôi tự giới thiệu được tên, quê và nơi ở, và đánh vần được họ tên mình.", "Tôi đọc được số điện thoại của mình.",
               "Tôi nói được tên một vật và nói được mình đang ở đâu.", "Tôi hỏi lại được khi chưa hiểu.",
               "Tôi đếm được tới 100 và nghe ra giá tiền ở quầy.", "Tôi trả tiền được bằng tiếng Anh.",
               "Tôi hỏi giờ và nói giờ được.", "Tôi đọc được biển giờ mở cửa."]},
    {"type": "goal", "key": "w4", "week": 4, "showGoal": "w3", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn đã học xong bốn tuần. Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học về ngày tháng và ngày sinh."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: nói được ngày sinh của mình khi được hỏi; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem một bài của VOA Learning English, trong đó các nhân vật nói về việc họ làm vào các giờ trong ngày: [Let's Learn English, Lesson 8: Are You Busy?](" + VOA + ")",
         "Bài ấy có nhiều từ bạn chưa học. Bạn chỉ cần nghe ra các giờ, như 10 a.m. và 5:00 p.m. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("six-fifteen-or-fifty", "Six fifteen or six fifty?", "Sáu giờ mười lăm hay sáu giờ năm mươi?", "m_ask")
L.card("what-time-now", "What time is it now?", "Bây giờ mấy giờ rồi?", "q_time")
L.save()
