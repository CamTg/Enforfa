import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l1", "Đây là gia đình tôi",
    "Hết bài này, bạn giới thiệu được chồng, vợ, con trai, con gái của mình với This is my…, nói tên từng người với His name is… và Her name is…, và hỏi được Who's this?",
    ["lan", "minh"],
    realTask="Hôm nay, bạn mở một tấm ảnh gia đình trên điện thoại và giới thiệu từng người bằng tiếng Anh, thành tiếng: This is my… His name is… hoặc Her name is… Nếu có dịp, bạn cho một người nói tiếng Anh xem tấm ảnh ấy.",
    canDo=["Giới thiệu người thân bằng This is my…", "Nói tên một người bằng His name is… hoặc Her name is…", "Hỏi Who's this?"],
)

dlg = L.dialogue("Tấm ảnh gia đình", [
    ("minh", "d1", "Nice photo! Who's this?", [("Nice photo!", "ảnh đẹp quá!"), ("Who's", "ai"), ("this?", "đây?")], "Ảnh đẹp quá! Đây là ai?"),
    ("lan", "d2", "This is my husband. His name is Nam.", [("This is", "đây là"), ("my husband.", "chồng tôi."), ("His name", "tên anh ấy"), ("is Nam.", "là Nam.")], "Đây là chồng tôi. Anh ấy tên là Nam."),
    ("minh", "d3", "And who's this?", [("And", "còn"), ("who's this?", "đây là ai?")], "Còn đây là ai?"),
    ("lan", "d4", "This is my daughter. Her name is Mai.", [("This is", "đây là"), ("my daughter.", "con gái tôi."), ("Her name", "tên con bé"), ("is Mai.", "là Mai.")], "Đây là con gái tôi. Con bé tên là Mai."),
    ("minh", "d5", "And this is your son?", [("And this is", "còn đây là"), ("your son?", "con trai bạn à?")], "Còn đây là con trai bạn à?"),
    ("lan", "d6", "Yes. His name is Huy.", [("Yes.", "ừ."), ("His name", "tên thằng bé"), ("is Huy.", "là Huy.")], "Ừ. Thằng bé tên là Huy."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"
L.audio["d5"]["contour"] = "rise"

for w in ("husband", "wife", "son", "daughter", "family"):
    L.word(w)
L.say("whos_this", "Who's this?", "minh", contour="fall")
L.say("this_is_my", "This is my husband.", "lan")
L.say("this_is_my_wife", "This is my wife.", "minh")
L.say("his_name", "His name is Nam.", "lan")
L.say("her_name", "Her name is Mai.", "lan")
for w in ("my", "your", "his", "her"):
    L.say(w, w + " name", "lan")
L.say("my_family", "This is my family.", "lan")

L.part("nghe", "Nghe", [
    text("Lan cho Minh xem ảnh", "Lan cho Minh xem một tấm ảnh gia đình trên điện thoại, và Minh hỏi về từng người. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Bốn từ đầu tiên về gia đình",
         "{{husband|chồng}} và {{wife|vợ}}; {{son|con trai}} và {{daughter|con gái}}. Cả nhà là {{family|gia đình}}.",
         "Tiếng Anh không phân biệt anh, em, con, cháu theo tuổi tác như tiếng Việt. Một từ son dùng cho mọi người con trai, dù lớn hay bé."),
    text("This is my…",
         "Để giới thiệu một người, bạn dùng This is, như khi nói tên một vật ở tuần 2: {{this_is_my|Đây là chồng tôi.}} {{this_is_my_wife|Đây là vợ tôi.}}",
         "Câu này dùng được cả khi người ấy đứng ngay cạnh bạn, lẫn khi bạn chỉ vào một tấm ảnh."),
    text("my, your, his, her",
         "Bốn từ my, your, his, her đứng trước một danh từ để nói người hay vật ấy là của ai. Bạn nghe chúng đi với name: {{my|tên tôi}}, {{your|tên bạn}}, {{his|tên anh ấy, tên ông ấy}}, {{her|tên cô ấy, tên bà ấy}}.",
         "Tiếng Việt nói \"chồng tôi\", với \"tôi\" đứng sau. Tiếng Anh đặt my lên trước: my husband.",
         "Chọn his hay her là theo người có tên ấy, nam hay nữ: {{his_name|Anh ấy tên là Nam.}} {{her_name|Cô ấy tên là Mai.}}"),
    text("Who's this?",
         "{{whos_this|Đây là ai?}} dùng để hỏi về một người. Who's là dạng gọn của Who is.",
         "Với đồ vật bạn hỏi What's this?, còn với người bạn hỏi Who's this?"),
])

L.say("q_wife", "Is this your wife?", "lan", contour="rise")
L.say("q_son", "Is this your son?", "minh", contour="rise")
L.say("yes_it_is", "Yes, it is.", "lan")
L.say("no_daughter", "No. This is my daughter.", "lan")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["chồng", "vợ", "con trai"], 0, audio="husband", row=True, explain="husband là chồng.", review=["w7-l1/husband"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["con trai", "con gái", "vợ"], 1, audio="daughter", row=True, explain="daughter là con gái.", review=["w7-l1/daughter"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["chồng", "con gái", "con trai"], 2, audio="son", row=True, explain="son là con trai.", review=["w7-l1/son"]),
    choose("Chọn his hay her: This is my daughter. ___ name is Mai.", ["His", "Her"], 1, row=True, explain="Con gái là nữ, nên dùng Her.", review=["w7-l1/her-name"]),
    choose("Chọn his hay her: This is my husband. ___ name is Nam.", ["His", "Her"], 0, row=True, explain="Chồng là nam, nên dùng His.", review=["w7-l1/his-name"]),
    choose("Chọn his hay her: This is my son. ___ name is Huy.", ["His", "Her"], 0, row=True, explain="Con trai là nam, nên dùng His.", review=["w7-l1/his-name"]),
    choose("Bạn chỉ vào một người trong ảnh và muốn biết đó là ai. Bạn hỏi câu nào?", ["What's this?", "Who's this?", "Where is this?"], 1,
           explain="Với người, bạn hỏi Who's this?", review=["w7-l1/whos-this"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["This is my husband.", "It's a phone.", "I'm at home."], 0, audio="whos_this",
           explain="Who's this? hỏi về một người.", review=["w7-l1/whos-this", "w7-l1/this-is-my"]),
    choose("Minh chỉ vào con gái bạn và hỏi. Nghe câu hỏi rồi chọn câu đáp đúng.", ["Yes, it is.", "No. This is my daughter."], 1, audio="q_son",
           explain="Minh hỏi đây có phải con trai bạn không. Đó là con gái bạn.", review=["w7-l1/daughter", "w7-l1/son"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Đây là con gái tôi.\"", ["my", "daughter", "is", "This"], ["This", "is", "my", "daughter"], "d4", "Đây là con gái tôi.", review=["w7-l1/this-is-my"]),
])

L.say("m_daughter", "This is my daughter. Her name is Mai.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn giới thiệu người thân thật của mình. Câu mẫu là của Lan, để bạn nghe nhịp của câu."),
    speak("one", "Giới thiệu một người nam trong gia đình bạn, rồi nói tên người ấy.", "d2", "This is my [husband / son]. His name is [tên].", ask="whos_this",
          focus="Nghe xem cuối his có âm /z/, và cuối name có âm /m/ không.", check=False),
    speak("two", "Giới thiệu một người nữ trong gia đình bạn, rồi nói tên người ấy.", "m_daughter", "This is my [wife / daughter]. Her name is [tên].",
          focus="Nghe xem bạn dùng her có đúng không, và đầu this có âm /ð/ không.", check=False),
    speak("ask", "Chỉ vào một người trong ảnh và hỏi đó là ai.", "whos_this", "Who's this?", focus="Nghe xem cuối who's có âm /z/ không.", check=False),
])

L.part("viet", "Viết", [
    dictation("this_is_my", "This is my husband.", review=["w7-l1/this-is-my"]),
    dictation("her_name", "Her name is Mai.", review=["w7-l1/her-name"]),
    dictation("whos_this", "Who's this?", review=["w7-l1/whos-this"]),
])

for id, en, vi, a in [
    ("husband", "husband", "chồng", "husband"), ("wife", "wife", "vợ", "wife"), ("son", "son", "con trai", "son"), ("daughter", "daughter", "con gái", "daughter"),
    ("family", "family", "gia đình", "family"), ("this-is-my", "This is my husband.", "Đây là chồng tôi.", "this_is_my"),
    ("his-name", "His name is Nam.", "Anh ấy tên là Nam.", "his_name"), ("her-name", "Her name is Mai.", "Cô ấy tên là Mai.", "her_name"),
    ("whos-this", "Who's this?", "Đây là ai?", "whos_this"), ("his", "his name", "tên anh ấy, tên ông ấy (his = của anh ấy)", "his"), ("her", "her name", "tên cô ấy, tên bà ấy (her = của cô ấy)", "her"),
]:
    L.card(id, en, vi, a)
L.save()
