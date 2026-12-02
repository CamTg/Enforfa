import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l5", "Do you have children?",
    "Hết bài này, bạn nói được nhà mình có mấy con, mấy anh chị em với I have…, hỏi được Do you have children?, và đáp bằng Yes, I do. hoặc No, I don't.",
    ["lan", "minh"],
    realTask="Hôm nay, bạn nói ba câu thật về gia đình mình bằng tiếng Anh, thành tiếng: bạn có mấy con, mấy anh em trai, mấy chị em gái. Nếu có người hỏi Do you have children?, bạn đáp bằng Yes, I do. hoặc No, I don't. rồi thêm một câu với I have…",
    canDo=["Nói I have two children. và I have one brother.", "Hỏi Do you have children?", "Đáp Yes, I do. hoặc No, I don't."],
)

dlg = L.dialogue("Chuyện con cái, anh em", [
    ("lan", "d1", "Do you have children, Minh?", [("Do you have", "bạn có"), ("children,", "con không,"), ("Minh?", "Minh?")], "Minh có con chưa?"),
    ("minh", "d2", "Yes, I do. I have one son. He's four.", [("Yes, I do.", "có."), ("I have", "tôi có"), ("one son.", "một con trai."), ("He's four.", "thằng bé bốn tuổi.")], "Có. Tôi có một con trai. Thằng bé bốn tuổi."),
    ("lan", "d3", "I have two children, a son and a daughter.", [("I have", "tôi có"), ("two children,", "hai con,"), ("a son", "một trai"), ("and a daughter.", "và một gái.")], "Tôi có hai con, một trai và một gái."),
    ("minh", "d4", "Do you have brothers and sisters?", [("Do you have", "bạn có"), ("brothers", "anh em trai"), ("and sisters?", "và chị em gái không?")], "Bạn có anh chị em không?"),
    ("lan", "d5", "I have one brother. I don't have a sister.", [("I have", "tôi có"), ("one brother.", "một người anh."), ("I don't have", "tôi không có"), ("a sister.", "chị em gái.")], "Tôi có một người anh. Tôi không có chị em gái."),
    ("minh", "d6", "And your parents?", [("And", "còn"), ("your parents?", "bố mẹ bạn?")], "Còn bố mẹ bạn?"),
    ("lan", "d7", "They're in Vietnam with my brother.", [("They're", "họ"), ("in Vietnam", "ở Việt Nam"), ("with my brother.", "với anh tôi.")], "Bố mẹ tôi ở Việt Nam với anh tôi."),
])
L.audio["d1"]["contour"] = "rise"
L.audio["d4"]["contour"] = "rise"
L.audio["d6"]["contour"] = "rise"

for w in ("parents", "children", "child", "brother", "sister"):
    L.word(w)
L.say("i_have_two", "I have two children.", "lan")
L.say("i_have_one", "I have one brother.", "lan")
L.say("do_you_have", "Do you have children?", "lan", contour="rise")
L.say("yes_i_do", "Yes, I do.", "minh")
L.say("no_i_dont", "No, I don't.", "minh")
L.say("i_dont_have", "I don't have a sister.", "lan")
L.say("one_child", "I have one child.", "minh")
L.say("brothers", "two brothers", "lan")
L.say("sisters", "three sisters", "lan")
L.say("do_bs", "Do you have brothers and sisters?", "minh", contour="rise")

L.part("nghe", "Nghe", [
    text("Lan hỏi lại Minh", "Xem ảnh xong, tới lượt Lan hỏi về gia đình Minh. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("I have…",
         "Ở tuần 2 bạn đã gặp I have a phone. Cũng động từ have ấy dùng để nói về người trong gia đình: {{i_have_two|Tôi có hai con.}} {{i_have_one|Tôi có một người anh hoặc em trai.}}",
         "Sau have là một số, rồi tới danh từ."),
    text("child và children",
         "Một đứa con là {{child}}, từ hai đứa trở lên là {{children}}. Từ này không thêm s như các từ khác: {{one_child|Tôi có một con.}}",
         "Bố mẹ gọi chung là {{parents}}."),
    text("Thêm s khi có từ hai trở lên",
         "Phần lớn danh từ thêm s khi nói về hai người, hai vật trở lên: one brother, {{brothers|hai anh em trai}}; one sister, {{sisters|ba chị em gái}}.",
         "Tiếng Việt nói \"hai anh\", \"ba chị\", danh từ giữ nguyên. Tiếng Anh cần chữ s ấy, và nó được đọc lên thành tiếng. Tuần 10 có một bài riêng về cách đọc chữ s này."),
    text("Do you have…?",
         "Để hỏi, bạn đặt Do ở đầu câu: {{do_you_have|Bạn có con không?}} Đây là câu hỏi có hoặc không, nên giọng đi lên ở cuối.",
         "Câu đáp ngắn dùng lại chữ do: {{yes_i_do|Có.}} {{no_i_dont|Không.}} Sau đó bạn nói thêm một câu cho đủ ý.",
         "Câu hỏi về anh chị em: {{do_bs|Bạn có anh chị em không?}}"),
    text("I don't have…",
         "Để nói mình không có, bạn thêm don't trước have: {{i_dont_have|Tôi không có chị em gái.}}",
         "Don't là dạng gọn của do not. Âm /t/ ở cuối rất nhẹ, nhưng nguyên âm /oʊ/ phải tròn và rõ để người nghe không nhầm với do."),
])

L.say("a1", "I have three children.", "minh")
L.say("a2", "I have two sisters.", "lan")
L.say("a3", "No, I don't. I have one sister.", "lan")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["bố mẹ", "con cái", "anh em trai"], 0, audio="parents", row=True, explain="parents là bố mẹ.", review=["w7-l5/parents"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["bố mẹ", "con cái", "chị em gái"], 1, audio="children", row=True, explain="children là con cái, từ hai đứa trở lên.", review=["w7-l5/children"]),
    choose("Chọn từ đúng: I have one ___.", ["child", "children"], 0, row=True, explain="Một đứa con là child.", review=["w7-l5/children"]),
    choose("Chọn từ đúng: I have two ___.", ["brother", "brothers"], 1, row=True, explain="Từ hai người trở lên thì thêm s.", review=["w7-l5/i-have-one"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Hai con", "Ba con", "Ba anh em trai"], 1, audio="a1", row=True, explain="I have three children.", review=["w7-l5/i-have-two"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Hai chị em gái", "Hai anh em trai", "Hai con gái"], 0, audio="a2", row=True, explain="I have two sisters.", review=["w7-l2/sister"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["Yes, I am.", "Yes, it is.", "Yes, I do."], 2, audio="do_you_have", row=True,
           explain="Câu hỏi bắt đầu bằng Do thì đáp bằng do.", review=["w7-l5/do-you-have", "w7-l5/yes-i-do"]),
    choose("Bạn chưa có con. Nghe câu hỏi rồi chọn câu đáp đúng.", ["No, I don't.", "No, I'm not.", "No, it isn't."], 0, audio="do_you_have", row=True,
           explain="Câu hỏi bắt đầu bằng Do thì đáp bằng don't.", review=["w7-l5/yes-i-do"]),
    choose("Lan được hỏi có anh em trai không. Nghe câu đáp của Lan rồi chọn ý đúng.", ["Lan có một anh em trai.", "Lan có một chị em gái.", "Lan không có anh chị em."], 1, audio="a3",
           explain="No, I don't. I have one sister.", review=["w7-l5/yes-i-do", "w7-l2/sister"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Bạn có con không?\"", ["have", "children", "Do", "you"], ["Do", "you", "have", "children"], "do_you_have", "Bạn có con không?", review=["w7-l5/do-you-have"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Tôi không có chị em gái.\"", ["have", "sister", "I", "a", "don't"], ["I", "don't", "have", "a", "sister"], "i_dont_have", "Tôi không có chị em gái.", review=["w7-l5/i-dont-have"]),
])

L.say("m_yes_two", "Yes, I do. I have two children.", "lan")
L.say("m_bs", "I have one brother and two sisters.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nói về gia đình thật của mình. Câu mẫu là của Lan và Minh, để bạn nghe nhịp của câu."),
    speak("kids", "Có người hỏi bạn có con không. Bạn đáp, rồi nói thêm một câu.", "d2", "Yes, I do. I have [số] [child / children]. hoặc No, I don't.", ask="do_you_have",
          focus="Nghe xem cuối have có âm /v/ không.", check=False),
    speak("bs", "Nói bạn có mấy anh em trai, mấy chị em gái.", "m_bs", "I have [số] [brother / brothers] and [số] [sister / sisters].",
          focus="Nghe xem bạn có đọc chữ s ở cuối khi có từ hai người trở lên không.", check=False),
    speak("ask", "Hỏi một người bạn xem họ có con không.", "do_you_have", "Do you have children?", focus="Nghe xem giọng bạn có đi lên ở cuối câu không."),
    quick("family", ["Bây giờ bạn tập đáp ngay, trong vai Lan: hai con, một anh trai, không có chị em gái, bố mẹ ở Việt Nam."], [
        ("do_you_have", "m_yes_two", "Yes, I do. I have two children.", ["w7-l5/i-have-two"]),
        ("do_bs", "d5", "I have one brother. I don't have a sister.", ["w7-l5/i-have-one", "w7-l5/i-dont-have"]),
        ("d6", "d7", "They're in Vietnam with my brother.", ["w7-l3/theyre"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("i_have_two", "I have two children.", review=["w7-l5/i-have-two"]),
    dictation("do_you_have", "Do you have children?", review=["w7-l5/do-you-have"]),
    dictation("no_i_dont", "No, I don't.", review=["w7-l5/yes-i-do"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ một câu thật về gia đình bạn, bắt đầu bằng I have.", "example": "I have two children.",
     "pattern": "^i (don'?t |do not )?have (a |an |one |two |three |four |five |six |seven |eight |nine |ten |no |[0-9]+ )[a-z ]+$",
     "patternOk": "Đúng khuôn rồi: I have, một số, rồi danh từ.", "patternHelp": "Bạn bắt đầu bằng I have, rồi tới một số viết bằng chữ, rồi tới danh từ. Ví dụ:"},
])

for id, en, vi, a in [
    ("parents", "parents", "bố mẹ", "parents"), ("children", "child · children", "một đứa con · các con", "children"),
    ("i-have-two", "I have two children.", "Tôi có hai con.", "i_have_two"), ("i-have-one", "I have one brother.", "Tôi có một người anh (em) trai.", "i_have_one"),
    ("do-you-have", "Do you have children?", "Bạn có con không?", "do_you_have"), ("yes-i-do", "Yes, I do. · No, I don't.", "Có. · Không.", "yes_i_do"),
    ("i-dont-have", "I don't have a sister.", "Tôi không có chị em gái.", "i_dont_have"),
]:
    L.card(id, en, vi, a)
L.save()
