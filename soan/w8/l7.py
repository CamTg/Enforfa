import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l7", "Ôn tuần 5 đến 8: nói, và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn nghe một cuộc gọi dùng lại bốn tuần vừa qua, thu âm phần của mình, đáp nhanh hai lượt, rồi tự đánh giá cả tám tuần đầu.",
    ["lan", "minh", "staff", "boss"],
    listenNote="Một cuộc gọi điện nghe ba lượt",
    realTask="Tuần này, bạn làm trọn một việc ngoài đời bằng tiếng Anh, từ đầu tới cuối: hỏi đường tới một nơi trong toà nhà, nghe câu chỉ đường, nhắc lại, cảm ơn, rồi đi tới đúng nơi ấy. Về nhà, bạn ghi lại câu mình đã hỏi và câu mình đã nghe được.",
    canDo=["Trả lời liền mạch các câu hỏi ở quầy tiếp đón: ngày sinh, địa chỉ, người cần báo tin.", "Hỏi đường, nhắc lại câu chỉ đường và cảm ơn.", "Biết mình đã làm được gì sau tám tuần."],
)

dlg = L.dialogue("Minh tới thăm", [
    ("minh", "r1", "Hi, Lan. I'm at your building. Where's your apartment?", [("Hi, Lan.", "chào Lan."), ("I'm at", "tôi đang ở"), ("your building.", "toà nhà của bạn."), ("Where's", "ở đâu"), ("your apartment?", "căn hộ của bạn?")], "Chào Lan. Tôi tới toà nhà của bạn rồi. Căn hộ của bạn ở đâu?"),
    ("lan", "r2", "It's on the first floor, next to the stairs.", [("It's", "nó ở"), ("on the first floor,", "tầng một,"), ("next to", "cạnh"), ("the stairs.", "cầu thang bộ.")], "Ở tầng một, cạnh cầu thang bộ."),
    ("minh", "r3", "Next to the stairs. OK. Is your family at home?", [("Next to the stairs.", "cạnh cầu thang bộ."), ("OK.", "được rồi."), ("Is your family", "gia đình bạn có"), ("at home?", "ở nhà không?")], "Cạnh cầu thang bộ. Được rồi. Cả nhà bạn có ở nhà không?"),
    ("lan", "r4", "Yes. My husband and my son are here.", [("Yes.", "có."), ("My husband", "chồng tôi"), ("and my son", "và con trai tôi"), ("are here.", "đang ở đây.")], "Có. Chồng tôi và con trai tôi đang ở đây."),
    ("minh", "r5", "Is your son six or seven?", [("Is your son", "con trai bạn"), ("six", "sáu"), ("or seven?", "hay bảy tuổi?")], "Con trai bạn sáu hay bảy tuổi?"),
    ("lan", "r6", "He's six. His birthday is in May.", [("He's six.", "thằng bé sáu tuổi."), ("His birthday", "sinh nhật thằng bé"), ("is in May.", "vào tháng Năm.")], "Thằng bé sáu tuổi. Sinh nhật thằng bé vào tháng Năm."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "rise"

L.part("nghe", "Nghe", [
    text("Một cuộc gọi", "Minh tới thăm nhà Lan và gọi điện từ dưới sảnh. Cuộc gọi này dùng lại các khuôn câu của tuần 5 đến tuần 8. Bạn nghe ba lượt như mọi bài.",
         "Có một từ ghép từ điều bạn đã biết: building là toà nhà."),
    *dlg,
])

L.say("q_dob", "What's your date of birth?", "staff", contour="fall")
L.say("a_dob", "May third, nineteen ninety.", "lan")
L.say("q_addr", "What's your address?", "staff", contour="fall")
L.say("a_addr", "Twenty-five Oak Street, Apartment three.", "lan")
L.say("q_ec", "Who is your emergency contact?", "staff", contour="fall")
L.say("a_ec", "My husband. His name is Nam.", "lan")
L.say("q_ins", "Do you have insurance?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.say("m_ask", "Excuse me. Where is the restroom?", "lan", contour="fall")
L.say("d1", "It's on the second floor.", "boss")
L.say("d2", "It's over there, on the left.", "staff")
L.say("d3", "It's across from the elevator.", "boss")
L.say("d4", "It's past the lobby, down the hall.", "boss")
L.say("m1", "The second floor. Thank you.", "lan")
L.say("m2", "On the left. Thank you.", "lan")
L.say("m3", "Across from the elevator. Thank you.", "lan")
L.say("m_family", "This is my husband. His name is Nam. He's from Vietnam.", "lan")
L.part("noi", "Nói", [
    text(None, "Phần này có ba câu thu âm và hai lượt đáp nhanh. Ở ba câu thu âm, bạn nói về mình và người thân thật của mình."),
    speak("dob", "Nhân viên hỏi ngày sinh của bạn. Bạn trả lời: tháng, ngày, năm.", "a_dob", "[tháng] [ngày], [năm sinh của bạn]", ask="q_dob",
          focus="Nghe xem số thứ tự của ngày có âm cuối không, và năm có tách thành hai cặp số không.", check=False),
    speak("family", "Giới thiệu một người trong gia đình bạn bằng ba câu: người ấy là ai, tên gì, từ đâu tới.", "m_family", "This is my […]. [His / Her] name is […]. [He's / She's] from […].",
          focus="Nghe xem bạn dùng his với he's, her với she's có khớp nhau không.", check=False),
    speak("ask", "Hỏi một nhân viên xem nhà vệ sinh ở đâu.", "m_ask", "Excuse me. Where is the restroom?", focus="Nghe xem Where is the có đọc liền thành một hơi không."),
    quick("desk", ["Lượt một: bạn ở quầy tiếp đón, trong vai Lan. Ngày sinh 3 tháng 5 năm 1990, địa chỉ số 25 đường Oak, căn hộ số 3, người cần báo tin là chồng, tên Nam.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_dob", "a_dob", "May third, nineteen ninety.", ["w5-l5/a-dob"]),
        ("q_addr", "a_addr", "Twenty-five Oak Street, Apartment three.", ["w6-l1/q-address"]),
        ("q_ec", "a_ec", "My husband. His name is Nam.", ["w7-l6/who-is"]),
        ("q_ins", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị có bảo hiểm không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    quick("way", ["Lượt hai: bạn vừa hỏi đường. Bạn nghe câu chỉ đường, nhắc lại phần chính rồi cảm ơn.",
                  "Câu cuối có những từ bạn chưa học. Khi không nhắc lại được, bạn cũng nói Sorry? Can you say that again?"], [
        ("d1", "m1", "The second floor. Thank you.", ["w8-l3/second-floor"]),
        ("d2", "m2", "On the left. Thank you.", ["w8-l1/on-left"]),
        ("d3", "m3", "Across from the elevator. Thank you.", ["w8-l3/across-from"]),
        ("d4", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Đi qua sảnh, cuối hành lang.\" Bạn chưa học những từ này, nên hỏi lại là cách đáp đúng."),
    ], seconds=5),
    {"type": "compare", "prompt": "So với tuần 5", "first": "w5-l5/dob", "latest": "w8-l7/dob", "firstLabel": "Bản thu ở tuần 5: ngày sinh của bạn", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu ngày sinh ở tuần 5, rồi nghe bản vừa thu. Để ý xem hôm nay bạn nói có nhanh và chắc hơn không, và âm cuối của số thứ tự có rõ hơn không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "visit", "prompt": "Nghe lại cuộc gọi rồi gõ những chữ còn trống.", "review": ["w8-l3/next-to", "w7-l3/hes"], "lines": [
        {"speaker": "minh", "audio": "r1", "text": "Hi, Lan. I'm at your building. [[2:Where's]] your [[1:apartment]]?"},
        {"speaker": "lan", "audio": "r2", "text": "It's on the [[1:first]] floor, [[2:next]] to the stairs."},
        {"speaker": "minh", "audio": "r3", "text": "Next to the [[1:stairs]]. OK. Is your [[2:family]] at home?"},
        {"speaker": "lan", "audio": "r4", "text": "Yes. My [[1:husband]] and my [[2:son]] are here."},
        {"speaker": "minh", "audio": "r5", "text": "Is your son [[1:six]] or [[2:seven]]?"},
        {"speaker": "lan", "audio": "r6", "text": "[[2:He's]] six. His [[1:birthday]] is in May."},
    ]},
    {"type": "write", "mode": "intro", "prompt": "Gõ một câu thật về nhà bạn: căn hộ hay phòng của bạn ở tầng mấy.", "example": "My apartment is on the second floor.",
     "pattern": "^(my [a-z ]+ is|it'?s|it is|i live) on the (first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|[0-9]+(st|nd|rd|th)) floor$",
     "patternOk": "Đúng khuôn rồi: on the, số thứ tự, rồi floor.", "patternHelp": "Bạn dùng on the, một số thứ tự như first, second, third, rồi floor. Ví dụ:"},
])

V6 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-6-where-is-the-gym/3225958.html"
V11 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-11-this-is-my-neighborhood/3293986.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "month2", "prompt": "Tuần 5 đến tuần 8: bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại tuần có việc ấy trước khi học tiếp.",
     "items": ["Tôi nói được ngày sinh của mình và điền được ô MM/DD/YYYY.", "Tôi nói và viết được trọn địa chỉ của mình.",
               "Tôi biết ba điều cần nói khi gọi 911.", "Tôi giới thiệu được người trong gia đình, nói tên và tuổi của họ.",
               "Tôi điền được phần Emergency contact.", "Tôi hỏi được đường tới nhà vệ sinh, thang máy, lối ra.",
               "Tôi hiểu được on the left, next to, across from, on the second floor.", "Tôi đọc được EXIT, PUSH, PULL, OUT OF ORDER."]},
    {"type": "goal", "key": "w8", "week": 8, "showGoal": "w7", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn đã học xong tám tuần. Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học cách nói về thời tiết, các ngày trong tuần, và nói mình thấy thế nào: mệt, đói, ốm."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: nói được một câu về thời tiết với hàng xóm; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem hai bài của VOA Learning English có cùng chủ đề hỏi đường và nơi chốn: "
         "[Lesson 6: Where Is the Gym?](" + V6 + "), [Lesson 11: This Is My Neighborhood](" + V11 + ")",
         "Bạn nghe để nhận ra Where is…?, next to và across from. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("where-apartment", "Where's your apartment?", "Căn hộ của bạn ở đâu?", "q_apt")
L.say("q_apt", "Where's your apartment?", "minh", contour="fall")
L.card("first-floor", "It's on the first floor, next to the stairs.", "Nó ở tầng một, cạnh cầu thang bộ.", "r2")
L.save()
