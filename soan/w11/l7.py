import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một cuộc trò chuyện ở lớp học, làm một bài kiểm tra nhỏ, rồi tự đánh giá và chuẩn bị cho tuần ôn chặng.",
    ["doc", "lan", "minh", "staff", "anna"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn tự giới thiệu bằng sáu câu với một người nói tiếng Anh, rồi hỏi lại họ: What do you do? Nếu chưa gặp được ai, bạn thu âm lời tự giới thiệu và gửi cho một người thân biết tiếng Anh nghe thử.",
    canDo=["Tự giới thiệu liền mạch bằng sáu câu.", "Hỏi và đáp về nghề nghiệp, nơi làm, giờ làm.", "Biết những phần nào của tuần 11 còn cần ôn."],
)

dlg = L.dialogue("Giờ giải lao ở lớp tiếng Anh", [
    ("minh", "r1", "Hi. I'm Minh. What's your name?", [("Hi.", "chào chị."), ("I'm Minh.", "tôi là Minh."), ("What's", "là gì"), ("your name?", "tên chị?")], "Chào chị. Tôi là Minh. Chị tên gì?"),
    ("anna", "r2", "I'm Anna. Nice to meet you. What do you do, Minh?", [("I'm Anna.", "tôi là Anna."), ("Nice to meet you.", "rất vui được gặp anh."), ("What do you do,", "anh làm nghề gì,"), ("Minh?", "Minh?")], "Tôi là Anna. Rất vui được gặp anh. Anh làm nghề gì vậy, Minh?"),
    ("minh", "r3", "I'm a driver. I work from six to two.", [("I'm a driver.", "tôi là tài xế."), ("I work", "tôi làm"), ("from six", "từ sáu giờ"), ("to two.", "tới hai giờ.")], "Tôi là tài xế. Tôi làm từ sáu giờ tới hai giờ."),
    ("anna", "r4", "Where do you work?", [("Where", "ở đâu"), ("do you work?", "anh làm việc?")], "Anh làm ở đâu?"),
    ("minh", "r5", "I work at City Market. And you?", [("I work", "tôi làm"), ("at City Market.", "ở City Market."), ("And you?", "còn chị?")], "Tôi làm ở City Market. Còn chị?"),
    ("anna", "r6", "I'm a nurse. I work at the hospital on Main Street.", [("I'm a nurse.", "tôi là y tá."), ("I work", "tôi làm"), ("at the hospital", "ở bệnh viện"), ("on Main Street.", "trên đường Main.")], "Tôi là y tá. Tôi làm ở bệnh viện trên đường Main."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r4"]["contour"] = "fall"
L.audio["r5"]["contour"] = "rise"

L.part("nghe", "Nghe", [
    text("Minh làm quen với Anna", "Bài này ôn lại cả tuần qua một cuộc trò chuyện. Minh cũng học lớp tiếng Anh ấy, và gặp Anna trong giờ giải lao. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

L.say("h1", "She's a cashier.", "minh")
L.say("h2", "I work at a factory.", "lan")
L.say("h3", "I work from ten to six.", "anna")
L.say("h4", "I have two jobs.", "minh")
L.say("h5", "I'm a student.", "lan")
L.say("q_do", "What do you do?", "staff", contour="fall")
L.say("q_where", "Where do you work?", "staff", contour="fall", ipa="wˌɛɹ dʊ juː wˈɜːk?")
L.say("tell_me", "Tell me about yourself.", "staff")
FORM = "Occupation: DRIVER|Employer: CITY MARKET"
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cô ấy là thu ngân.", "Cô ấy là đầu bếp.", "Anh ấy là thu ngân."], 0, audio="h1", explain="She's a cashier.", review=["w11-l1/cashier"]),
    choose("Câu nào đúng?", ["I'm a nurse.", "I'm nurse.", "I a nurse."], 0, at=1, row=True, explain="Trước tên nghề cần có a.", review=["w11-l1/im-a"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm a driver.", "I work at City Market.", "I'm fine."], 0, audio="q_do", explain="What do you do? hỏi nghề.", review=["w11-l1/what-do"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm a driver.", "I work at City Market.", "I'm from Vietnam."], 1, audio="q_where", explain="Where do you work? hỏi nơi làm việc.", review=["w11-l3/where-work"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Lan làm ở nhà máy.", "Lan làm ở nhà hàng.", "Lan làm ở khách sạn."], 0, at=2, audio="h2", explain="I work at a factory.", review=["w11-l3/factory"]),
    choose("Nghe một câu rồi chọn giờ làm đúng.", ["10:00 – 6:00", "10:26", "2:00 – 6:00"], 0, audio="h3", row=True, tags=True, explain="from ten to six: to là từ nối, đọc nhẹ.", review=["w11-l4/to-two"]),
    choose("Nghe một câu. Bạn nghe thấy to hay two?", ["to", "two"], 1, audio="h4", row=True, explain="I have two jobs. Two là con số, đọc mạnh.", review=["w11-l4/to-two"]),
    choose("Nghe một câu rồi chọn từ được đọc mạnh nhất.", ["I'm", "a", "student"], 2, audio="h5", row=True, explain="student là từ mang ý chính.", review=["w11-l2/rhythm"]),
    choose("Theo hai ô này, người điền đơn làm nghề gì?", ["Tài xế", "Thu ngân", "Chủ cửa hàng"], 0, tag=FORM, row=True, explain="Occupation ghi DRIVER.", review=["w11-l6/occupation"]),
    choose("Trong lời tự giới thiệu, thứ tự nào quen thuộc nhất?", ["Nghề, tên, quê", "Tên, quê, nơi ở, nghề", "Nơi làm, tên, nơi ở"], 1, explain="Tên, quê, nơi ở, gia đình, nghề, nơi làm.", review=["w11-l5/order"]),
])

L.say("m_full", "My name is Lan Nguyen. I'm from Vietnam. I live in Houston. I have a husband and two children. I'm a cook. I work at a restaurant.", "lan")
L.say("a_cook", "I'm a cook.", "lan")
L.say("a_work", "I work at a restaurant.", "lan")
L.say("q_days", "Do you work on weekends?", "staff", contour="rise")
L.say("a_days", "Yes, I do. I work from Tuesday to Saturday.", "lan")
L.say("q_long", "How long have you worked there?", "staff", contour="fall")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Ở câu đầu, bạn nói lời tự giới thiệu thật của mình. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("full", "Tự giới thiệu bằng sáu câu, không nhìn giấy.", "m_full", "Tên. Quê. Nơi ở. Gia đình. Nghề. Nơi làm.", ask="tell_me",
          focus="Nghe xem lần này bạn nói có liền hơn bản thu ở bài 5 không.", check=False),
    speak("ask", "Hỏi lại người kia xem họ làm nghề gì.", "q_do_lan", "What do you do?", focus="Nghe xem giọng bạn có đi xuống ở cuối câu không."),
    quick("class", ["Bây giờ bạn tập đáp ngay, trong vai Lan: đầu bếp, làm ở một nhà hàng, từ thứ Ba tới thứ Bảy.",
                    "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_do", "a_cook", "I'm a cook.", ["w11-l1/im-a"]),
        ("q_where", "a_work", "I work at a restaurant.", ["w11-l3/i-work-at"]),
        ("q_days", "a_days", "Yes, I do. I work from Tuesday to Saturday.", ["w11-l3/mon-fri"]),
        ("q_long", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị làm ở đó bao lâu rồi?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với giữa tuần", "first": "w11-l5/full", "latest": "w11-l7/full", "firstLabel": "Bản thu ở bài 5: lời tự giới thiệu", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu lời tự giới thiệu ở bài 5, rồi nghe bản vừa thu. Để ý xem hôm nay bạn có ngừng ít hơn không, và các từ a, at, from có nhẹ hơn không."]},
])
L.say("q_do_lan", "What do you do?", "lan", contour="fall")

L.part("viet", "Viết", [
    {"type": "cloze", "id": "class", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w11-l1/what-do", "w11-l3/i-work-at"], "lines": [
        {"speaker": "minh", "audio": "r1", "text": "Hi. I'm Minh. What's your [[1:name]]?"},
        {"speaker": "anna", "audio": "r2", "text": "I'm Anna. Nice to meet you. What [[2:do]] you [[1:do]], Minh?"},
        {"speaker": "minh", "audio": "r3", "text": "I'm [[2:a]] [[1:driver]]. I work from six [[2:to]] two."},
        {"speaker": "anna", "audio": "r4", "text": "[[1:Where]] do you [[2:work]]?"},
        {"speaker": "minh", "audio": "r5", "text": "I work [[2:at]] City Market. [[1:And]] you?"},
        {"speaker": "anna", "audio": "r6", "text": "I'm a [[1:nurse]]. I work at the [[2:hospital]] on Main Street."},
    ]},
])

V16 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-16-where-are-you-from/3355849.html"
V20 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-20-what-can-you-do/3384429.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week11", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi nói được nghề của mình với I'm a…", "Tôi nói được mình làm ở đâu, ngày nào, giờ nào.",
               "Tôi hỏi được What do you do? và Where do you work?", "Tôi tự giới thiệu được bằng sáu câu liền nhau.",
               "Tôi điền được trọn một mẫu đăng ký.", "Tôi đọc từ mang ý thì mạnh, từ nối thì nhẹ."]},
    {"type": "goal", "key": "w11", "week": 11, "showGoal": "w10", "prompt": "Mục tiêu tuần sau",
     "body": ["Tuần sau là tuần ôn cả chặng 1 và có một bài kiểm tra cuối chặng. Bạn chọn một điều trong mười một tuần qua mà mình muốn nắm chắc hơn, rồi gõ vào ô dưới đây.",
              "Bài kiểm tra không tính điểm đỗ hay trượt. Nó cho bạn biết phần nào đã vững và phần nào nên ôn thêm trước khi sang chặng 2."],
     "label": "Điều bạn muốn ôn và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: ôn lại cách nói ngày tháng; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem hai bài của VOA Learning English có cùng chủ đề: "
         "[Lesson 16: Where Are You From?](" + V16 + "), [Lesson 20: What Can You Do?](" + V20 + ")",
         "Bài 16 nói về chuyện quê quán, bài 20 nói về những việc mình làm được. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("two-jobs", "I have two jobs.", "Tôi làm hai việc.", "h4")
L.card("from-six-to-two", "I work from six to two.", "Tôi làm từ sáu giờ tới hai giờ.", "r3x")
L.say("r3x", "I work from six to two.", "minh")
L.save()
