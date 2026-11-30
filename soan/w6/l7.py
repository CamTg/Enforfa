import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import digits

L = Lesson(
    "w6-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một cuộc gọi đăng ký, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "staff", "dispatcher", "minh"],
    listenNote="Một cuộc gọi điện nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn chọn một trong hai việc. Một là nói trọn địa chỉ của mình cho một người nói tiếng Anh, như khi đặt hàng, đăng ký thẻ thư viện hay gọi tới một văn phòng, và ngắt nhóm để họ ghi kịp. Hai là dạy một người trong nhà ba điều cần nói khi gọi 911, bằng chính địa chỉ nhà mình.",
    canDo=["Nói trọn địa chỉ và số điện thoại của mình cho người khác ghi.", "Nói được ba điều cần nói khi gọi 911.", "Biết những phần nào của tuần 6 còn cần ôn."],
)

dlg = L.dialogue("Đăng ký qua điện thoại", [
    ("staff", "r1", "What's your address?", [("What's", "là gì"), ("your address?", "địa chỉ của chị?")], "Địa chỉ của chị là gì?"),
    ("lan", "r2", "Twenty-five Oak Street, Apartment three.", [("Twenty-five Oak Street,", "số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Số 25 đường Oak, căn hộ số 3."),
    ("staff", "r3", "Sorry. Can you say that slowly, please?", [("Sorry.", "xin lỗi chị."), ("Can you say that", "chị nói câu đó"), ("slowly,", "chậm thôi,"), ("please?", "được không?")], "Xin lỗi chị. Chị nói chậm lại được không?"),
    ("lan", "r4", "Twenty-five. Oak Street. Apartment three.", [("Twenty-five.", "hai mươi lăm."), ("Oak Street.", "đường Oak."), ("Apartment three.", "căn hộ số 3.")], "Hai mươi lăm. Đường Oak. Căn hộ số 3."),
    ("staff", "r5", "Thank you. What city?", [("Thank you.", "cảm ơn chị."), ("What city?", "thành phố nào ạ?")], "Cảm ơn chị. Thành phố nào ạ?"),
    ("lan", "r6", "Houston, Texas.", [("Houston, Texas.", "Houston, bang Texas.")], "Houston, bang Texas."),
    ("staff", "r7", "And your ZIP code?", [("And your ZIP code?", "còn ZIP code của chị?")], "Còn ZIP code của chị?"),
    ("lan", "r8", "Seven seven oh three six.", [("Seven seven oh three six.", "bảy, bảy, không, ba, sáu.")], "Bảy, bảy, không, ba, sáu."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "rise"
L.audio["r7"]["contour"] = "rise"
L.audio["r4"] = {"text": "Twenty-five. Oak Street. Apartment three.", "voice": "af_heart", "spell": ["twˈɛnti fˈaɪv.", "ˈoʊk stɹˈiːt.", "əpˈɑːɹtmənt θɹˈiː."], "gap": 0.45}

L.part("nghe", "Nghe", [
    text("Một cuộc gọi đăng ký", "Bài này ôn lại cả tuần qua một cuộc gọi. Lan đăng ký một dịch vụ qua điện thoại và phải đọc địa chỉ cho nhân viên ghi. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

for w in ("top", "stop", "tore", "store"):
    L.word(w, vary=True)
L.say("h1", "I live at nine fifteen Oak Street.", "minh", teen=True)
L.say("h2", "I live at sixteen oh two Pine Street.", "boss")
L.say("z1", digits("77036") + ".", "minh")
L.say("q_what", "What's your emergency?", "dispatcher", contour="fall")
L.say("q_addr", "What's the address of your emergency?", "dispatcher", contour="fall")
L.say("stay", "Stay on the line.", "dispatcher")
L.audio["p1"] = {"text": "281-555-0176", "voice": "af_bella", "spell": ["tˈuː ˈeɪt wˈʌn,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn sˈɛvən sˈɪks."], "gap": 0.45}
ADDRESS = "1408 Lake Ave, Apt 2B|San Jose, CA 95112"
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["950", "915", "9015"], 1, audio="h1", row=True, tags=True, explain="nine fifteen: 915.", review=["w6-l1/125", "w3-l2/13-30"]),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["1602", "1620", "6002"], 0, audio="h2", row=True, tags=True, explain="sixteen oh two: 16 rồi 02.", review=["w6-l1/1408"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["top", "stop"], 1, audio="stop", row=True, vary=True, explain="stop có tiếng xì của /s/ ở đầu.", review=["w6-l2/stop"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["tore", "store"], 0, audio="tore", row=True, vary=True, explain="tore bắt đầu thẳng bằng /t/.", review=["w6-l2/store"]),
    choose("Chọn in hay at: I live ___ 25 Oak Street.", ["in", "at"], 1, row=True, explain="Với một địa chỉ có số nhà thì dùng at.", review=["w6-l1/i-live-at"]),
    choose("Trong địa chỉ này, phần nào là bang?", ["San Jose", "CA", "Lake Ave"], 1, tag=ADDRESS, row=True, explain="CA là chữ viết tắt của California.", review=["w6-l2/state"]),
    choose("Ave trong địa chỉ này đọc là gì?", ["Avenue", "Apartment", "Address"], 0, tag=ADDRESS, row=True, explain="Ave là Avenue.", review=["w6-l6/avenue"]),
    choose("Nghe câu hỏi của tổng đài 911 rồi chọn câu đáp hợp với câu ấy.", ["I need an ambulance.", "Seven seven oh three six.", "Yes, it is."], 0, audio="q_what",
           explain="What's your emergency? hỏi bạn gặp việc gì.", review=["w6-l5/q-what", "w6-l5/ambulance"]),
    choose("Nghe câu của tổng đài 911. Bạn nên làm gì?", ["Cúp máy.", "Giữ máy.", "Gọi lại sau."], 1, audio="stay", row=True, explain="Stay on the line: bạn giữ máy.", review=["w6-l5/stay"]),
    number("p1", "281-555-0176", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w6-l4/phone"]),
])

L.say("m_addr", "Twenty-five Oak Street, Apartment three.", "lan")
L.say("m_city", "Houston, Texas.", "lan")
L.say("m_zip", "Seven seven oh three six.", "lan")
L.say("help", "I need help.", "lan")
L.say("q_city", "What city?", "staff")
L.say("q_zip", "What's your ZIP code?", "staff", contour="fall")
L.say("q_mail", "Is this your mailing address?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Ở câu đầu, bạn đọc địa chỉ thật của mình. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("addr", "Nhân viên hỏi địa chỉ. Bạn nói trọn địa chỉ của mình, ngừng sau mỗi phần.", "m_addr", "[số nhà] [tên đường], [số căn hộ]. [thành phố], [bang], [ZIP code].", ask="r1",
          focus="Nghe xem một người đang gõ theo có kịp ghi không.", check=False),
    speak("help", "Tổng đài 911 hỏi bạn gặp việc gì. Bạn nói bạn cần giúp đỡ.", "help", "I need help.", ask="q_what", focus="Nghe xem cuối help có âm /p/ không."),
    quick("register", ["Bây giờ bạn tập đáp ngay, trong vai Lan: số 25 đường Oak, căn hộ số 3, Houston, Texas, ZIP code 77036. Nhân viên hỏi theo thứ tự bất kỳ.",
                       "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("r1", "m_addr", "Twenty-five Oak Street, Apartment three.", ["w6-l1/q-address"]),
        ("q_city", "m_city", "Houston, Texas.", ["w6-l3/q-city"]),
        ("q_zip", "m_zip", "Seven seven oh three six.", ["w6-l3/q-zip"]),
        ("q_mail", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Đây có phải địa chỉ nhận thư của chị không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với đầu tuần", "first": "w6-l1/mine", "latest": "w6-l7/addr", "firstLabel": "Bản thu ở bài 1: I live at…", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu địa chỉ ở bài 1, rồi nghe bản vừa thu. Để ý xem hôm nay bạn ngắt nhóm có rõ hơn không, và từ Street có đủ ba phụ âm đầu không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "register", "prompt": "Nghe lại cuộc gọi rồi gõ những chữ còn trống.", "review": ["w6-l1/q-address", "w6-l4/slowly"], "lines": [
        {"speaker": "staff", "audio": "r1", "text": "What's your [[1:address]]?"},
        {"speaker": "lan", "audio": "r2", "text": "Twenty-five Oak [[1:Street]], [[2:Apartment]] three."},
        {"speaker": "staff", "audio": "r3", "text": "Sorry. Can you [[2:say]] that [[1:slowly]], please?"},
        {"speaker": "lan", "audio": "r4", "text": "[[2:Twenty-five]]. Oak Street. Apartment [[1:three]]."},
        {"speaker": "staff", "audio": "r5", "text": "Thank you. What [[1:city]]?"},
        {"speaker": "lan", "audio": "r6", "text": "Houston, [[2:Texas]]."},
        {"speaker": "staff", "audio": "r7", "text": "And your [[1:ZIP]] [[2:code]]?"},
        {"speaker": "lan", "audio": "r8", "text": "Seven seven [[2:oh]] three [[1:six]]."},
    ]},
])

V2 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html"
V3 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-3-i-am-here/3126527.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week6", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi nói được số nhà, tên đường và số căn hộ của mình.", "Tôi nói được thành phố, bang và ZIP code của mình.",
               "Tôi đọc số điện thoại và địa chỉ thành từng nhóm để người khác ghi kịp.", "Tôi biết ba điều cần nói khi gọi 911.",
               "Tôi đọc được địa chỉ trên phong bì.", "Tôi đọc street, state, stop với đủ phụ âm đầu."]},
    {"type": "goal", "key": "w6", "week": 6, "showGoal": "w5", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học cách giới thiệu người trong gia đình."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: giới thiệu được chồng và con với hàng xóm; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem lại hai bài của VOA Learning English mà tuần 1 đã dẫn. Lần này bạn nghe phần nói địa chỉ: "
         "[Lesson 2: Hello, I'm Anna!](" + V2 + "), [Lesson 3: I'm Here!](" + V3 + ")",
         "Bạn để ý cách các nhân vật đọc số nhà và tên đường. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("and-zip", "And your ZIP code?", "Còn ZIP code của bạn?", "r7")
L.card("houston-texas", "Houston, Texas.", "Houston, bang Texas.", "m_city")
L.save()
