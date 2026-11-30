import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l1", "What do you do?",
    "Hết bài này, bạn hỏi được nghề của người khác với What do you do?, và nói được nghề của mình với I'm a cook. hoặc hoàn cảnh của mình với I'm a student. I'm retired.",
    ["lan", "anna"],
    realTask="Hôm nay, bạn tìm tên tiếng Anh của đúng công việc mình đang làm, rồi nói to năm lần: I'm a… hoặc I'm an… Nếu bạn không đi làm, bạn chọn một câu hợp với mình trong bài, như I'm a student. hay I'm retired.",
    canDo=["Hỏi What do you do?", "Nói nghề của mình: I'm a…", "Dùng a hoặc an trước tên nghề.", "Hỏi lại bằng And you?"],
)

dlg = L.dialogue("Người hàng xóm mới", [
    ("anna", "d1", "Hi. I'm Anna. I live in apartment five.", [("Hi.", "chào chị."), ("I'm Anna.", "tôi là Anna."), ("I live in", "tôi sống ở"), ("apartment five.", "căn hộ số năm.")], "Chào chị. Tôi là Anna. Tôi ở căn hộ số năm."),
    ("lan", "d2", "Hi, Anna. I'm Lan. Nice to meet you.", [("Hi, Anna.", "chào Anna."), ("I'm Lan.", "tôi là Lan."), ("Nice to meet you.", "rất vui được gặp chị.")], "Chào Anna. Tôi là Lan. Rất vui được gặp chị."),
    ("anna", "d3", "Nice to meet you too. What do you do, Lan?", [("Nice to meet you too.", "tôi cũng rất vui được gặp chị."), ("What do you do,", "chị làm nghề gì,"), ("Lan?", "Lan?")], "Tôi cũng rất vui được gặp chị. Chị làm nghề gì vậy, Lan?"),
    ("lan", "d4", "I'm a cook. And you?", [("I'm a cook.", "tôi là đầu bếp."), ("And you?", "còn chị?")], "Tôi làm đầu bếp. Còn chị?"),
    ("anna", "d5", "I'm a nurse.", [("I'm a nurse.", "tôi là y tá.")], "Tôi làm y tá."),
])
L.audio["d3"]["contour"] = "fall"
L.audio["d4"]["contour"] = "rise"

JOBS = [("cook", "đầu bếp, người nấu ăn"), ("nurse", "y tá, điều dưỡng"), ("cashier", "thu ngân"), ("driver", "tài xế"), ("teacher", "giáo viên"), ("student", "học sinh, sinh viên, học viên")]
for w, _ in JOBS:
    L.word(w)
L.word("job")
L.say("what_do", "What do you do?", "anna", contour="fall")
L.say("im_a_cook", "I'm a cook.", "lan")
L.say("im_a_nurse", "I'm a nurse.", "anna")
L.say("and_you", "And you?", "lan", contour="rise")
L.say("nail_tech", "I'm a nail technician.", "lan")
L.say("housekeeper", "I'm a housekeeper.", "lan")
L.say("im_an", "I'm an office worker.", "anna")
L.say("retired", "I'm retired.", "anna")
L.say("homemaker", "I'm a homemaker.", "lan")
L.say("looking", "I'm looking for a job.", "lan")
L.say("im_a_student", "I'm a student.", "lan")
L.say("hes_a", "He's a driver.", "lan")
L.say("shes_a", "She's a teacher.", "lan")

L.part("nghe", "Nghe", [
    text("Lan gặp người hàng xóm", "Một người mới chuyển tới khu nhà của Lan và gõ cửa chào. Bạn nghe đoạn hội thoại ba lượt. Hai câu chào đầu là của tuần 1."),
    *dlg,
])

L.part("hoc", "Học", [
    text("What do you do?",
         "{{what_do|Bạn làm nghề gì?}} Câu này hỏi về công việc, dù trong câu không có từ job hay work. Người Mỹ rất hay hỏi câu này khi mới quen.",
         "Nó không có nghĩa là \"bạn đang làm gì đấy\". Câu hỏi về việc đang làm lúc này là What are you doing?, bạn sẽ học sau.",
         "{{job|công việc, nghề}} là từ bạn đã gặp ở tuần 2."),
    text("I'm a…",
         "Bạn đáp bằng I'm a cộng với tên nghề: {{im_a_cook|Tôi là đầu bếp.}} {{im_a_nurse|Tôi là y tá.}}",
         "Tiếng Việt nói \"tôi làm đầu bếp\", không có gì đứng trước tên nghề. Tiếng Anh cần a ở đó, và người Việt rất hay quên. I'm cook là câu sai mà người nghe nhận ra ngay.",
         "Trước tên nghề bắt đầu bằng nguyên âm, a đổi thành an như ở tuần 2: {{im_an|Tôi là nhân viên văn phòng.}}"),
    text("Sáu nghề",
         "{{cook}}, {{nurse}}, {{cashier}}, {{driver}}, {{teacher}}, {{student}}.",
         "Thêm hai nghề nhiều người Việt ở Mỹ làm: {{nail_tech|Tôi là thợ làm móng.}} {{housekeeper|Tôi là người dọn phòng, dọn nhà.}}",
         "Nếu nghề của bạn không có ở đây, bạn tra từ điển hoặc hỏi một người biết tiếng Anh, rồi ghi lại để dùng trong cả tuần này."),
    text("Khi bạn không đi làm",
         "Câu hỏi What do you do? vẫn có câu đáp: {{im_a_student|Tôi là học viên.}} {{homemaker|Tôi ở nhà nội trợ.}} {{retired|Tôi đã nghỉ hưu.}} {{looking|Tôi đang tìm việc.}}",
         "Retired không có a đứng trước, vì nó là từ tả chứ không phải tên một nghề."),
    text("And you?",
         "Sau khi trả lời, bạn hỏi lại bằng {{and_you|Còn bạn?}}, câu bạn đã dùng sau How are you? ở tuần 1. Giọng đi lên. Hỏi lại như vậy là phép lịch sự, và nó giữ cho cuộc trò chuyện tiếp tục."),
    text("Nói về người khác",
         "Với he và she: {{hes_a|Anh ấy là tài xế.}} {{shes_a|Cô ấy là giáo viên.}}"),
])

L.say("a1", "I'm a cashier.", "minh")
L.say("a2", "She's a nurse.", "lan")
L.say("a3", "I'm a driver. And you?", "minh", contour="rise")
L.say("a4", "My husband is a cook.", "anna")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["y tá", "tài xế", "thu ngân"], 2, audio="cashier", row=True, explain="cashier là thu ngân.", review=["w11-l1/cashier"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["giáo viên", "học viên", "đầu bếp"], 0, audio="teacher", row=True, explain="teacher là giáo viên.", review=["w11-l1/teacher"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Người nói là thu ngân.", "Người nói là đầu bếp.", "Người nói là tài xế."], 0, audio="a1", explain="I'm a cashier.", review=["w11-l1/cashier"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Anh ấy là y tá.", "Cô ấy là y tá.", "Cô ấy là giáo viên."], 1, audio="a2", row=True, explain="She's a nurse.", review=["w11-l1/nurse", "w7-l3/shes"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Chồng người nói là đầu bếp.", "Người nói là đầu bếp.", "Chồng người nói là tài xế."], 0, at=1, audio="a4", explain="My husband is a cook.", review=["w11-l1/cook", "w7-l1/husband"]),
    choose("Câu nào đúng?", ["I'm cook.", "I'm a cook.", "I a cook."], 1, row=True, explain="Trước tên nghề cần có a: I'm a cook.", review=["w11-l1/im-a"]),
    choose("Chọn a hay an: I'm ___ office worker.", ["a", "an"], 1, row=True, explain="office bắt đầu bằng một nguyên âm: an.", review=["w11-l1/im-a"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm fine, thanks.", "I'm a student.", "I'm from Vietnam."], 1, audio="what_do", explain="What do you do? hỏi nghề nghiệp.", review=["w11-l1/what-do"]),
    choose("Bạn đã nghỉ hưu. Bạn đáp câu What do you do? thế nào?", ["I'm retired.", "I'm a retired.", "I'm tired."], 0, at=2, row=True, explain="retired là từ tả, không có a đứng trước.", review=["w11-l1/retired"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Bạn làm nghề gì?\"", ["do", "What", "you", "do"], ["What", "do", "you", "do"], "what_do", "Bạn làm nghề gì?", review=["w11-l1/what-do"]),
])

L.say("m_me", "I'm a cook. And you?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn nói về công việc thật của mình. Câu mẫu là của Lan, để bạn nghe nhịp của câu."),
    speak("me", "Anna hỏi bạn làm nghề gì. Bạn trả lời thật, rồi hỏi lại.", "m_me", "I'm [a / an] [nghề của bạn]. And you?", ask="what_do",
          focus="Nghe xem bạn có nói a hoặc an trước tên nghề không.", check=False),
    speak("ask", "Hỏi một người mới quen xem họ làm nghề gì.", "what_do", "What do you do?", focus="Nghe xem giọng bạn có đi xuống ở cuối câu không."),
    speak("other", "Nói nghề của một người trong gia đình bạn.", "a4x", "My [husband / wife / son…] is [a / an] […].", focus="Nghe xem is có âm /z/ ở cuối không.", check=False),
    quick("jobs", ["Bây giờ bạn tập đáp ngay, trong vai Lan: Lan là đầu bếp, chồng Lan là tài xế."], [
        ("what_do", "im_a_cook", "I'm a cook.", ["w11-l1/im-a"]),
        ("q_husband", "hes_a", "He's a driver.", ["w11-l1/driver"]),
        ("q_nurse", "no_cook", "No, I'm not. I'm a cook.", ["w11-l1/cook"]),
    ]),
])
L.say("a4x", "My husband is a driver.", "lan")
L.say("q_husband", "What does your husband do?", "anna", contour="fall")
L.say("q_nurse", "Are you a nurse?", "anna", contour="rise")
L.say("no_cook", "No, I'm not. I'm a cook.", "lan")

L.part("viet", "Viết", [
    dictation("what_do", "What do you do?", review=["w11-l1/what-do"]),
    dictation("im_a_cook", "I'm a cook.", review=["w11-l1/im-a"]),
    dictation("a2", "She's a nurse.", review=["w11-l1/nurse"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ một câu thật về công việc của bạn.", "example": "I'm a cook.",
     "pattern": "^(i'?m|i am) (an? [a-z ]+|retired|looking for a job)$", "patternOk": "Đúng khuôn rồi. Bạn nhớ câu này cho cả tuần.",
     "patternHelp": "Bạn bắt đầu bằng I'm a hoặc I'm an, rồi tới tên nghề. Nếu đã nghỉ hưu, bạn gõ I'm retired. Ví dụ:"},
])

for w, vi in JOBS:
    L.card(w, w, vi, w)
for id, en, vi, a in [
    ("what-do", "What do you do?", "Bạn làm nghề gì?", "what_do"), ("im-a", "I'm a cook.", "Tôi là đầu bếp. (cần có a)", "im_a_cook"),
    ("retired", "I'm retired.", "Tôi đã nghỉ hưu.", "retired"),
    ("homemaker", "I'm a homemaker.", "Tôi ở nhà nội trợ.", "homemaker"), ("looking", "I'm looking for a job.", "Tôi đang tìm việc.", "looking"),
    ("nail-tech", "I'm a nail technician.", "Tôi là thợ làm móng.", "nail_tech"),
]:
    L.card(id, en, vi, a)
L.save()
