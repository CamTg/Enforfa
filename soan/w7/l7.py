import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l7", "Ôn tuần và thử ngoài đời",
    "Bài này không thêm khuôn câu mới. Bạn ôn cả tuần qua một đoạn hội thoại về gia đình Minh, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "minh", "staff"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn cho một người nói tiếng Anh xem một tấm ảnh gia đình và giới thiệu ít nhất hai người trong ảnh: This is my… His name is… hoặc Her name is… Nếu chưa gặp được ai, bạn thu âm lời giới thiệu ấy và gửi cho một người thân.",
    canDo=["Giới thiệu người trong gia đình và nói tên, tuổi của họ.", "Hỏi và đáp về con cái, anh chị em.", "Biết những phần nào của tuần 7 còn cần ôn."],
)

dlg = L.dialogue("Tấm ảnh của Minh", [
    ("lan", "r1", "Who's this?", [("Who's", "ai"), ("this?", "đây?")], "Đây là ai?"),
    ("minh", "r2", "This is my wife, and this is my son.", [("This is", "đây là"), ("my wife,", "vợ tôi,"), ("and this is", "còn đây là"), ("my son.", "con trai tôi.")], "Đây là vợ tôi, còn đây là con trai tôi."),
    ("lan", "r3", "How old is he?", [("How old", "bao nhiêu tuổi"), ("is he?", "thằng bé?")], "Thằng bé mấy tuổi?"),
    ("minh", "r4", "He's four.", [("He's", "thằng bé"), ("four.", "bốn tuổi.")], "Thằng bé bốn tuổi."),
    ("lan", "r5", "Do you have brothers and sisters?", [("Do you have", "bạn có"), ("brothers", "anh em trai"), ("and sisters?", "và chị em gái không?")], "Bạn có anh chị em không?"),
    ("minh", "r6", "Yes, I do. I have two sisters.", [("Yes, I do.", "có."), ("I have", "tôi có"), ("two sisters.", "hai chị em gái.")], "Có. Tôi có hai chị em gái."),
    ("lan", "r7", "Are they in Vietnam?", [("Are they", "họ có"), ("in Vietnam?", "ở Việt Nam không?")], "Họ ở Việt Nam à?"),
    ("minh", "r8", "No. They're in Houston with my parents.", [("No.", "không."), ("They're", "họ"), ("in Houston", "ở Houston"), ("with my parents.", "với bố mẹ tôi.")], "Không. Họ ở Houston với bố mẹ tôi."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "fall"
L.audio["r5"]["contour"] = "rise"
L.audio["r7"]["contour"] = "rise"

L.part("nghe", "Nghe", [
    text("Tới lượt Minh", "Bài này ôn lại cả tuần qua một đoạn hội thoại. Lần này Minh cho Lan xem ảnh gia đình mình. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

for w in ("day", "they", "ice", "eyes", "light", "night", "mother", "father", "brother", "daughter", "parents"):
    L.word(w, vary=w in ("day", "they", "ice", "eyes", "light", "night"))
L.say("h1", "She's nine.", "lan")
L.say("h2", "I have three brothers.", "minh")
L.say("q_ec", "Who is your emergency contact?", "staff", contour="fall")
L.say("q_kids", "Do you have children?", "lan", contour="rise")
L.say("q_old", "How old is your daughter?", "minh", contour="fall")
FORM = "EMERGENCY CONTACT|Name: Mai Nguyen|Relationship: Daughter|Phone: 713-555-0127"
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["con trai", "con gái", "chị em gái"], 1, audio="daughter", row=True, explain="daughter là con gái.", review=["w7-l1/daughter"]),
    choose("Chọn his hay her: This is my wife. ___ name is Lan.", ["His", "Her"], 1, row=True, explain="Vợ là nữ, nên dùng Her.", review=["w7-l1/her-name"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["day", "they"], 1, audio="they", row=True, vary=True, explain="they bắt đầu bằng /ð/.", review=["w7-l2/they"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["ice", "eyes"], 0, audio="ice", row=True, vary=True, explain="ice kết thúc bằng /s/.", review=["w7-l4/eyes"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["light", "night"], 1, audio="night", row=True, vary=True, explain="night bắt đầu bằng /n/.", review=["w7-l4/light"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Một bé trai chín tuổi", "Một bé gái chín tuổi", "Một bé gái mười chín tuổi"], 1, audio="h1", explain="She's nine.", review=["w7-l3/shes"]),
    choose("Chọn từ đúng: This is my mother, and this is my father. ___ in Vietnam.", ["He's", "We're", "They're"], 2, row=True, explain="Hai người thì dùng They're.", review=["w7-l3/theyre"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["Yes, I do. I have one son.", "Yes, I am.", "He's my son."], 0, audio="q_kids", explain="Do you have children? đáp bằng Yes, I do. hoặc No, I don't.", review=["w7-l5/do-you-have", "w7-l5/yes-i-do"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Ba chị em gái", "Hai anh em trai", "Ba anh em trai"], 2, audio="h2", row=True, explain="I have three brothers.", review=["w7-l5/i-have-one", "w7-l2/brother"]),
    choose("Theo mẫu đơn này, Mai là gì của người điền đơn?", ["Con gái", "Mẹ", "Chị gái"], 0, at=1, tag=FORM, row=True, explain="Ô Relationship ghi Daughter.", review=["w7-l6/relationship"]),
])

L.say("m_wife", "This is my wife, and this is my son.", "minh")
L.say("m_ten", "She's ten.", "lan")
L.say("m_kids", "Yes, I do. I have two children.", "lan")
L.say("m_ec", "My husband. His name is Nam Nguyen.", "lan")
L.say("q_live", "Do they live with you?", "minh", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Ở hai câu đầu, bạn nói về gia đình thật của mình. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("intro", "Giới thiệu hai người trong gia đình bạn, như khi chỉ vào một tấm ảnh.", "m_wife", "This is my […], and this is my […].", ask="r1",
          focus="Nghe xem this có âm /ð/ ở đầu, và is có âm /z/ ở cuối không.", check=False),
    speak("have", "Nói bạn có mấy con hoặc mấy anh chị em.", "r6", "I have [số] […].", focus="Nghe xem bạn có đọc chữ s ở cuối khi có từ hai người trở lên không.", check=False),
    quick("lan", ["Bây giờ bạn tập đáp ngay, trong vai Lan: hai con, con gái mười tuổi, người cần báo tin là chồng, tên Nam Nguyễn.",
                  "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_kids", "m_kids", "Yes, I do. I have two children.", ["w7-l5/i-have-two"]),
        ("q_old", "m_ten", "She's ten.", ["w7-l3/shes"]),
        ("q_ec", "m_ec", "My husband. His name is Nam Nguyen.", ["w7-l6/who-is"]),
        ("q_live", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Họ có sống cùng bạn không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với đầu tuần", "first": "w7-l1/one", "latest": "w7-l7/intro", "firstLabel": "Bản thu ở bài 1: This is my…", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu lời giới thiệu ở bài 1, rồi nghe bản vừa thu. Để ý xem hôm nay âm /ð/ ở đầu this và âm /z/ ở cuối is, his có rõ hơn không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "photo", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w7-l1/whos-this", "w7-l5/do-you-have"], "lines": [
        {"speaker": "lan", "audio": "r1", "text": "[[1:Who's]] this?"},
        {"speaker": "minh", "audio": "r2", "text": "This is my [[1:wife]], and this is my [[2:son]]."},
        {"speaker": "lan", "audio": "r3", "text": "How [[1:old]] is [[2:he]]?"},
        {"speaker": "minh", "audio": "r4", "text": "[[2:He's]] [[1:four]]."},
        {"speaker": "lan", "audio": "r5", "text": "Do you [[2:have]] brothers and [[1:sisters]]?"},
        {"speaker": "minh", "audio": "r6", "text": "Yes, I [[2:do]]. I have [[1:two]] sisters."},
        {"speaker": "lan", "audio": "r7", "text": "Are [[1:they]] in Vietnam?"},
        {"speaker": "minh", "audio": "r8", "text": "No. [[2:They're]] in Houston with my [[1:parents]]."},
    ]},
])

V12 = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-12-meet-my-family/3301733.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week7", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi giới thiệu được người trong gia đình bằng This is my…", "Tôi dùng đúng his và her, he's và she's.",
               "Tôi hỏi và đáp được tuổi của trẻ em.", "Tôi nói được mình có mấy con, mấy anh chị em.",
               "Tôi điền được phần Emergency contact của một mẫu đơn.", "Tôi đọc mother, father, brother với âm /ð/ ở giữa."]},
    {"type": "goal", "key": "w7", "week": 7, "showGoal": "w6", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Tuần sau học cách hỏi đường trong một toà nhà: nhà vệ sinh, thang máy, lối ra ở đâu."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: hỏi được nhà vệ sinh ở đâu trong siêu thị; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem một bài của VOA Learning English có cùng chủ đề gia đình: "
         "[Lesson 12: Meet My Family](" + V12 + ")",
         "Bài ấy có nhiều từ về họ hàng hơn tuần này. Bạn nghe để nhận ra những từ đã học, không cần hiểu hết. Liên kết mở trang của VOA và cần có mạng."),
])

L.card("how-old-he", "How old is he?", "Thằng bé (anh ấy) mấy tuổi?", "r3")
L.card("with-my-parents", "They're in Houston with my parents.", "Họ ở Houston với bố mẹ tôi.", "r8")
L.save()
