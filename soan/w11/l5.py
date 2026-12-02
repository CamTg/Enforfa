import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l5", "Tự giới thiệu trọn vẹn",
    "Hết bài này, bạn ghép những gì đã học trong mười một tuần thành một lời tự giới thiệu sáu câu: tên, quê, nơi ở, gia đình, nghề và nơi làm việc. Bạn nói được lời ấy liền mạch trong khoảng nửa phút.",
    ["lan", "staff", "anna"],
    realTask="Hôm nay, bạn thu âm lời tự giới thiệu sáu câu của mình ba lần, mỗi lần cố nói liền hơn lần trước. Bạn giữ bản thu cuối. Trong tuần, bạn nói lời ấy với một người nói tiếng Anh: giáo viên, hàng xóm, đồng nghiệp, hoặc nhân viên ở một nơi bạn đăng ký.",
    canDo=["Tự giới thiệu bằng sáu câu liền mạch.", "Hiểu câu Tell me about yourself.", "Nối hai ý bằng and."],
)

dlg = L.dialogue("Buổi đầu ở lớp tiếng Anh", [
    ("staff", "d1", "Welcome to the class. Please tell me about yourself.", [("Welcome", "chào mừng chị"), ("to the class.", "tới lớp học."), ("Please tell me", "chị kể cho tôi nghe"), ("about yourself.", "về chị.")], "Chào mừng chị tới lớp. Chị giới thiệu về mình đi."),
    ("lan", "d2", "My name is Lan Nguyen. I'm from Vietnam.", [("My name is", "tên tôi là"), ("Lan Nguyen.", "Lan Nguyễn."), ("I'm from", "tôi từ"), ("Vietnam.", "Việt Nam tới.")], "Tên tôi là Lan Nguyễn. Tôi từ Việt Nam tới."),
    ("lan", "d3", "I live in Houston with my husband and two children.", [("I live", "tôi sống"), ("in Houston", "ở Houston"), ("with my husband", "với chồng tôi"), ("and two children.", "và hai con.")], "Tôi sống ở Houston với chồng và hai con."),
    ("lan", "d4", "I'm a cook. I work at a restaurant.", [("I'm a cook.", "tôi là đầu bếp."), ("I work", "tôi làm"), ("at a restaurant.", "ở một nhà hàng.")], "Tôi là đầu bếp. Tôi làm ở một nhà hàng."),
    ("staff", "d5", "Thank you, Lan. Nice to meet you.", [("Thank you, Lan.", "cảm ơn chị Lan."), ("Nice to meet you.", "rất vui được gặp chị.")], "Cảm ơn chị Lan. Rất vui được gặp chị."),
])

L.say("tell_me", "Tell me about yourself.", "staff")
L.say("s1", "My name is Lan Nguyen.", "lan")
L.say("s2", "I'm from Vietnam.", "lan")
L.say("s3", "I live in Houston.", "lan")
L.say("s4", "I have a husband and two children.", "lan")
L.say("s5", "I'm a cook.", "lan")
L.say("s6", "I work at a restaurant.", "lan")
L.say("full", "My name is Lan Nguyen. I'm from Vietnam. I live in Houston. I have a husband and two children. I'm a cook. I work at a restaurant.", "lan")
L.say("with", "I live with my husband and two children.", "lan")
L.say("single", "I live with my parents.", "anna")
L.say("alone", "I live alone.", "anna")
L.say("and_join", "I'm a cook, and I work at a restaurant.", "lan")
L.say("anna_full", "My name is Anna Lopez. I'm from Mexico. I live in Houston with my son. I'm a nurse. I work at the hospital.", "anna")

L.part("nghe", "Nghe", [
    text("Ngày đầu tới lớp", "Lan đăng ký một lớp tiếng Anh cho người lớn. Buổi đầu, giáo viên mời từng người tự giới thiệu. Bạn nghe đoạn hội thoại ba lượt.",
         "Mọi câu Lan nói đều là câu bạn đã học. Điều mới là nói chúng liền một mạch."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Tell me about yourself",
         "{{tell_me|Hãy kể cho tôi nghe về bạn.}} Bạn sẽ nghe câu này ở lớp học, khi xin việc, khi gặp nhân viên xã hội hay bác sĩ mới. Người hỏi muốn nghe vài câu, chứ không muốn nghe cả đời bạn.",
         "Một câu trả lời tốt dài chừng nửa phút và đi theo một thứ tự quen thuộc."),
    text("Sáu câu, theo thứ tự",
         "Một: tên. {{s1}} Hai: quê. {{s2}} Ba: nơi ở. {{s3}}",
         "Bốn: gia đình. {{s4}} Năm: nghề. {{s5}} Sáu: nơi làm. {{s6}}",
         "Ba câu đầu là của tuần 1. Câu bốn là của tuần 7. Hai câu cuối là của tuần này. Bạn nghe cả sáu câu liền nhau: {{full}}"),
    text("Câu về gia đình",
         "Bạn chọn một trong hai khuôn. Với have: I have a husband and two children. Với live with: {{with|Tôi sống với chồng và hai con.}}",
         "Nếu bạn sống với bố mẹ hoặc sống một mình: {{single|Tôi sống với bố mẹ.}} {{alone|Tôi sống một mình.}}",
         "Bạn chỉ nói điều mình muốn nói. Nếu không muốn nhắc tới gia đình, bạn bỏ câu này và lời giới thiệu vẫn trọn vẹn."),
    text("Nối hai ý bằng and",
         "Sáu câu ngắn nói liền nhau nghe hơi rời. Bạn nối hai câu có liên quan bằng and: {{and_join|Tôi là đầu bếp, và tôi làm ở một nhà hàng.}}",
         "And ở đây đọc nhẹ, như bạn đã tập ở bài 4."),
    text("Nghe một người khác",
         "Đây là lời tự giới thiệu của Anna, theo đúng thứ tự ấy: {{anna_full}}",
         "Anna nói the hospital chứ không nói a hospital, vì người nghe ở cùng khu và biết đó là bệnh viện nào."),
    text("Cách tập",
         "Bạn viết sáu câu của mình ra giấy. Đọc to ba lần. Sau đó lật tờ giấy lại và nói mà không nhìn. Bạn không cần thuộc từng chữ; bạn chỉ cần nhớ thứ tự: tên, quê, nơi ở, gia đình, nghề, nơi làm.",
         "Khi nói với người thật, bạn nhìn vào họ và nói chậm hơn bạn nghĩ là cần. Người mới học thường nói quá nhanh vì hồi hộp."),
])

L.say("q1", "What's your name?", "staff", contour="fall")
L.say("q2", "Where are you from?", "staff", contour="fall")
L.say("q3", "Where do you live?", "staff", contour="fall")
L.say("q4", "Do you have children?", "staff", contour="rise")
L.say("q5", "What do you do?", "staff", contour="fall")
L.say("q6", "Where do you work?", "staff", contour="fall", ipa="wˌɛɹ dʊ juː wˈɜːk?")
L.say("a4", "Yes, I do. I have two children.", "lan")
L.part("luyen", "Luyện", [
    text("Ghép câu hỏi với câu trả lời", "Mỗi câu trong lời tự giới thiệu là câu trả lời cho một câu hỏi bạn đã học. Bạn nghe câu hỏi và chọn câu của Lan."),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm from Vietnam.", "I live in Houston.", "I work at a restaurant."], 0, audio="q2", explain="Where are you from? hỏi quê.", review=["w1-l5/im-from"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm from Vietnam.", "I live in Houston.", "I work at a restaurant."], 1, audio="q3", explain="Where do you live? hỏi nơi ở.", review=["w6-l3/i-live-in"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm from Vietnam.", "I live in Houston.", "I work at a restaurant."], 2, audio="q6", explain="Where do you work? hỏi nơi làm việc.", review=["w11-l3/i-work-at"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I work at a restaurant.", "I'm a cook.", "I'm fine."], 1, audio="q5", explain="What do you do? hỏi nghề.", review=["w11-l1/im-a"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["Yes, I am.", "Yes, it is.", "Yes, I do. I have two children."], 2, audio="q4", explain="Do you have children? đáp bằng Yes, I do.", review=["w7-l5/i-have-two"]),
    choose("Trong lời tự giới thiệu, câu nào thường đứng đầu?", ["I'm a cook.", "My name is Lan Nguyen.", "I live in Houston."], 1, explain="Bạn bắt đầu bằng tên.", review=["w11-l5/order"]),
    choose("Chọn từ đúng: I live ___ Houston.", ["at", "in", "on"], 1, row=True, explain="Trước tên thành phố dùng in.", review=["w6-l3/i-live-in"]),
    choose("Chọn từ đúng: I work ___ a restaurant.", ["at", "from", "on"], 0, row=True, explain="Trước nơi làm việc dùng at.", review=["w11-l3/i-work-at"]),
    choose("Chọn từ đúng: I'm ___ Vietnam.", ["in", "at", "from"], 2, row=True, explain="Nói quê thì dùng from.", review=["w1-l5/im-from"]),
    order("Bấm lần lượt các phần để xếp lời tự giới thiệu theo thứ tự quen thuộc.", ["I'm a cook.", "I'm from Vietnam.", "My name is Lan.", "I live in Houston."], ["My name is Lan.", "I'm from Vietnam.", "I live in Houston.", "I'm a cook."],
          "full4", "Tên, quê, nơi ở, nghề.", review=["w11-l5/order"]),
])
L.say("full4", "My name is Lan. I'm from Vietnam. I live in Houston. I'm a cook.", "lan")

L.part("noi", "Nói", [
    text(None, "Bạn nói về chính mình. Ba lần thu đầu, mỗi lần hai câu. Lần cuối, bạn nói cả sáu câu liền nhau."),
    speak("p1", "Nói tên và quê của bạn.", "d2", "My name is [họ tên]. I'm from [quê].", focus="Nghe xem name có âm /m/ ở cuối, và from có đọc nhẹ không.", check=False),
    speak("p2", "Nói nơi ở và gia đình của bạn.", "d3", "I live in [thành phố] with […]. hoặc I live in [thành phố]. I have […].", focus="Nghe xem live có âm /v/ ở cuối không.", check=False),
    speak("p3", "Nói nghề và nơi làm của bạn.", "d4", "I'm [a / an] [nghề]. I work at [nơi làm].", focus="Nghe xem bạn có nói a trước tên nghề không.", check=False),
    speak("full", "Giáo viên mời bạn tự giới thiệu. Bạn nói cả sáu câu liền nhau, không nhìn giấy.", "full", "Tên. Quê. Nơi ở. Gia đình. Nghề. Nơi làm.", ask="tell_me",
          focus="Nghe xem bạn có ngừng lâu ở chỗ nào không. Chỗ ấy là câu cần tập thêm.", check=False),
    {"type": "compare", "prompt": "So với tuần 1", "first": "w1-l1/intro", "latest": "w11-l5/full", "firstLabel": "Bản thu ở bài đầu tiên: Hi. My name is…", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu lời tự giới thiệu ở bài đầu tiên của tuần 1, rồi nghe bản vừa thu. Mười một tuần trước bạn nói được một câu. Hôm nay bạn nói sáu câu."]},
])

L.part("viet", "Viết", [
    dictation("s3", "I live in Houston.", review=["w6-l3/i-live-in"]),
    dictation("d4", "I'm a cook. I work at a restaurant.", review=["w11-l1/im-a", "w11-l3/i-work-at"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ câu đầu tiên trong lời tự giới thiệu của bạn.", "example": "My name is Lan Nguyen.",
     "pattern": "^my name is [a-z .'-]+$", "patternOk": "Tốt. Bạn viết tiếp năm câu còn lại ra giấy, theo thứ tự trong bài.",
     "patternHelp": "Bạn bắt đầu bằng My name is, rồi tới họ tên. Ví dụ:"},
    {"type": "write", "mode": "intro", "prompt": "Gõ câu về nghề của bạn.", "example": "I'm a cook.",
     "pattern": "^(i'?m|i am) (an? [a-z ]+|retired|looking for a job)$", "patternOk": "Đúng khuôn rồi.",
     "patternHelp": "Bạn bắt đầu bằng I'm a hoặc I'm an, rồi tới tên nghề. Ví dụ:"},
])

for id, en, vi, a in [
    ("tell-me", "Tell me about yourself.", "Hãy kể cho tôi nghe về bạn.", "tell_me"),
    ("order", "name · from · live · family · job · work", "Thứ tự lời tự giới thiệu: tên, quê, nơi ở, gia đình, nghề, nơi làm.", "full"),
    ("live-with", "I live with my husband and two children.", "Tôi sống với chồng và hai con.", "with"),
    ("live-alone", "I live alone.", "Tôi sống một mình.", "alone"),
    ("and-join", "I'm a cook, and I work at a restaurant.", "Tôi là đầu bếp, và tôi làm ở một nhà hàng.", "and_join"),
]:
    L.card(id, en, vi, a)
L.save()
