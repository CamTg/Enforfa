import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l6", "Ôn tuần 5 đến 8: nghe và đọc",
    "Bài này không có nội dung mới. Bạn nghe một đoạn hội thoại gom cả bốn tuần vừa qua, rồi làm hai mươi câu ôn. Câu nào sai, thẻ từ liên quan được đưa lên đầu lịch ôn.",
    ["doc", "lan", "staff", "minh", "boss"],
    listenNote="Một đoạn hội thoại ở phòng khám nghe ba lượt, và hai mươi câu ôn",
    realTask="Hôm nay, bạn mở mục thẻ từ và ôn hết các thẻ đang tới hạn. Sau đó bạn chọn một bài trong tuần 5 đến tuần 8 mà bạn thấy khó nhất, và làm lại phần Luyện của bài ấy.",
    canDo=["Theo được một cuộc trao đổi ở quầy tiếp đón: ngày sinh, địa chỉ, người cần báo tin, đường tới phòng khám.", "Biết những điểm nào của tuần 5 đến tuần 8 còn cần ôn."],
)

dlg = L.dialogue("Đăng ký ở quầy tiếp đón", [
    ("staff", "r1", "What's your date of birth?", [("What's", "là gì"), ("your date of birth?", "ngày sinh của chị?")], "Ngày sinh của chị là gì?"),
    ("lan", "r2", "May third, nineteen ninety.", [("May third,", "mùng ba tháng Năm,"), ("nineteen ninety.", "năm 1990.")], "Mùng ba tháng Năm, năm 1990."),
    ("staff", "r3", "And your address?", [("And", "còn"), ("your address?", "địa chỉ của chị?")], "Còn địa chỉ của chị?"),
    ("lan", "r4", "Twenty-five Oak Street, Apartment three.", [("Twenty-five Oak Street,", "số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Số 25 đường Oak, căn hộ số 3."),
    ("staff", "r5", "Who is your emergency contact?", [("Who is", "ai là"), ("your emergency contact?", "người cần báo tin của chị?")], "Ai là người cần báo tin của chị?"),
    ("lan", "r6", "My husband. His name is Nam.", [("My husband.", "chồng tôi."), ("His name", "tên anh ấy"), ("is Nam.", "là Nam.")], "Chồng tôi. Anh ấy tên là Nam."),
    ("staff", "r7", "Thank you. Please go to the second floor. The office is across from the elevator.", [("Thank you.", "cảm ơn chị."), ("Please go", "mời chị lên"), ("to the second floor.", "tầng hai."), ("The office", "phòng khám"), ("is across from", "ở đối diện"), ("the elevator.", "thang máy.")], "Cảm ơn chị. Mời chị lên tầng hai. Phòng khám ở đối diện thang máy."),
    ("lan", "r8", "The second floor, across from the elevator. Thank you.", [("The second floor,", "tầng hai,"), ("across from", "đối diện"), ("the elevator.", "thang máy."), ("Thank you.", "cảm ơn chị.")], "Tầng hai, đối diện thang máy. Cảm ơn chị."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "rise"
L.audio["r5"]["contour"] = "fall"

L.part("nghe", "Nghe", [
    text("Bốn tuần trong một cuộc trao đổi", "Lan đăng ký ở quầy tiếp đón của một phòng khám. Lan dùng lại những gì đã học từ tuần 5 đến tuần 8: ngày sinh, địa chỉ, người cần báo tin, và nghe chỉ đường. Bạn nghe ba lượt như mọi bài.",
         "Có một câu ghép từ những từ bạn đã biết: Please go to the second floor."),
    *dlg,
])

for w in ("fourth", "stop"):
    L.word(w, vary=True)
L.say("q_bday", "When is your birthday?", "minh", contour="fall")
L.say("d_0704", "July fourth.", "minh")
L.say("y_2015", "Twenty fifteen.", "lan", teen=True)
L.say("h_1408", "I live at fourteen oh eight Lake Avenue.", "minh", teen=True)
L.say("q_emerg", "What's your emergency?", "boss", contour="fall")
L.audio["ph"] = {"text": "281-555-0139", "voice": "af_bella", "spell": ["tˈuː ˈeɪt wˈʌn,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn θɹˈiː nˈaɪn."], "gap": 0.45}
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
CARD = "EXP 08/27"
ENVELOPE = "Minh Tran|410 Lake Ave, Unit 2|San Jose, CA 95112"
L.part("on56", "Ôn tuần 5 và 6", [
    text("Mười câu của tuần 5 và tuần 6", "App không chấm điểm phần này. Bạn làm thong thả, và nghe lại bao nhiêu lần cũng được."),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's in March.", "It's at three.", "It's three dollars."], 0, at=1, audio="q_bday", explain="When is your birthday? hỏi sinh nhật của bạn.", review=["w5-l1/when-birthday", "w5-l1/in-may"]),
    choose(WORD, ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain="fourth có âm /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose("Ngày này viết theo kiểu Mỹ. Đó là ngày nào?", ["Mùng 5 tháng Ba", "Mùng 3 tháng Năm"], 0, tag="03/05/2026", row=True, explain="Ở Mỹ, tháng đứng trước: 03 là tháng Ba, 05 là ngày mùng 5.", review=["w5-l6/mmddyyyy", "w5-l6/month-first"]),
    datenum("d_0704", "7/4", prompt="Nghe một ngày rồi gõ lại bằng chữ số, tháng trước, ngày sau.", review=["w5-l3/may-third"]),
    choose("Nghe một năm rồi chọn năm đúng.", ["2005", "2015", "2050"], 1, audio="y_2015", row=True, tags=True, explain="twenty fifteen: 2015.", review=["w5-l4/2015"]),
    choose("Thẻ này hết hạn khi nào?", ["Tháng 8 năm 2027", "Ngày 27 tháng 8", "Ngày 8 tháng 2"], 0, tag=CARD, explain="EXP là ngày hết hạn, ghi tháng rồi tới hai số cuối của năm.", review=["w5-l6/exp"]),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["1408", "1480", "4008"], 0, at=2, audio="h_1408", row=True, tags=True, explain="fourteen oh eight: 14 rồi 08.", review=["w6-l1/1408"]),
    choose(WORD, ["top", "stop"], 1, audio="stop", row=True, vary=True, explain="stop có tiếng xì của /s/ ở đầu.", review=["w6-l2/stop"]),
    choose("Trên phong bì này, CA là gì?", ["Thành phố", "Bang", "Tên đường"], 1, tag=ENVELOPE, row=True, explain="CA là chữ viết tắt của bang California.", review=["w6-l2/state", "w6-l3/city"]),
    choose("Nghe câu hỏi của tổng đài 911 rồi chọn câu đáp hợp với câu ấy.", ["I need an ambulance.", "It's on the left.", "Yes, I do."], 0, at=1, audio="q_emerg", explain="What's your emergency? hỏi bạn gặp việc gì.", review=["w6-l5/q-what", "w6-l5/ambulance"]),
])

for w in ("they", "light"):
    L.word(w, vary=True)
L.say("s_shes", "She's twelve.", "lan")
L.say("q_kids", "Do you have children?", "minh", contour="rise")
L.say("s_right", "It's over there, on the right.", "boss")
L.say("s_third", "It's on the third floor, next to the stairs.", "minh")
L.say("q_where", "Where is the exit?", "lan", contour="fall")
FORM = "EMERGENCY CONTACT|Name: Hoa Tran|Relationship: Wife|Phone: 408-555-0133"
DIR = "DIRECTORY|1  Front Desk · Pharmacy|2  Dr. Lee · Dr. Tran|3  Lab · Office"
L.part("on78", "Ôn tuần 7 và 8", [
    text("Mười câu của tuần 7 và tuần 8", "Phần này ôn gia đình, biển chỉ dẫn và câu chỉ đường."),
    choose("Chọn his hay her: This is my son. ___ name is Huy.", ["His", "Her"], 0, row=True, explain="Con trai là nam, nên dùng His.", review=["w7-l1/his-name"]),
    choose(WORD, ["day", "they"], 1, audio="they", row=True, vary=True, explain="they bắt đầu bằng /ð/.", review=["w7-l2/they"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Một bé gái mười hai tuổi", "Một bé trai mười hai tuổi", "Một bé gái hai mươi tuổi"], 0, audio="s_shes", explain="She's twelve.", review=["w7-l3/shes"]),
    choose(WORD, ["light", "night"], 0, audio="light", row=True, vary=True, explain="light bắt đầu bằng /l/.", review=["w7-l4/light"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["No, I'm not.", "No, I don't.", "No, it isn't."], 1, audio="q_kids", row=True, explain="Câu hỏi mở bằng Do, nên câu đáp dùng don't.", review=["w7-l5/yes-i-do"]),
    choose("Theo mẫu đơn này, Hoa là gì của người điền đơn?", ["Chị gái", "Mẹ", "Vợ"], 2, tag=FORM, row=True, explain="Ô Relationship ghi Wife.", review=["w7-l6/relationship", "w7-l1/wife"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Đằng kia, bên trái", "Đằng kia, bên phải", "Ngay đây, bên phải"], 1, audio="s_right", explain="It's over there, on the right.", review=["w8-l1/on-right", "w8-l1/over-there"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Tầng ba, cạnh cầu thang bộ", "Tầng ba, đối diện cầu thang bộ", "Tầng hai, cạnh cầu thang bộ"], 0, at=2, audio="s_third", explain="It's on the third floor, next to the stairs.", review=["w8-l3/next-to", "w8-l3/second-floor"]),
    choose("Cửa có biển này. Bạn làm gì?", ["Đẩy cửa", "Kéo cửa", "Không vào"], 0, tag="PUSH", row=True, explain="PUSH là đẩy.", review=["w8-l5/push"]),
    choose("Bạn nhìn bảng rồi trả lời. Phòng xét nghiệm (Lab) ở tầng mấy?", ["Tầng một", "Tầng hai", "Tầng ba"], 2, tag=DIR, row=True, explain="Lab nằm ở dòng số 3.", review=["w8-l5/directory"]),
])

L.part("viet", "Viết", [
    number("ph", "281-555-0139", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w6-l4/phone"]),
    dictation("r5", "Who is your emergency contact?", review=["w7-l6/who-is"]),
    dictation("q_where", "Where is the exit?", review=["w8-l1/where-is"]),
    {"type": "cloze", "id": "desk", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w5-l5/q-dob", "w8-l3/across-from"], "lines": [
        {"speaker": "staff", "audio": "r1", "text": "What's your [[1:date]] of [[2:birth]]?"},
        {"speaker": "lan", "audio": "r2", "text": "May [[1:third]], nineteen [[2:ninety]]."},
        {"speaker": "staff", "audio": "r3", "text": "And your [[1:address]]?"},
        {"speaker": "lan", "audio": "r4", "text": "Twenty-five Oak [[1:Street]], [[2:Apartment]] three."},
        {"speaker": "staff", "audio": "r5", "text": "Who is your [[2:emergency]] [[1:contact]]?"},
        {"speaker": "lan", "audio": "r6", "text": "My [[1:husband]]. [[2:His]] name is Nam."},
        {"speaker": "staff", "audio": "r7", "text": "Thank you. Please go to the [[1:second]] floor. The office is [[2:across]] from the elevator."},
        {"speaker": "lan", "audio": "r8", "text": "The second [[1:floor]], across from the [[2:elevator]]. Thank you."},
    ]},
])

L.card("please-go", "Please go to the second floor.", "Mời bạn lên tầng hai.", "r7x")
L.say("r7x", "Please go to the second floor.", "staff")
L.save()
