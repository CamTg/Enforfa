import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l3", "I'm tired. I'm hungry.",
    "Hết bài này, bạn nói được mình đang thấy thế nào với I'm tired, hungry, thirsty, sick, hỏi được Are you OK?, và biết I'm cold khác It's cold ở đâu.",
    ["lan", "minh"],
    realTask="Hôm nay, vào ba lúc khác nhau trong ngày, bạn tự hỏi How are you? và trả lời thật bằng một câu tiếng Anh, thành tiếng: I'm tired. I'm hungry. I'm fine. Nếu một người nói tiếng Anh hỏi How are you?, bạn thử đáp bằng một câu thật thay cho I'm fine.",
    canDo=["Nói I'm tired. I'm hungry. I'm thirsty. I'm sick.", "Hỏi Are you OK? và đáp lại.", "Dùng đúng I'm cold và It's cold."],
)

dlg = L.dialogue("Giờ nghỉ trưa", [
    ("minh", "d1", "Hi, Lan. How are you today?", [("Hi, Lan.", "chào Lan."), ("How are you", "bạn thế nào"), ("today?", "hôm nay?")], "Chào Lan. Hôm nay bạn thế nào?"),
    ("lan", "d2", "I'm tired. And I'm cold.", [("I'm tired.", "tôi mệt."), ("And", "và"), ("I'm cold.", "tôi lạnh.")], "Tôi mệt. Và tôi thấy lạnh."),
    ("minh", "d3", "Are you sick?", [("Are you", "bạn có"), ("sick?", "ốm không?")], "Bạn ốm à?"),
    ("lan", "d4", "No, I'm not. I'm hungry!", [("No, I'm not.", "không."), ("I'm hungry!", "tôi đói!")], "Không. Tôi đói!"),
    ("minh", "d5", "Me too. Let's eat.", [("Me too.", "tôi cũng vậy."), ("Let's eat.", "mình đi ăn đi.")], "Tôi cũng vậy. Mình đi ăn đi."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

for w in ("tired", "hungry", "thirsty", "sick", "fine", "happy", "sad", "cold", "hot"):
    L.word(w)
L.say("im_tired", "I'm tired.", "lan")
L.say("im_hungry", "I'm hungry.", "lan")
L.say("im_thirsty", "I'm thirsty.", "minh")
L.say("im_sick", "I'm sick today.", "lan")
L.say("im_fine", "I'm fine.", "minh")
L.say("im_ok", "I'm OK.", "lan")
L.say("are_you_ok", "Are you OK?", "minh", contour="rise")
L.say("im_cold", "I'm cold.", "lan")
L.say("its_cold", "It's cold.", "lan")
L.say("me_too", "Me too.", "minh")
L.say("hes_sick", "He's sick.", "lan")
L.say("shes_tired", "She's tired.", "lan")
L.say("no_im_not", "No, I'm not.", "lan")
L.say("yes_i_am", "Yes, I am.", "lan")

L.part("nghe", "Nghe", [
    text("Lan không được khoẻ", "Giờ nghỉ trưa ở chỗ làm, Minh thấy Lan có vẻ mệt. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("I'm + một từ tả mình",
         "Bạn đã dùng I'm để nói tên và nơi ở. Cũng khuôn ấy dùng để nói mình đang thấy thế nào: {{im_tired|Tôi mệt.}} {{im_hungry|Tôi đói.}} {{im_thirsty|Tôi khát.}} {{im_sick|Hôm nay tôi ốm.}}",
         "Tiếng Việt nói \"tôi mệt\" không cần động từ. Tiếng Anh luôn cần am, ở đây gọn lại thành 'm."),
    text("Sáu từ tả mình",
         "{{tired|mệt}}, {{hungry|đói}}, {{thirsty|khát}}, {{sick|ốm}}, {{happy|vui}}, {{sad|buồn}}.",
         "Hungry và thirsty đều nhấn ở âm tiết đầu. Thirsty bắt đầu bằng âm /θ/ của three."),
    text("I'm cold và It's cold",
         "{{its_cold|Trời lạnh.}} nói về thời tiết. {{im_cold|Tôi thấy lạnh.}} nói về chính bạn. Trong một căn phòng bật máy lạnh, bạn nói I'm cold dù ngoài trời đang nóng.",
         "Hot cũng vậy: It's hot là trời nóng, I'm hot là tôi thấy nóng."),
    text("How are you? và câu trả lời thật",
         "Ở tuần 1, bạn đáp How are you? bằng Good, thanks. Với người lạ, đó vẫn là câu đáp đúng, vì câu hỏi ấy chỉ là lời chào.",
         "Với người quen, bạn có thể đáp thật: {{im_fine|Tôi ổn.}} {{im_ok|Tôi tạm ổn.}} {{im_tired|Tôi mệt.}}",
         "Khi thấy ai có vẻ không khoẻ, bạn hỏi {{are_you_ok|Bạn có sao không?}}"),
    text("Hỏi và đáp ngắn",
         "Câu hỏi đảo Are lên đầu, như Are you at home? ở tuần 2. Câu đáp ngắn là {{yes_i_am|Có.}} hoặc {{no_im_not|Không.}}",
         "Khi mình cũng thấy giống người kia, bạn nói {{me_too|Tôi cũng vậy.}}"),
    text("Nói về người khác",
         "Với he và she của tuần 7, bạn nói được về người nhà: {{hes_sick|Thằng bé (anh ấy) bị ốm.}} {{shes_tired|Con bé (cô ấy) mệt.}}",
         "Câu My son is sick today là câu bạn sẽ cần khi gọi tới trường xin cho con nghỉ."),
])

L.say("a1", "I'm thirsty.", "lan")
L.say("a2", "She's sick today.", "minh")
L.say("a3", "I'm not hungry. I'm tired.", "lan")
L.say("q_tired", "Are you tired?", "minh", contour="rise")
L.say("son_sick", "My son is sick today.", "lan")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["đói", "khát", "mệt"], 0, audio="hungry", row=True, explain="hungry là đói.", review=["w9-l3/hungry"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["ốm", "mệt", "buồn"], 1, audio="tired", row=True, explain="tired là mệt.", review=["w9-l3/tired"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Người nói đang đói.", "Người nói đang mệt.", "Người nói đang khát."], 2, audio="a1", explain="I'm thirsty.", review=["w9-l3/thirsty"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Một người nữ bị ốm.", "Một người nam bị ốm.", "Người nói bị ốm."], 0, audio="a2", explain="She's sick today.", review=["w9-l3/sick", "w7-l3/shes"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Người nói đói và mệt.", "Người nói mệt, không đói.", "Người nói đói, không mệt."], 1, audio="a3", explain="I'm not hungry. I'm tired.", review=["w9-l3/tired", "w9-l3/hungry"]),
    choose("Phòng bật máy lạnh quá mạnh. Bạn nói câu nào?", ["It's cold today.", "I'm cold.", "I'm a cold."], 1, explain="Bạn nói về cảm giác của mình: I'm cold.", review=["w9-l3/im-cold"]),
    choose("Bạn nhìn ra ngoài trời đang có tuyết. Bạn nói câu nào?", ["It's cold.", "I'm cold.", "He's cold."], 0, row=True, explain="Bạn nói về thời tiết: It's cold.", review=["w9-l1/its-cold"]),
    choose("Bạn không mệt. Nghe câu hỏi rồi chọn câu đáp đúng.", ["No, it isn't.", "No, I don't.", "No, I'm not."], 2, audio="q_tired", row=True, explain="Câu hỏi mở bằng Are you, nên bạn đáp No, I'm not.", review=["w9-l3/are-you-ok"]),
    choose("Một đồng nghiệp trông rất mệt. Bạn hỏi câu nào?", ["Are you OK?", "How old are you?", "Where are you?"], 0, at=1, row=True, explain="Are you OK? hỏi người kia có sao không.", review=["w9-l3/are-you-ok"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Hôm nay con trai tôi bị ốm.\"", ["sick", "son", "today", "My", "is"], ["My", "son", "is", "sick", "today"], "son_sick", "Hôm nay con trai tôi bị ốm.", review=["w9-l3/sick"]),
])

L.say("m_real", "I'm tired and hungry.", "lan")
L.say("q_how", "How are you today?", "minh", contour="fall")
L.say("q_sick", "Are you sick?", "minh", contour="rise")
L.say("q_hungry", "Are you hungry?", "minh", contour="rise")
L.say("a_yes_hungry", "Yes, I am.", "lan")
L.part("noi", "Nói", [
    text(None, "Ở câu đầu, bạn nói thật về mình lúc này. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("real", "Minh hỏi hôm nay bạn thế nào. Bạn trả lời thật bằng một hoặc hai từ tả.", "m_real", "I'm [fine / OK / tired / hungry / happy…].", ask="q_how",
          focus="Nghe xem I'm có âm /m/ ở cuối không.", check=False),
    speak("sick", "Nói rằng hôm nay con trai bạn bị ốm.", "son_sick", "My son is sick today.", focus="Nghe xem cuối sick có âm /k/ không."),
    speak("ok", "Bạn thấy một người có vẻ không khoẻ. Hỏi xem họ có sao không.", "are_you_ok", "Are you OK?", focus="Nghe xem giọng bạn có đi lên ở cuối câu không."),
    quick("lunch", ["Bây giờ bạn tập đáp ngay, trong vai Lan lúc nghỉ trưa: mệt, đói, không ốm."], [
        ("q_how", "im_tired", "I'm tired.", ["w9-l3/tired"]),
        ("q_sick", "no_im_not", "No, I'm not.", ["w9-l3/are-you-ok"]),
        ("q_hungry", "a_yes_hungry", "Yes, I am.", ["w9-l3/hungry"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("im_tired", "I'm tired.", review=["w9-l3/tired"]),
    dictation("im_hungry", "I'm hungry.", review=["w9-l3/hungry"]),
    dictation("are_you_ok", "Are you OK?", review=["w9-l3/are-you-ok"]),
    dictation("son_sick", "My son is sick today.", review=["w9-l3/sick"]),
])

for id, en, vi, a in [
    ("tired", "I'm tired.", "Tôi mệt.", "im_tired"), ("hungry", "I'm hungry.", "Tôi đói.", "im_hungry"), ("thirsty", "I'm thirsty.", "Tôi khát.", "im_thirsty"),
    ("sick", "I'm sick today.", "Hôm nay tôi ốm.", "im_sick"), ("im-fine", "I'm fine. · I'm OK.", "Tôi ổn. · Tôi tạm ổn.", "im_fine"),
    ("im-cold", "I'm cold.", "Tôi thấy lạnh. (It's cold. = Trời lạnh.)", "im_cold"), ("are-you-ok", "Are you OK?", "Bạn có sao không?", "are_you_ok"),
    ("me-too", "Me too.", "Tôi cũng vậy.", "me_too"), ("lets-eat", "Let's eat.", "Mình đi ăn đi.", "lets_eat"),
]:
    L.card(id, en, vi, a)
L.say("lets_eat", "Let's eat.", "minh")
L.save()
