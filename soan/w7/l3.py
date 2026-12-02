import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l3", "He's six. She's ten.",
    "Hết bài này, bạn nói về người khác với He's…, She's…, They're…, nói về cả nhà với We're…, và hỏi đáp được tuổi của trẻ em với How old is…?",
    ["lan", "minh"],
    realTask="Hôm nay, bạn nói tuổi của từng đứa trẻ trong nhà hoặc trong họ hàng bằng tiếng Anh, thành tiếng: My son is… He's… Nếu có người hỏi How old is your son? hay How old is your daughter?, bạn đáp bằng một câu ngắn.",
    canDo=["Nói về một người nam với He's… và một người nữ với She's…", "Nói về nhiều người với They're… và về cả nhà với We're…", "Hỏi và đáp tuổi của trẻ em."],
)

dlg = L.dialogue("Hai đứa trẻ", [
    ("minh", "d1", "How old is your son?", [("How old", "bao nhiêu tuổi"), ("is your son?", "con trai bạn?")], "Con trai bạn mấy tuổi?"),
    ("lan", "d2", "He's six.", [("He's", "thằng bé"), ("six.", "sáu tuổi.")], "Thằng bé sáu tuổi."),
    ("minh", "d3", "And your daughter?", [("And", "còn"), ("your daughter?", "con gái bạn?")], "Còn con gái bạn?"),
    ("lan", "d4", "She's ten. They're at school now.", [("She's ten.", "con bé mười tuổi."), ("They're", "chúng nó"), ("at school", "ở trường"), ("now.", "bây giờ.")], "Con bé mười tuổi. Giờ này chúng nó đang ở trường."),
    ("minh", "d5", "Are they from Vietnam?", [("Are they", "chúng có phải"), ("from Vietnam?", "từ Việt Nam không?")], "Hai cháu từ Việt Nam sang à?"),
    ("lan", "d6", "Yes. We're from Vietnam.", [("Yes.", "ừ."), ("We're", "chúng tôi"), ("from Vietnam.", "từ Việt Nam.")], "Ừ. Cả nhà tôi từ Việt Nam sang."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"
L.audio["d5"]["contour"] = "rise"

L.say("hes", "He's six.", "lan")
L.say("shes", "She's ten.", "lan")
L.say("theyre", "They're at school.", "lan")
L.say("were", "We're from Vietnam.", "lan")
L.say("how_old_son", "How old is your son?", "minh", contour="fall")
L.say("how_old_daughter", "How old is your daughter?", "minh", contour="fall")
L.say("years_old", "He's six years old.", "lan")
for w in ("he", "she", "we", "they"):
    L.word(w)
L.say("my_husband_is", "My husband is from Vietnam.", "lan")
L.say("hes_from", "He's from Vietnam.", "lan")

L.part("nghe", "Nghe", [
    text("Minh hỏi về hai đứa trẻ", "Minh vẫn đang xem ảnh và hỏi tuổi hai con của Lan. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("he, she, we, they",
         "Ở tuần 1 bạn đã dùng I'm để nói về mình và You're để nói về người đối diện. Bài này thêm bốn từ: {{he|anh ấy, ông ấy, thằng bé}}, {{she|cô ấy, bà ấy, con bé}}, {{we|chúng tôi, chúng ta}}, {{they|họ, chúng nó}}.",
         "Tiếng Việt đổi cách gọi theo tuổi và quan hệ. Tiếng Anh chỉ hỏi một điều: người ấy là nam thì he, là nữ thì she."),
    text("He's, She's, We're, They're",
         "Trong lời nói, bốn từ ấy dính liền với is hoặc are: {{hes|Thằng bé sáu tuổi.}} {{shes|Con bé mười tuổi.}} {{were|Chúng tôi từ Việt Nam sang.}} {{theyre|Chúng nó đang ở trường.}}",
         "He's là he is, She's là she is. We're là we are, They're là they are. Một người thì is, từ hai người trở lên thì are.",
         "Khi đã nhắc tới một người, câu sau bạn dùng he hoặc she để khỏi lặp lại: {{my_husband_is|Chồng tôi từ Việt Nam sang.}} {{hes_from|Anh ấy từ Việt Nam sang.}}"),
    text("Hỏi tuổi",
         "{{how_old_son|Con trai bạn mấy tuổi?}} {{how_old_daughter|Con gái bạn mấy tuổi?}} Câu đáp ngắn nhất là He's hoặc She's cộng với một số.",
         "Câu đầy đủ có thêm years old: {{years_old|Thằng bé sáu tuổi.}} Cả hai cách đều đúng.",
         "Tiếng Việt nói \"sáu tuổi\" không cần động từ. Tiếng Anh luôn cần is: He's six."),
    text("Hỏi tuổi ai thì được",
         "Ở Mỹ, hỏi tuổi trẻ em là chuyện bình thường và thân thiện. Hỏi tuổi một người lớn mới quen thì thường bị coi là thiếu tế nhị, nên bạn tránh hỏi How old are you? với người lớn.",
         "Ở phòng khám hay văn phòng, người ta hỏi ngày sinh của bạn bằng câu What's your date of birth? mà bạn đã học ở tuần 5."),
])

L.say("q_he", "Is he your son?", "minh", contour="rise")
L.say("a1", "She's eight.", "lan")
L.say("a2", "He's thirteen.", "minh", teen=True)
L.say("a3", "They're from Vietnam.", "minh")
L.part("luyen", "Luyện", [
    choose("Chọn từ đúng: This is my daughter. ___ ten.", ["He's", "She's", "They're"], 1, row=True, explain="Con gái là nữ, một người: She's.", review=["w7-l3/shes"]),
    choose("Chọn từ đúng: This is my husband. ___ from Vietnam.", ["He's", "She's", "We're"], 0, row=True, explain="Chồng là nam, một người: He's.", review=["w7-l3/hes"]),
    choose("Chọn từ đúng: This is my son, and this is my daughter. ___ at school.", ["He's", "She's", "They're"], 2, row=True, explain="Hai người thì dùng They're.", review=["w7-l3/theyre"]),
    choose("Bạn nói về cả nhà mình. Chọn từ đúng: ___ from Vietnam.", ["They're", "We're", "He's"], 1, row=True, explain="Có cả bạn trong đó thì dùng We're.", review=["w7-l3/were"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Con trai, 8 tuổi", "Con gái, 8 tuổi", "Con gái, 18 tuổi"], 1, audio="a1", explain="She's eight: một người nữ, tám tuổi.", review=["w7-l3/shes"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Con trai, 13 tuổi", "Con trai, 30 tuổi", "Con gái, 13 tuổi"], 0, audio="a2", explain="He's thirteen: một người nam, mười ba tuổi.", review=["w7-l3/hes", "w3-l2/13-30"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["She's ten.", "He's six.", "I'm fine."], 1, audio="how_old_son", explain="Câu hỏi về con trai, nên câu đáp bắt đầu bằng He's.", review=["w7-l3/how-old"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["She's ten.", "He's six.", "It's ten o'clock."], 0, audio="how_old_daughter", explain="Câu hỏi về con gái, nên câu đáp bắt đầu bằng She's.", review=["w7-l3/how-old"]),
    choose("Bạn mới quen một người hàng xóm lớn tuổi. Câu nào nên tránh?", ["How are you?", "How old are you?", "Where are you from?"], 1,
           explain="Hỏi tuổi người lớn mới quen thường bị coi là thiếu tế nhị.", review=["w7-l3/how-old"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Con trai bạn mấy tuổi?\"", ["your", "old", "son", "How", "is"], ["How", "old", "is", "your", "son"], "how_old_son", "Con trai bạn mấy tuổi?", review=["w7-l3/how-old"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nói về người thật trong gia đình mình. Nếu nhà chưa có trẻ em, bạn nói về một đứa cháu hoặc đọc theo mẫu."),
    speak("he", "Nói tuổi của một bé trai hoặc một người nam trong nhà.", "hes", "He's [số tuổi].", ask="how_old_son", focus="Nghe xem cuối he's có âm /z/ không.", check=False),
    speak("she", "Nói tuổi của một bé gái hoặc một người nữ trong nhà.", "shes", "She's [số tuổi].", ask="how_old_daughter", focus="Nghe xem đầu she's là /ʃ/, khác với /s/ không.", check=False),
    speak("we", "Nói cả nhà bạn từ đâu tới.", "were", "We're from Vietnam.", focus="Nghe xem đầu Vietnam có âm /v/ không."),
    speak("ask", "Hỏi tuổi con gái của một người bạn.", "how_old_daughter", "How old is your daughter?", focus="Nghe xem giọng bạn có đi xuống ở cuối câu không."),
    quick("ages", ["Bây giờ bạn tập đáp ngay, trong vai Lan: con trai sáu tuổi, con gái mười tuổi, cả nhà từ Việt Nam sang."], [
        ("how_old_son", "hes", "He's six.", ["w7-l3/hes"]),
        ("how_old_daughter", "shes", "She's ten.", ["w7-l3/shes"]),
        ("d5", "d6", "Yes. We're from Vietnam.", ["w7-l3/were"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("hes", "He's six.", review=["w7-l3/hes"]),
    dictation("shes", "She's ten.", review=["w7-l3/shes"]),
    dictation("how_old_son", "How old is your son?", review=["w7-l3/how-old"]),
    dictation("were", "We're from Vietnam.", review=["w7-l3/were"]),
])

for id, en, vi, a in [
    ("hes", "He's six.", "Thằng bé sáu tuổi. (He's = he is)", "hes"), ("shes", "She's ten.", "Con bé mười tuổi. (She's = she is)", "shes"),
    ("were", "We're from Vietnam.", "Chúng tôi từ Việt Nam sang. (We're = we are)", "were"), ("theyre", "They're at school.", "Chúng nó đang ở trường. (They're = they are)", "theyre"),
    ("how-old", "How old is your son?", "Con trai bạn mấy tuổi?", "how_old_son"), ("years-old", "He's six years old.", "Thằng bé sáu tuổi.", "years_old"),
]:
    L.card(id, en, vi, a)
L.save()
