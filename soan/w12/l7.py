import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l7", "Kiểm tra chặng 1: nói, và tổng kết",
    "Bài cuối của chặng 1. Bạn thu âm bảy câu trả lời về chính mình, đáp nhanh một lượt tám câu, rồi tự đánh giá phần nói và cả mười hai tuần. App không chấm phần nói: bạn nghe lại bản thu của mình, so với mẫu và tự đánh dấu.",
    ["lan", "staff", "minh", "anna", "boss"],
    listenNote="Bảy câu thu âm và tám câu đáp nhanh",
    realTask="Tuần này, bạn tự giới thiệu bằng tiếng Anh với một người thật: một hàng xóm, một đồng nghiệp, một nhân viên ở nơi bạn hay ghé. Bạn nói ít nhất ba câu, và hỏi lại người ấy một câu.",
    canDo=["Trả lời liền mạch những câu hỏi về bản thân: tên, quê, nơi ở, gia đình, nghề, ngày sinh, địa chỉ, số điện thoại.", "Biết mình đã làm được gì sau mười hai tuần, và cần ôn gì trước chặng 2."],
)

L.say("tell_me", "Tell me about yourself.", "staff")
L.say("m_full", "My name is Lan Nguyen. I'm from Vietnam. I live in Houston. I have a husband and two children. I'm a cook. I work at a restaurant.", "lan")
L.say("q_spell", "Can you spell your last name, please?", "staff", contour="rise")
L.say("a_spell", "N, G, U, Y, E, N.", "lan")
L.say("q_dob", "What's your date of birth?", "staff", contour="fall")
L.say("a_dob", "May third, nineteen ninety.", "lan")
L.say("q_addr", "What's your address?", "staff", contour="fall")
L.say("a_addr", "Twenty-five Oak Street, Apartment three, Houston, Texas.", "lan")
L.say("q_phone", "What's your phone number?", "staff", contour="fall")
L.say("a_phone", "It's seven one three, five five five, oh one four two.", "lan")
L.say("m_price", "Excuse me. How much is this jacket?", "lan", contour="fall")
L.say("m_today", "It's cold and rainy today. I'm tired.", "lan")
L.part("noi", "Nói", [
    text("Bảy câu về chính bạn",
         "Ở sáu câu đầu, bạn trả lời bằng thông tin thật của mình. Mẫu là câu trả lời của Lan, để bạn so nhịp và giọng.",
         "Mỗi câu bạn thu một lần rồi nghe lại. Câu nào bạn thấy chưa ổn, bạn thu lại; số lần thu không bị tính."),
    speak("intro", "Tự giới thiệu bằng sáu câu, không nhìn giấy.", "m_full", "Tên. Quê. Nơi ở. Gia đình. Nghề. Nơi làm.", ask="tell_me", focus="Nghe xem bạn có nói đủ sáu ý mà không dừng lâu không.", check=False),
    speak("spell", "Đánh vần họ của bạn.", "a_spell", "[từng chữ cái trong họ của bạn]", ask="q_spell", focus="Nghe xem từng chữ cái có rời nhau và đúng tên chữ không.", check=False),
    speak("dob", "Nói ngày sinh của bạn: tháng, ngày, năm.", "a_dob", "[tháng] [ngày], [năm sinh của bạn]", ask="q_dob", focus="Nghe xem số thứ tự của ngày có âm cuối không.", check=False),
    speak("addr", "Nói trọn địa chỉ của bạn: số nhà, đường, căn hộ nếu có, thành phố, tiểu bang.", "a_addr", "[số nhà] [tên đường], [thành phố], [tiểu bang]", ask="q_addr", focus="Nghe xem số nhà có rõ từng số không.", check=False),
    speak("phone", "Nói số điện thoại của bạn, ngắt thành ba nhóm số.", "a_phone", "It's [số điện thoại của bạn].", ask="q_phone", focus="Nghe xem bạn có ngắt nhóm và có đọc rõ từng số không.", check=False),
    speak("today", "Nói hôm nay trời thế nào và bạn thấy thế nào.", "m_today", "It's […] today. I'm […].", focus="Nghe xem giọng bạn có rơi xuống ở cuối mỗi câu không.", check=False),
    speak("price", "Bạn ở cửa hàng. Hỏi giá một cái áo khoác.", "m_price", "Excuse me. How much is this jacket?", focus="Nghe xem cuối much có âm /tʃ/, và giọng có rơi xuống ở cuối câu hỏi không."),
    {"type": "compare", "prompt": "So với ngày đầu tiên", "first": "w1-l1/intro", "latest": "w12-l7/intro", "firstLabel": "Bản thu ở bài đầu tiên: Hi. My name is…", "latestLabel": "Bản thu hôm nay: sáu câu",
     "body": ["Bạn nghe bản thu ở bài đầu tiên của tuần 1, rồi nghe bản vừa thu. Hai bản cách nhau mười hai tuần học."]},
])

L.say("q_how", "Hi, Lan. How are you?", "minh", contour="fall")
L.say("a_how", "Good, thanks. And you?", "lan")
L.say("q_time", "Excuse me. What time is it?", "anna", contour="fall")
L.say("a_time", "It's seven thirty.", "lan")
L.say("q_cash", "Cash or card?", "staff")
L.say("a_card", "Card, please.", "lan")
L.say("q_kids", "Do you have children?", "anna", contour="rise")
L.say("a_kids", "Yes, I do. I have two children.", "lan")
L.say("q_do", "What do you do?", "boss", contour="fall")
L.say("a_do", "I'm a cook.", "lan")
L.say("q_free", "Are you free on Sunday?", "minh", contour="rise")
L.say("a_free", "Yes, I am.", "lan")
L.say("q_else", "Anything else?", "staff", contour="rise")
L.say("a_else", "No, thank you. That's all.", "lan")
L.say("q_ride", "Do you need a ride home?", "minh", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("dap", "Đáp nhanh", [
    quick("stage", ["Bạn đáp ngay trong vai Lan. Lan khoẻ, đồng hồ đang chỉ 7 giờ 30, Lan trả bằng thẻ, có hai con, làm đầu bếp, Chủ nhật rảnh, và không mua gì thêm.",
                    "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_how", "a_how", "Good, thanks. And you?", ["w1-l1/good-thanks", "w1-l1/and-you"]),
        ("q_time", "a_time", "It's seven thirty.", ["w4-l1/its-730"]),
        ("q_cash", "a_card", "Card, please.", ["w3-l5/card-please"]),
        ("q_kids", "a_kids", "Yes, I do. I have two children.", ["w7-l5/i-have-two"]),
        ("q_do", "a_do", "I'm a cook.", ["w11-l1/im-a"]),
        ("q_free", "a_free", "Yes, I am.", ["w9-l5/free"]),
        ("q_else", "a_else", "No, thank you. That's all.", ["w10-l5/thats-all"]),
        ("q_ride", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Bạn có cần đi nhờ xe về nhà không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ], seconds=5),
])

V = "https://learningenglish.voanews.com/a/"
VOA = [("Lesson 1: Welcome!", V + "lets-learn-english-lesson-one/3111026.html"),
       ("Lesson 2: Hello, I'm Anna!", V + "lets-learn-english-lesson-2-hello/3113733.html"),
       ("Lesson 3: I'm Here!", V + "lets-learn-english-lesson-3-i-am-here/3126527.html"),
       ("Lesson 4: What Is It?", V + "lets-learn-english-lesson-4/3168920.html"),
       ("Lesson 5: Where Are You?", V + "lets-learn-english-lesson-5-where-are-you/3168971.html"),
       ("Lesson 6: Where Is the Gym?", V + "lets-learn-english-lesson-6-where-is-the-gym/3225958.html")]
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "stage1-speak", "prompt": "Phần nói: bạn nghe lại các bản thu rồi đánh dấu",
     "note": "Bạn tự chấm phần này. Bạn chỉ đánh dấu những điều bạn nghe thấy rõ trong bản thu của mình.",
     "items": ["Tôi nói được sáu câu tự giới thiệu mà không nhìn giấy.", "Tôi đánh vần được họ của mình, từng chữ cái rõ ràng.",
               "Tôi nói được ngày sinh theo thứ tự tháng, ngày, năm.", "Tôi nói được trọn địa chỉ và số điện thoại của mình.",
               "Trong lượt đáp nhanh, tôi đáp kịp ít nhất sáu trên tám câu.", "Gặp câu không hiểu, tôi nói được Sorry? Can you say that again?",
               "Người nghe bản thu của tôi sẽ nghe ra âm cuối ở những từ như five, is, street."]},
    text("Đọc kết quả phần nói",
         "Đánh dấu được sáu hay bảy dòng: phần nói của bạn theo kịp chặng 1.",
         "Đánh dấu được bốn hay năm dòng: bạn học tiếp được, và mỗi ngày làm lại phần Nói của một bài cũ.",
         "Đánh dấu được ba dòng trở xuống: bạn dành một tuần làm lại phần Nói của bài 1 và bài 3 ở mỗi tuần trước khi sang chặng 2."),
    {"type": "checklist", "id": "stage1", "prompt": "Mười hai tuần: bạn đánh dấu những việc đã làm được ngoài đời hoặc trong app",
     "note": "Việc nào chưa đánh dấu được, tuần ghi trong ngoặc là tuần bạn nên mở lại.",
     "items": ["Tôi chào hỏi và tự giới thiệu được. (tuần 1)", "Tôi đánh vần được tên và nói được số điện thoại. (tuần 1)",
               "Tôi hỏi lại được khi không hiểu. (tuần 2)", "Tôi nghe được giá tiền và tổng tiền. (tuần 3)",
               "Tôi hỏi và nói được giờ, đọc được biển giờ mở cửa. (tuần 4)", "Tôi nói và điền được ngày sinh. (tuần 5)",
               "Tôi nói và viết được địa chỉ, và biết nói gì khi gọi 911. (tuần 6)", "Tôi giới thiệu được gia đình và điền được ô Emergency contact. (tuần 7)",
               "Tôi hỏi được đường trong một toà nhà và đọc được biển trên cửa. (tuần 8)", "Tôi nói được về thời tiết, về cảm giác của mình và các ngày trong tuần. (tuần 9)",
               "Tôi hỏi được giá, gọi được món và đọc được hoá đơn. (tuần 10)", "Tôi nói được nghề của mình và điền được một mẫu đăng ký. (tuần 11)"]},
    {"type": "goal", "key": "w12", "week": 12, "showGoal": "w11", "prompt": "Mục tiêu cho chặng 2",
     "body": ["Bạn đã học xong chặng 1. Chặng 2 mở đầu bằng bốn tuần về mua hàng và ăn uống: nói mình cần gì, muốn gì, gọi món và trả tiền.",
              "Bạn chọn một việc muốn làm được bằng tiếng Anh trong tháng tới, rồi gõ vào ô dưới đây."],
     "label": "Mục tiêu và giờ học của bạn cho tháng tới", "placeholder": "Ví dụ: tự gọi món ở một quán ăn; học lúc 8 giờ tối ở bàn ăn"},
    text("Trước khi sang chặng 2",
         "Nếu app chưa hiện tuần 13, các bài của chặng 2 đang được soạn. Trong lúc chờ, bạn ôn thẻ từ mỗi ngày và làm lại những bài thuộc phần có ít câu đúng trong hai bài kiểm tra vừa rồi."),
    text("Nghe thêm",
         "Bạn xem lại sáu bài đầu của VOA Learning English, những bài bạn đã gặp ở các tuần trước: " + ", ".join(f"[{t}]({u})" for t, u in VOA),
         "Lần này bạn nghe không nhìn phụ đề trước, rồi để ý xem mình hiểu thêm được bao nhiêu so với lần đầu. Liên kết mở trang của VOA và cần có mạng."),
])

L.save()
