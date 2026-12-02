import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w5-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một lần đặt lịch hẹn, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "staff", "minh"],
    listenNote="Một đoạn hội thoại ở phòng khám nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn chọn một trong hai việc. Một là trả lời câu What's your date of birth? bằng tiếng Anh ở hiệu thuốc, phòng khám hay trên điện thoại. Hai là khi được hẹn một ngày, bạn nhắc lại cả ngày lẫn giờ để kiểm tra, rồi ghi vào lịch theo kiểu Mỹ.",
    canDo=["Nói ngày sinh của mình không cần nghĩ.", "Nghe và nhắc lại được một ngày hẹn có cả ngày lẫn giờ.", "Biết những phần nào của tuần 5 còn cần ôn."],
)

dlg = L.dialogue("Đặt lịch hẹn", [
    ("staff", "r1", "Hi. What's your date of birth?", [("Hi.", "chào chị."), ("What's", "là gì"), ("your date of birth?", "ngày sinh của chị?")], "Chào chị. Ngày sinh của chị là gì?"),
    ("lan", "r2", "May third, nineteen ninety.", [("May third,", "mùng ba tháng Năm,"), ("nineteen ninety.", "năm 1990.")], "Mùng ba tháng Năm, năm 1990."),
    ("staff", "r3", "Thank you. Your appointment is on June twelfth.", [("Thank you.", "cảm ơn chị."), ("Your appointment", "lịch hẹn của chị"), ("is", "là"), ("on June twelfth.", "vào ngày mười hai tháng Sáu.")], "Cảm ơn chị. Lịch hẹn của chị là ngày mười hai tháng Sáu."),
    ("lan", "r4", "June twelfth. What time?", [("June twelfth.", "mười hai tháng Sáu."), ("What time?", "mấy giờ ạ?")], "Mười hai tháng Sáu. Mấy giờ ạ?"),
    ("staff", "r5", "At two thirty p.m.", [("At two thirty", "lúc hai giờ ba mươi"), ("p.m.", "chiều.")], "Lúc hai giờ ba mươi chiều."),
    ("lan", "r6", "June twelfth, at two thirty. Thank you.", [("June twelfth,", "mười hai tháng Sáu,"), ("at two thirty.", "lúc hai giờ ba mươi."), ("Thank you.", "cảm ơn chị.")], "Mười hai tháng Sáu, lúc hai giờ ba mươi. Cảm ơn chị."),
    ("staff", "r7", "You're welcome. Have a nice day!", [("You're welcome.", "không có gì."), ("Have", "chúc chị có"), ("a nice day!", "một ngày tốt lành!")], "Không có gì. Chúc chị một ngày tốt lành!"),
    ("lan", "r8", "Thanks. You, too.", [("Thanks.", "cảm ơn."), ("You, too.", "chị cũng vậy nhé.")], "Cảm ơn. Chị cũng vậy nhé."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r5"]["ipa"] = "æt tˈuː θˈɜːɾi pˌiː ˈɛm"
L.audio["r7"]["ipa"] = "jʊɹ wˈɛlkəm. hæv ə nˈaɪs dˈeɪ!"

L.part("nghe", "Nghe", [
    text("Một lịch hẹn", "Bài này ôn lại cả tuần qua một lần đặt lịch hẹn ở phòng khám. Lan nói ngày sinh, rồi nghe ngày và giờ hẹn. Bạn nghe đoạn hội thoại ba lượt như mọi bài."),
    *dlg,
])

for w in ("july", "four", "fourth", "six", "sixth"):
    L.word(w, w.capitalize() if w == "july" else w, vary=True)
L.word("o13", "thirteenth", vary=True)
L.word("o30", "thirtieth")
L.say("y1919", "nineteen nineteen", "af_bella", ipa="nˈaɪntiːn nˌaɪntˈiːn.")
L.say("y1990", "nineteen ninety", "af_bella")
L.say("y2008", "two thousand eight", "minh")
L.say("q_birthday", "When is your birthday?", "minh", contour="fall")
L.say("q_date", "What's the date today?", "minh", contour="fall")
L.say("appt", "Your appointment is on August twenty-third.", "staff")
L.say("dob2", "October second, nineteen eighty-eight.", "minh")
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe tên một tháng. Đó là tháng mấy?", ["6", "7", "1"], 1, audio="july", row=True, vary=True, explain="July là tháng Bảy. June là tháng Sáu.", review=["w5-l1/7"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["six", "sixth"], 1, audio="sixth", row=True, vary=True, explain="sixth có âm /θ/ ở cuối, nên là số thứ tự.", review=["w5-l2/6th"]),
    choose("Nghe một số thứ tự rồi chọn cách viết bằng chữ số.", ["13th", "30th"], 0, audio="o13", row=True, vary=True, explain="thirteenth: nhấn ở teen và có /n/ trước /θ/.", review=["w5-l3/13th", "w5-l3/30th"]),
    choose("Nghe một năm rồi chọn năm đúng.", ["1990", "1919"], 1, audio="y1919", row=True, explain="nineteen nineteen: nửa sau có /n/ ở cuối và đuôi dài.", review=["w5-l4/1990"]),
    choose("Nghe một năm rồi chọn năm đúng.", ["2008", "2018", "2080"], 0, audio="y2008", row=True, explain="two thousand eight: 2008.", review=["w5-l4/2005"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's seven thirty.", "It's in May.", "It's May third."], 2, audio="q_date", explain="What's the date today? hỏi ngày và tháng của hôm nay.", review=["w5-l2/whats-the-date"]),
    choose("Chọn in hay on: My appointment is ___ June 12th.", ["in", "on"], 1, row=True, explain="Trước một ngày cụ thể thì dùng on.", review=["w5-l3/on-may-21"]),
    choose("Nghe ngày hẹn rồi chọn ngày đúng.", ["August 23", "August 3", "April 23"], 0, at=1, audio="appt", row=True, tags=True, explain="August twenty-third: ngày 23 tháng 8.", review=["w5-l3/21st", "w5-l1/8"]),
    choose("Một mẫu đơn ở Mỹ ghi ngày này. Đó là ngày nào?", ["Ngày 4 tháng 6", "Ngày 6 tháng 4"], 1, tag="04/06/2025", explain="Tháng đứng trước: 04 là April, 06 là ngày mùng sáu.", review=["w5-l6/mmddyyyy"]),
    datenum("dob2", "10/02/1988", prompt="Nghe một ngày sinh rồi gõ lại theo kiểu MM/DD/YYYY.", note="Bạn gõ 10/2/1988 hay 10/02/1988 đều được.", review=["w5-l5/a-dob", "w5-l6/mmddyyyy"]),
])

L.say("m_dob", "May third, nineteen ninety.", "lan")
L.say("m_echo", "June twelfth, at two thirty. Thank you.", "lan")
L.say("q_dob", "What's your date of birth?", "staff", contour="fall")
L.say("q_time", "What time is your appointment?", "minh", contour="fall")
L.say("a_time", "It's at two thirty.", "lan")
L.say("q_appt", "When is your appointment?", "minh", contour="fall")
L.say("a_appt", "It's on June twelfth.", "lan")
L.say("a_birthday", "It's on May third.", "lan")
L.say("q_ride", "Do you need a ride?", "minh", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn đóng vai Lan ở quầy tiếp đón, nhưng nói ngày sinh thật của mình ở câu đầu."),
    speak("dob", "Nhân viên hỏi ngày sinh của bạn. Bạn trả lời: tháng, ngày, năm.", "m_dob", "[tháng] [ngày], [năm sinh của bạn]", ask="r1",
          focus="Nghe xem bạn có nói liền một hơi, đủ ba phần không.", check=False),
    speak("echo", "Nhân viên nói giờ hẹn. Bạn nhắc lại cả ngày lẫn giờ rồi cảm ơn.", "m_echo", "June twelfth, at two thirty. Thank you.", ask="r5",
          focus="Nghe xem cuối twelfth có /θ/ không, và thirty có đuôi ngắn không."),
    quick("call", ["Bây giờ bạn tập đáp ngay, trong vai Lan: sinh ngày 3 tháng 5, có hẹn ngày 12 tháng 6 lúc 2:30. Minh gọi điện và hỏi theo thứ tự bất kỳ.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_appt", "a_appt", "It's on June twelfth.", ["w5-l3/on-may-21"]),
        ("q_time", "a_time", "It's at two thirty.", ["w4-l1/at-745"]),
        ("q_birthday", "a_birthday", "It's on May third.", ["w5-l5/on-may-third"]),
        ("q_ride", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Bạn có cần tôi chở đi không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với giữa tuần", "first": "w5-l5/dob", "latest": "w5-l7/dob", "firstLabel": "Bản thu ở bài 5: ngày sinh của bạn", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu ngày sinh ở bài 5, rồi nghe bản vừa thu. Để ý xem hôm nay bạn nói có nhanh và liền hơn không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "appt", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w5-l5/q-dob", "w5-l3/on-may-21"], "lines": [
        {"speaker": "staff", "audio": "r1", "text": "Hi. What's your [[1:date]] of [[2:birth]]?"},
        {"speaker": "lan", "audio": "r2", "text": "[[1:May]] third, nineteen [[2:ninety]]."},
        {"speaker": "staff", "audio": "r3", "text": "Thank you. Your appointment is [[2:on]] [[1:June]] twelfth."},
        {"speaker": "lan", "audio": "r4", "text": "June [[2:twelfth]]. What [[1:time]]?"},
        {"speaker": "staff", "audio": "r5", "text": "[[2:At]] two [[1:thirty]] p.m."},
        {"speaker": "lan", "audio": "r6", "text": "June twelfth, at [[1:two]] thirty. Thank you."},
        {"speaker": "staff", "audio": "r7", "text": "You're [[2:welcome]]. Have a nice [[1:day]]!"},
        {"speaker": "lan", "audio": "r8", "text": "Thanks. You, [[2:too]]."},
    ]},
])

V18 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-18-she-always-does-that/3357748.html"
V19 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-19-when-do-you-start/3357760.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week5", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi nói được tên mười hai tháng.", "Tôi nói được một ngày theo cách tháng trước, ngày sau.",
               "Tôi đọc được năm sinh của mình.", "Tôi trả lời được câu What's your date of birth? mà không phải nghĩ.",
               "Tôi điền được ô ngày sinh theo kiểu MM/DD/YYYY.", "Tôi đọc được âm /θ/ ở cuối fourth, fifth, sixth."]},
    {"type": "goal", "key": "w5", "week": 5, "showGoal": "w4", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học về địa chỉ nhà, và cách gọi cấp cứu bằng vài câu ngắn."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: nói được địa chỉ nhà mình khi được hỏi; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem hai bài của VOA Learning English. Bài 18 có các số thứ tự, bài 19 có tên các tháng: "
         "[Lesson 18: She Always Does That](" + V18 + "), [Lesson 19: When Do I Start?](" + V19 + ")",
         "Hai bài ấy dùng nhiều câu bạn chưa học. Bạn chỉ cần nghe ra tên tháng và các số thứ tự. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("appointment-on", "Your appointment is on June twelfth.", "Lịch hẹn của bạn là ngày mười hai tháng Sáu.", "r3")
L.say("what_time", "What time?", "lan", contour="fall")
L.card("what-time-q", "What time?", "Mấy giờ ạ?", "what_time")
L.card("when-appointment", "When is your appointment?", "Lịch hẹn của bạn là khi nào?", "q_appt")
L.save()
