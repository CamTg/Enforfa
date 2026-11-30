import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l5", "Bảy ngày trong tuần",
    "Hết bài này, bạn nói được tên bảy ngày trong tuần, hỏi đáp được What day is it today?, và hẹn được ngày với on Monday, on Saturday.",
    ["doc", "lan", "boss", "minh"],
    realTask="Hôm nay, bạn nói to bằng tiếng Anh hôm nay là thứ mấy và ngày mai là thứ mấy. Rồi bạn nói hai câu thật về tuần của mình: một ngày bạn bận, một ngày bạn rảnh. Ví dụ: I'm busy on Monday. I'm free on Sunday.",
    canDo=["Nói tên bảy ngày trong tuần.", "Hỏi và đáp What day is it today?", "Dùng on trước tên ngày: on Monday.", "Nói I'm busy và I'm free."],
)

dlg = L.dialogue("Xếp lịch làm việc", [
    ("boss", "d1", "Lan, are you free on Saturday?", [("Lan,", "Lan ơi,"), ("are you free", "chị có rảnh"), ("on Saturday?", "vào thứ Bảy không?")], "Lan ơi, thứ Bảy chị có rảnh không?"),
    ("lan", "d2", "No, I'm not. I'm busy on Saturday.", [("No, I'm not.", "không ạ."), ("I'm busy", "tôi bận"), ("on Saturday.", "vào thứ Bảy.")], "Không ạ. Thứ Bảy tôi bận."),
    ("boss", "d3", "And on Sunday?", [("And", "còn"), ("on Sunday?", "Chủ nhật?")], "Còn Chủ nhật?"),
    ("lan", "d4", "Yes, I'm free on Sunday.", [("Yes,", "có,"), ("I'm free", "tôi rảnh"), ("on Sunday.", "vào Chủ nhật.")], "Có, Chủ nhật tôi rảnh."),
    ("boss", "d5", "Good. See you on Sunday at nine.", [("Good.", "tốt."), ("See you", "hẹn gặp chị"), ("on Sunday", "Chủ nhật"), ("at nine.", "lúc chín giờ.")], "Tốt. Hẹn chị Chủ nhật lúc chín giờ."),
    ("lan", "d6", "Sunday at nine. OK!", [("Sunday at nine.", "Chủ nhật lúc chín giờ."), ("OK!", "vâng!")], "Chủ nhật lúc chín giờ. Vâng!"),
])
L.audio["d1"]["contour"] = "rise"
L.audio["d3"]["contour"] = "rise"

DAYS = [("Monday", "thứ Hai"), ("Tuesday", "thứ Ba"), ("Wednesday", "thứ Tư"), ("Thursday", "thứ Năm"), ("Friday", "thứ Sáu"), ("Saturday", "thứ Bảy"), ("Sunday", "Chủ nhật")]
for d, _ in DAYS:
    L.word(d)
for w in ("today", "tomorrow", "busy", "free", "week", "weekend"):
    L.word(w)
L.say("what_day", "What day is it today?", "boss", contour="fall")
L.say("its_tuesday", "It's Tuesday.", "lan")
L.say("tomorrow_is", "Tomorrow is Wednesday.", "lan")
L.say("on_monday", "on Monday", "lan")
L.say("im_busy", "I'm busy on Saturday.", "lan")
L.say("im_free", "I'm free on Sunday.", "lan")
L.say("see_you", "See you on Monday.", "boss")
L.say("are_you_free", "Are you free on Saturday?", "boss", contour="rise")
L.say("at_nine", "on Sunday at nine", "boss")

L.part("nghe", "Nghe", [
    text("Người quản lý xếp lịch", "Ở chỗ làm, người quản lý hỏi Lan có đi làm thêm được vào cuối tuần không. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Bảy ngày trong tuần", "layout": "list",
     "lines": [{"speaker": "doc", "audio": d, "chunks": [{"en": d, "vi": vi, "audio": d}]} for d, vi in DAYS]},
])

L.part("hoc", "Học", [
    text("Bảy ngày",
         "Ở tuần 4 bạn đã đọc chữ viết tắt của các ngày trên biển giờ mở cửa. Đây là tên đầy đủ: {{Monday}}, {{Tuesday}}, {{Wednesday}}, {{Thursday}}, {{Friday}}, {{Saturday}}, {{Sunday}}.",
         "Tên ngày luôn viết hoa chữ đầu. Cả bảy từ đều nhấn ở âm tiết đầu và kết thúc bằng day.",
         "Tiếng Việt đếm ngày bằng số: thứ Hai, thứ Ba. Tiếng Anh dùng bảy cái tên riêng, nên bạn cần học thuộc theo thứ tự như một bài vè."),
    text("Ba ngày dễ đọc sai",
         "{{Wednesday}} viết dài nhưng chỉ đọc hai âm tiết: WENZ-day. Chữ d đầu tiên không đọc.",
         "{{Tuesday}} bắt đầu bằng /t/, {{Thursday}} bắt đầu bằng /θ/ như three. Hai ngày này hay bị nghe lẫn, nên khi hẹn bạn nhắc lại để chắc."),
    text("Hôm nay thứ mấy",
         "{{what_day|Hôm nay thứ mấy?}} Câu đáp dùng It's như khi nói giờ: {{its_tuesday|Thứ Ba.}}",
         "{{today|hôm nay}} và {{tomorrow|ngày mai}}: {{tomorrow_is|Ngày mai là thứ Tư.}}",
         "Câu What's the date today? của tuần 5 hỏi ngày tháng. Câu What day is it today? hỏi thứ."),
    text("on + tên ngày",
         "Trước tên ngày, bạn dùng on: {{on_monday|vào thứ Hai}}. Ở tuần 5 bạn đã dùng on trước ngày tháng: on May third.",
         "Giờ thì đi với at, tháng đi với in. Khi có cả ngày lẫn giờ, ngày đứng trước: {{at_nine|Chủ nhật lúc chín giờ}}."),
    text("busy và free",
         "{{busy|bận}} và {{free|rảnh}}: {{im_busy|Thứ Bảy tôi bận.}} {{im_free|Chủ nhật tôi rảnh.}}",
         "Free còn một nghĩa nữa là miễn phí, như trên biển FREE PARKING. Trong câu Are you free?, nó nghĩa là rảnh.",
         "Chữ u trong busy đọc là /ɪ/: BIZ-zy."),
    text("Tuần và cuối tuần",
         "{{week|tuần}} có bảy ngày. Thứ Bảy và Chủ nhật là {{weekend|cuối tuần}}.",
         "Trên lịch của Mỹ, tuần thường bắt đầu từ cột Sunday chứ không phải Monday. Khi nhìn lịch, bạn đọc tên cột trước.",
         "Khi chào ai trước ngày nghỉ, bạn nói {{see_you|Hẹn gặp bạn thứ Hai.}}"),
])

L.say("a1", "It's Thursday.", "minh")
L.say("a2", "It's Tuesday.", "boss")
L.say("a3", "I'm busy on Wednesday.", "lan")
L.say("a4", "See you on Friday at two.", "boss")
L.say("a5", "I'm free on Monday and Tuesday.", "minh")
L.part("luyen", "Luyện", [
    choose("Nghe tên một ngày rồi chọn ngày đúng.", ["Thứ Ba", "Thứ Năm", "Thứ Bảy"], 1, audio="a1", row=True, explain="Thursday là thứ Năm. Từ này bắt đầu bằng /θ/.", review=["w9-l5/thursday"]),
    choose("Nghe tên một ngày rồi chọn ngày đúng.", ["Thứ Ba", "Thứ Năm", "Thứ Tư"], 0, audio="a2", row=True, explain="Tuesday là thứ Ba. Từ này bắt đầu bằng /t/.", review=["w9-l5/tuesday"]),
    choose("Hôm nay là Monday. Ngày mai là ngày nào?", ["Sunday", "Tuesday", "Wednesday"], 1, row=True, explain="Sau Monday là Tuesday.", review=["w9-l5/tuesday", "w9-l5/tomorrow"]),
    choose("Hôm nay là Friday. Ngày mai là ngày nào?", ["Thursday", "Sunday", "Saturday"], 2, row=True, explain="Sau Friday là Saturday.", review=["w9-l5/saturday"]),
    choose("Hai ngày nào là weekend?", ["Monday và Tuesday", "Saturday và Sunday", "Friday và Saturday"], 1, explain="Cuối tuần là thứ Bảy và Chủ nhật.", review=["w9-l5/weekend"]),
    choose("Chọn từ đúng: See you ___ Monday.", ["in", "at", "on"], 2, row=True, explain="Trước tên ngày dùng on.", review=["w9-l5/on-monday"]),
    choose("Chọn từ đúng: See you on Friday ___ two.", ["in", "at", "on"], 1, row=True, explain="Trước giờ dùng at.", review=["w9-l5/on-monday"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Lan bận thứ Tư.", "Lan rảnh thứ Tư.", "Lan bận thứ Hai."], 0, audio="a3", explain="I'm busy on Wednesday.", review=["w9-l5/busy", "w9-l5/wednesday"]),
    choose("Nghe một câu hẹn rồi chọn ý đúng.", ["Thứ Sáu, lúc 2 giờ", "Thứ Năm, lúc 2 giờ", "Thứ Sáu, lúc 10 giờ"], 0, at=1, audio="a4", explain="See you on Friday at two.", review=["w9-l5/see-you", "w9-l5/friday"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Minh rảnh thứ Hai và thứ Ba.", "Minh bận thứ Hai và thứ Ba.", "Minh rảnh thứ Hai và thứ Năm."], 0, audio="a5", explain="I'm free on Monday and Tuesday.", review=["w9-l5/free"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Hôm nay thứ mấy?\"", ["is", "today", "What", "it", "day"], ["What", "day", "is", "it", "today"], "what_day", "Hôm nay thứ mấy?", review=["w9-l5/what-day"]),
])

L.seq("m_days", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], gap=0.25)
L.say("m_today", "It's Tuesday. Tomorrow is Wednesday.", "lan")
L.say("m_repeat", "Sunday at nine. OK!", "lan")
L.say("q_sat", "Are you free on Saturday?", "boss", contour="rise")
L.say("q_sun", "Are you free on Sunday?", "boss", contour="rise")
L.say("a_no", "No, I'm not. I'm busy on Saturday.", "lan")
L.say("a_yes", "Yes, I'm free on Sunday.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("days", "Đọc bảy ngày theo thứ tự, từ thứ Hai tới Chủ nhật.", "m_days", "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday",
          focus="Nghe xem Wednesday có đúng hai âm tiết, và Tuesday với Thursday có khác nhau ở âm đầu không.", check=False),
    speak("today", "Nói hôm nay là thứ mấy và ngày mai là thứ mấy.", "m_today", "It's [hôm nay]. Tomorrow is [ngày mai].", ask="what_day",
          focus="Nghe xem tomorrow có nhấn ở âm tiết giữa không: to-MOR-row.", check=False),
    speak("mine", "Nói một ngày bạn bận và một ngày bạn rảnh.", "im_busy", "I'm busy on […]. I'm free on […].", focus="Nghe xem bạn có nói on trước tên ngày không.", check=False),
    quick("schedule", ["Bây giờ bạn tập đáp ngay, trong vai Lan: bận thứ Bảy, rảnh Chủ nhật. Ở câu cuối, bạn nhắc lại ngày giờ hẹn."], [
        ("q_sat", "a_no", "No, I'm not. I'm busy on Saturday.", ["w9-l5/busy"]),
        ("q_sun", "a_yes", "Yes, I'm free on Sunday.", ["w9-l5/free"]),
        ("d5", "m_repeat", "Sunday at nine. OK!", ["w9-l5/see-you"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("Wednesday", "Wednesday", prompt="Nghe tên một ngày rồi gõ lại.", review=["w9-l5/wednesday"]),
    dictation("Thursday", "Thursday", prompt="Nghe tên một ngày rồi gõ lại.", review=["w9-l5/thursday"]),
    dictation("its_tuesday", "It's Tuesday.", review=["w9-l5/tuesday"]),
    dictation("see_you", "See you on Monday.", review=["w9-l5/see-you"]),
])

for (d, vi) in DAYS:
    L.card(d.lower(), d, vi, d)
for id, en, vi, a in [
    ("what-day", "What day is it today?", "Hôm nay thứ mấy?", "what_day"), ("tomorrow", "tomorrow", "ngày mai", "tomorrow"),
    ("on-monday", "on Monday", "vào thứ Hai", "on_monday"), ("busy", "I'm busy on Saturday.", "Thứ Bảy tôi bận.", "im_busy"), ("free", "I'm free on Sunday.", "Chủ nhật tôi rảnh.", "im_free"),
    ("see-you", "See you on Monday.", "Hẹn gặp bạn thứ Hai.", "see_you"), ("weekend", "weekend", "cuối tuần (thứ Bảy và Chủ nhật)", "weekend"),
]:
    L.card(id, en, vi, a)
L.save()
