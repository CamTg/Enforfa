import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l1", "Where is the restroom?",
    "Hết bài này, bạn hỏi được nhà vệ sinh, thang máy, lối ra ở đâu với Excuse me. Where is the…?, và hiểu được câu chỉ đường ngắn: It's over there. It's on the left. It's on the right.",
    ["lan", "staff"],
    realTask="Hôm nay, ở một siêu thị, phòng khám hay toà nhà bạn tới, bạn hỏi một nhân viên: Excuse me. Where is the restroom? Bạn nghe câu đáp, nhắc lại phần chính, rồi cảm ơn. Nếu hôm nay không ra ngoài, bạn tập trọn đoạn ấy thành tiếng ba lần.",
    canDo=["Mở lời với người lạ bằng Excuse me.", "Hỏi Where is the restroom?", "Hiểu over there, on the left, on the right."],
)

dlg = L.dialogue("Ở sảnh phòng khám", [
    ("lan", "d1", "Excuse me. Where is the restroom?", [("Excuse me.", "xin lỗi chị."), ("Where is", "ở đâu"), ("the restroom?", "nhà vệ sinh?")], "Xin lỗi chị. Nhà vệ sinh ở đâu ạ?"),
    ("staff", "d2", "It's over there, on the left.", [("It's", "nó ở"), ("over there,", "đằng kia,"), ("on the left.", "bên trái.")], "Ở đằng kia, bên trái."),
    ("lan", "d3", "On the left. Thank you.", [("On the left.", "bên trái."), ("Thank you.", "cảm ơn chị.")], "Bên trái. Cảm ơn chị."),
    ("staff", "d4", "You're welcome.", [("You're welcome.", "không có gì.")], "Không có gì."),
    ("lan", "d5", "And where is the elevator?", [("And", "còn"), ("where is", "ở đâu"), ("the elevator?", "thang máy?")], "Còn thang máy ở đâu ạ?"),
    ("staff", "d6", "It's right here, on the right.", [("It's", "nó ở"), ("right here,", "ngay đây,"), ("on the right.", "bên phải.")], "Ngay đây, bên phải."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d5"]["contour"] = "fall"

for w in ("restroom", "elevator", "exit", "stairs", "left", "right", "here", "there"):
    L.word(w)
L.say("excuse_me", "Excuse me.", "lan")
L.say("where_restroom", "Where is the restroom?", "lan", contour="fall")
L.say("where_exit", "Where is the exit?", "lan", contour="fall")
L.say("wheres", "Where's the elevator?", "lan", contour="fall")
L.say("over_there", "It's over there.", "staff")
L.say("on_left", "It's on the left.", "staff")
L.say("on_right", "It's on the right.", "staff")
L.say("right_here", "It's right here.", "staff")
L.say("youre_welcome", "You're welcome.", "staff")

L.part("nghe", "Nghe", [
    text("Lan hỏi đường trong phòng khám", "Lan tới một phòng khám lần đầu và hỏi nhân viên ở sảnh. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Excuse me",
         "Khi muốn hỏi một người lạ, bạn mở lời bằng {{excuse_me|xin lỗi, cho tôi hỏi}}. Câu này báo cho người kia biết bạn sắp hỏi, và họ sẽ dừng lại để nghe.",
         "Sorry dùng khi bạn làm phiền hay có lỗi. Excuse me dùng để gọi sự chú ý, hoặc để xin đi qua khi có người chắn lối."),
    text("Where is the…?",
         "Ở tuần 2 bạn đã hỏi Where are you? Để hỏi về một nơi hay một vật, bạn dùng is: {{where_restroom|Nhà vệ sinh ở đâu?}} {{where_exit|Lối ra ở đâu?}}",
         "Trong lời nói nhanh, Where is rút gọn thành Where's: {{wheres|Thang máy ở đâu?}}",
         "Đây là câu hỏi mở bằng Where, nên giọng đi xuống ở cuối câu."),
    text("Bốn nơi cần biết",
         "{{restroom|nhà vệ sinh}}, {{elevator|thang máy}}, {{exit|lối ra}}, {{stairs|cầu thang bộ}}.",
         "Ở Mỹ, nơi công cộng dùng từ restroom. Trong nhà riêng người ta nói bathroom. Từ toilet chỉ cái bồn cầu, nên hỏi Where is the toilet? nghe hơi thô.",
         "Trước tên nơi chốn có the, vì cả hai người đều hiểu đó là nhà vệ sinh của toà nhà này."),
    text("Câu chỉ đường",
         "Câu đáp thường bắt đầu bằng It's: {{over_there|Nó ở đằng kia.}} {{right_here|Nó ở ngay đây.}} {{on_left|Nó ở bên trái.}} {{on_right|Nó ở bên phải.}}",
         "{{left|trái}} và {{right|phải}}; {{here|đây}} và {{there|kia, đó}}. Người chỉ đường hầu như luôn chỉ tay theo, nên bạn nhìn tay họ trong lúc nghe.",
         "Từ right có hai nghĩa trong bài này. On the right là bên phải. Right here là ngay đây."),
    text("Nhắc lại rồi cảm ơn",
         "Lan nhắc lại phần chính của câu chỉ đường: On the left. Nếu Lan nghe sai, nhân viên sẽ sửa ngay. Đây là cách kiểm tra bạn đã dùng với số ở tuần 3.",
         "Khi bạn cảm ơn, người kia thường đáp {{youre_welcome|Không có gì.}}"),
])

L.say("q_stairs", "Where are the stairs?", "lan", contour="fall")
L.say("a_left", "It's over there, on the left.", "staff")
L.say("a_right", "It's over there, on the right.", "minh")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["thang máy", "lối ra", "nhà vệ sinh"], 2, audio="restroom", row=True, explain="restroom là nhà vệ sinh.", review=["w8-l1/restroom"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["thang máy", "cầu thang bộ", "lối ra"], 0, audio="elevator", row=True, explain="elevator là thang máy.", review=["w8-l1/elevator"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["lối vào", "lối ra", "cầu thang bộ"], 1, audio="exit", row=True, explain="exit là lối ra.", review=["w8-l1/exit"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Bên trái", "Bên phải", "Ngay đây"], 0, audio="on_left", row=True, explain="It's on the left.", review=["w8-l1/on-left"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Đằng kia, bên trái", "Đằng kia, bên phải", "Ngay đây, bên phải"], 1, audio="a_right", explain="It's over there, on the right.", review=["w8-l1/on-right", "w8-l1/over-there"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Ở đằng kia", "Ở bên phải", "Ở ngay đây"], 2, audio="right_here", row=True, explain="It's right here: ngay đây.", review=["w8-l1/right-here"]),
    choose("Bạn muốn hỏi đường một người lạ. Bạn mở lời bằng câu nào?", ["Excuse me.", "You're welcome.", "I'm fine."], 0, at=1, row=True, explain="Excuse me gọi sự chú ý của người kia.", review=["w8-l1/excuse-me"]),
    choose("Ở một siêu thị, câu nào lịch sự hơn?", ["Where is the toilet?", "Where is the restroom?"], 1, explain="Ở nơi công cộng tại Mỹ, người ta dùng từ restroom.", review=["w8-l1/restroom"]),
    choose("Người ta nói Thank you. với bạn. Bạn đáp thế nào?", ["Excuse me.", "Yes, I do.", "You're welcome."], 2, row=True, explain="You're welcome đáp lại lời cảm ơn.", review=["w8-l1/youre-welcome"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Nhà vệ sinh ở đâu?\"", ["the", "Where", "restroom", "is"], ["Where", "is", "the", "restroom"], "where_restroom", "Nhà vệ sinh ở đâu?", review=["w8-l1/where-is"]),
])

L.say("m_ask", "Excuse me. Where is the restroom?", "lan", contour="fall")
L.say("m_exit", "Excuse me. Where is the exit?", "lan", contour="fall")
L.say("m_left", "On the left. Thank you.", "lan")
L.say("m_right", "On the right. Thank you.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Bạn ở sảnh một toà nhà. Hỏi một nhân viên xem nhà vệ sinh ở đâu.", "m_ask", "Excuse me. Where is the restroom?", focus="Nghe xem giọng bạn có đi xuống ở cuối câu, và đầu the có âm /ð/ không."),
    speak("exit", "Hỏi xem lối ra ở đâu.", "m_exit", "Excuse me. Where is the exit?", focus="Nghe xem exit có nhấn ở âm tiết đầu, và cuối từ có âm /t/ không."),
    quick("repeat", ["Bây giờ bạn tập nhắc lại câu chỉ đường rồi cảm ơn. Bạn nghe nhân viên chỉ, rồi nói lại phần chính và thêm Thank you."], [
        ("on_left", "m_left", "On the left. Thank you.", ["w8-l1/on-left"]),
        ("on_right", "m_right", "On the right. Thank you.", ["w8-l1/on-right"]),
        ("a_left", "m_left", "On the left. Thank you.", ["w8-l1/over-there"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("where_restroom", "Where is the restroom?", review=["w8-l1/where-is"]),
    dictation("on_left", "It's on the left.", review=["w8-l1/on-left"]),
    dictation("over_there", "It's over there.", review=["w8-l1/over-there"]),
    dictation("exit", "exit", prompt="Nghe một từ rồi gõ lại.", review=["w8-l1/exit"]),
])

for id, en, vi, a in [
    ("excuse-me", "Excuse me.", "Xin lỗi, cho tôi hỏi.", "excuse_me"), ("where-is", "Where is the restroom?", "Nhà vệ sinh ở đâu?", "where_restroom"),
    ("restroom", "restroom", "nhà vệ sinh (nơi công cộng)", "restroom"), ("elevator", "elevator", "thang máy", "elevator"), ("exit", "exit", "lối ra", "exit"), ("stairs", "stairs", "cầu thang bộ", "stairs"),
    ("over-there", "It's over there.", "Nó ở đằng kia.", "over_there"), ("right-here", "It's right here.", "Nó ở ngay đây.", "right_here"),
    ("on-left", "It's on the left.", "Nó ở bên trái.", "on_left"), ("on-right", "It's on the right.", "Nó ở bên phải.", "on_right"),
    ("youre-welcome", "You're welcome.", "Không có gì.", "youre_welcome"),
]:
    L.card(id, en, vi, a)
L.save()
