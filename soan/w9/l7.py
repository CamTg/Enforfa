import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một cuộc gọi điện, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "minh", "boss"],
    listenNote="Một cuộc gọi điện nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn mở lời với một người nói tiếng Anh bằng một câu về thời tiết, như It's cold today! hay It's a nice day!, rồi nghe họ đáp. Nếu chưa gặp được ai, mỗi sáng bạn đọc to dự báo thời tiết trên điện thoại bằng tiếng Anh.",
    canDo=["Nói được trời thế nào và bao nhiêu độ.", "Nói được mình thấy thế nào, bận hay rảnh ngày nào.", "Biết những phần nào của tuần 9 còn cần ôn."],
)

dlg = L.dialogue("Lan gọi báo ốm", [
    ("boss", "r1", "Hello?", [("Hello?", "a lô?")], "A lô?"),
    ("lan", "r2", "Hi. It's Lan. I'm sick today.", [("Hi.", "chào anh."), ("It's Lan.", "tôi là Lan."), ("I'm sick", "tôi bị ốm"), ("today.", "hôm nay.")], "Chào anh. Tôi là Lan. Hôm nay tôi bị ốm."),
    ("boss", "r3", "Oh, I'm sorry. Are you OK?", [("Oh,", "ồ,"), ("I'm sorry.", "tôi rất tiếc."), ("Are you OK?", "chị có sao không?")], "Ồ, tôi rất tiếc. Chị có sao không?"),
    ("lan", "r4", "I'm cold and tired.", [("I'm cold", "tôi thấy lạnh"), ("and tired.", "và mệt.")], "Tôi thấy lạnh và mệt."),
    ("boss", "r5", "Stay home today. Are you free on Thursday?", [("Stay home", "chị cứ ở nhà"), ("today.", "hôm nay."), ("Are you free", "chị có rảnh"), ("on Thursday?", "vào thứ Năm không?")], "Hôm nay chị cứ ở nhà. Thứ Năm chị có rảnh không?"),
    ("lan", "r6", "Yes, I am. See you on Thursday.", [("Yes, I am.", "có ạ."), ("See you", "hẹn gặp anh"), ("on Thursday.", "thứ Năm.")], "Có ạ. Hẹn gặp anh thứ Năm."),
])
L.audio["r1"]["contour"] = "rise"
L.audio["r3"]["contour"] = "rise"
L.audio["r5"]["contour"] = "rise"

L.part("nghe", "Nghe", [
    text("Một cuộc gọi buổi sáng", "Bài này ôn lại cả tuần qua một cuộc gọi. Lan bị ốm và gọi cho người quản lý để xin nghỉ. Bạn nghe ba lượt như mọi bài.",
         "Có hai cụm mới mà bạn đoán được từ tình huống: I'm sorry ở đây là lời chia buồn, còn Stay home là \"cứ ở nhà\"."),
    *dlg,
])

for w in ("bad", "bed", "man", "men"):
    L.word(w, vary=True)
L.say("h1", "It's windy and cold.", "minh")
L.say("h2", "It's fifty degrees.", "lan")
L.say("h3", "He's thirsty.", "minh")
L.say("h4", "It's Wednesday.", "boss")
L.say("h5", "You're hungry?", "lan", contour="rise")
L.say("q_free", "Are you free on Sunday?", "boss", contour="rise")
WEEK = "Houston · 3 days|Fri · Sunny · 68° / 50°|Sat · Rain · 55° / 47°|Sun · Cloudy · 60° / 45°"
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe một câu rồi chọn ý đúng.", ["Có gió và lạnh", "Có nắng và lạnh", "Có gió và mát"], 0, audio="h1", row=True, explain="It's windy and cold.", review=["w9-l1/windy", "w9-l1/cold"]),
    choose("Nghe một câu rồi chọn nhiệt độ đúng.", ["15°", "50°"], 1, audio="h2", row=True, tags=True, explain="fifty: 50. Đuôi ngắn, không có /n/ ở cuối.", review=["w9-l1/its-45", "w3-l2/13-30"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bad", "bed"], 0, audio="bad", row=True, vary=True, explain="bad có âm /æ/: miệng mở rộng.", review=["w9-l2/bad"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["man", "men"], 1, audio="men", row=True, vary=True, explain="men có âm /ɛ/.", review=["w9-l2/man"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Anh ấy đói.", "Anh ấy khát.", "Anh ấy mệt."], 1, audio="h3", row=True, explain="He's thirsty.", review=["w9-l3/thirsty"]),
    choose("Trong xe buýt bật máy lạnh, bạn thấy lạnh. Bạn nói câu nào?", ["It's cold today.", "I'm cold."], 1, row=True, explain="Bạn nói về cảm giác của mình: I'm cold.", review=["w9-l3/im-cold"]),
    choose("Nghe một câu rồi chọn: đó là câu kể hay câu hỏi?", ["Câu kể", "Câu hỏi"], 1, audio="h5", row=True, explain="Giọng đi lên: You're hungry?", review=["w9-l4/rise"]),
    choose("Nghe tên một ngày rồi chọn ngày đúng.", ["Thứ Hai", "Thứ Tư", "Thứ Năm"], 1, audio="h4", row=True, explain="Wednesday là thứ Tư.", review=["w9-l5/wednesday"]),
    choose("Bạn nhìn dự báo rồi trả lời. Ngày nào có mưa?", ["Friday", "Saturday", "Sunday"], 1, tag=WEEK, row=True, explain="Dòng Sat ghi Rain.", review=["w9-l6/rain", "w9-l5/saturday"]),
    choose("Bạn nhìn dự báo rồi trả lời. Thứ Sáu, nhiệt độ cao nhất là bao nhiêu?", ["50°", "60°", "68°"], 2, tag=WEEK, row=True, tags=True, explain="Dòng Fri: 68° là cao nhất, 50° là thấp nhất.", review=["w9-l6/high"]),
])

L.say("m_weather", "It's sunny and warm today.", "lan")
L.say("m_sick", "Hi. It's Lan. I'm sick today.", "lan")
L.say("q_ok", "Are you OK?", "boss", contour="rise")
L.say("a_cold", "I'm cold and tired.", "lan")
L.say("a_yes", "Yes, I am. See you on Sunday.", "lan")
L.say("q_cover", "Can you cover a shift on Friday?", "boss", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.say("q_weather", "How's the weather?", "minh", contour="fall")
L.part("noi", "Nói", [
    text(None, "Ở hai câu đầu, bạn nói thật về hôm nay. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("weather", "Nói hôm nay trời ở chỗ bạn thế nào.", "m_weather", "It's [sunny / rainy / cloudy / windy] and [hot / warm / cool / cold] today.", ask="q_weather",
          focus="Nghe xem giọng bạn có rơi xuống ở cuối câu không.", check=False),
    speak("sick", "Bạn gọi cho người quản lý để báo ốm. Bạn chào, nói tên mình, rồi nói mình bị ốm.", "m_sick", "Hi. It's [tên bạn]. I'm sick today.", ask="r1",
          focus="Nghe xem cuối sick có âm /k/ không.", check=False),
    quick("call", ["Bây giờ bạn tập đáp ngay, trong vai Lan đang ốm: thấy lạnh và mệt, Chủ nhật thì rảnh.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_ok", "a_cold", "I'm cold and tired.", ["w9-l3/tired", "w9-l3/im-cold"]),
        ("q_free", "a_yes", "Yes, I am. See you on Sunday.", ["w9-l5/free", "w9-l5/see-you"]),
        ("q_cover", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị làm thay một ca vào thứ Sáu được không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với đầu tuần", "first": "w9-l1/today", "latest": "w9-l7/weather", "firstLabel": "Bản thu ở bài 1: thời tiết hôm ấy", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu câu về thời tiết ở bài 1, rồi nghe bản vừa thu. Để ý xem hôm nay giọng bạn có rơi xuống rõ hơn ở cuối câu không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "sickcall", "prompt": "Nghe lại cuộc gọi rồi gõ những chữ còn trống.", "review": ["w9-l3/sick", "w9-l5/see-you"], "lines": [
        {"speaker": "boss", "audio": "r1", "text": "Hello?"},
        {"speaker": "lan", "audio": "r2", "text": "Hi. It's Lan. I'm [[1:sick]] [[2:today]]."},
        {"speaker": "boss", "audio": "r3", "text": "Oh, I'm sorry. Are you [[1:OK]]?"},
        {"speaker": "lan", "audio": "r4", "text": "I'm [[1:cold]] and [[2:tired]]."},
        {"speaker": "boss", "audio": "r5", "text": "Stay home today. Are you [[2:free]] on [[1:Thursday]]?"},
        {"speaker": "lan", "audio": "r6", "text": "Yes, I [[2:am]]. See you [[2:on]] [[1:Thursday]]."},
    ]},
])

V9 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-9-is-it-cold/3261789.html"
V17 = "https://learningenglish.voanews.com/a/are-you-free-on-friday-lets-learn-english/3355785.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week9", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi nói được trời nóng, lạnh, nắng, mưa, và bao nhiêu độ.", "Tôi nói được mình mệt, đói, khát, ốm.",
               "Tôi dùng đúng I'm cold và It's cold.", "Tôi nói được tên bảy ngày trong tuần và dùng on trước tên ngày.",
               "Tôi đọc được dự báo thời tiết trên điện thoại.", "Tôi nói câu kể với giọng đi xuống ở cuối."]},
    {"type": "goal", "key": "w9", "week": 9, "showGoal": "w8", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học cách hỏi giá và hỏi mua một món đồ."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: hỏi được giá một món đồ ở chợ; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem hai bài của VOA Learning English có cùng chủ đề: "
         "[Lesson 9: Is It Cold?](" + V9 + "), [Lesson 17: Are You Free on Friday?](" + V17 + ")",
         "Bài 9 nói về thời tiết, bài 17 nói về các ngày trong tuần và chuyện bận, rảnh. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("im-sick-call", "Hi. It's Lan. I'm sick today.", "Chào anh. Tôi là Lan. Hôm nay tôi bị ốm.", "r2")
L.card("stay-home", "Stay home today.", "Hôm nay bạn cứ ở nhà.", "stay_home")
L.say("stay_home", "Stay home today.", "boss")
L.save()
