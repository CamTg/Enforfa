import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l3", "Ôn tuần 5 đến 8",
    "Bài này ôn bốn tuần giữa chặng: ngày tháng và ngày sinh, địa chỉ, gọi 911, gia đình, và hỏi đường trong toà nhà.",
    ["doc", "lan", "staff", "minh", "dispatcher"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và mười hai câu ôn",
    realTask="Hôm nay, bạn nói to, không nhìn giấy: ngày sinh của mình, trọn địa chỉ của mình, và tên một người cần báo tin cùng quan hệ của người ấy với bạn. Rồi bạn nhắc lại ba điều cần nói khi gọi 911.",
    canDo=["Theo được một cuộc trao đổi ở văn phòng trường: tên và tuổi của con, ngày sinh, địa chỉ, đường tới phòng.", "Biết những điểm nào của tuần 5 đến tuần 8 còn cần ôn."],
)

dlg = L.dialogue("Đăng ký cho con ở văn phòng trường", [
    ("lan", "r1", "Hello. This is my son. His name is Huy.", [("Hello.", "chào chị."), ("This is", "đây là"), ("my son.", "con trai tôi."), ("His name", "tên cháu"), ("is Huy.", "là Huy.")], "Chào chị. Đây là con trai tôi. Cháu tên là Huy."),
    ("staff", "r2", "Hi, Huy. How old is he?", [("Hi, Huy.", "chào Huy."), ("How old", "bao nhiêu tuổi"), ("is he?", "cháu?")], "Chào Huy. Cháu mấy tuổi rồi chị?"),
    ("lan", "r3", "He's six.", [("He's", "cháu"), ("six.", "sáu tuổi.")], "Cháu sáu tuổi."),
    ("staff", "r4", "What's his date of birth?", [("What's", "là gì"), ("his date of birth?", "ngày sinh của cháu?")], "Ngày sinh của cháu là gì?"),
    ("lan", "r5", "May twelfth, twenty twenty.", [("May twelfth,", "ngày 12 tháng Năm,"), ("twenty twenty.", "năm 2020.")], "Ngày 12 tháng Năm, năm 2020."),
    ("staff", "r6", "And your address?", [("And", "còn"), ("your address?", "địa chỉ của chị?")], "Còn địa chỉ của chị?"),
    ("lan", "r7", "Twenty-five Oak Street, Apartment three.", [("Twenty-five Oak Street,", "số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Số 25 đường Oak, căn hộ số 3."),
    ("staff", "r8", "Thank you. His class is on the second floor, next to the stairs.", [("Thank you.", "cảm ơn chị."), ("His class", "lớp của cháu"), ("is on the second floor,", "ở tầng hai,"), ("next to the stairs.", "cạnh cầu thang bộ.")], "Cảm ơn chị. Lớp của cháu ở tầng hai, cạnh cầu thang bộ."),
])
L.audio["r2"]["contour"] = "fall"
L.audio["r4"]["contour"] = "fall"
L.audio["r6"]["contour"] = "rise"

L.part("nghe", "Nghe", [
    text("Bốn tuần giữa chặng trong một cuộc trao đổi", "Lan đưa con trai tới văn phòng trường để đăng ký học. Mọi câu trong đoạn này đều thuộc tuần 5 đến tuần 8. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

L.say("d_0922", "September twenty-second.", "minh")
L.say("y_1985", "Nineteen eighty-five.", "lan")
L.say("h_addr", "I live at three ten Pine Street.", "minh")
L.say("q_911", "What's the address of your emergency?", "dispatcher", contour="fall")
L.say("s_they", "They're in Vietnam.", "lan")
L.say("s_have", "I have one sister and two brothers.", "minh")
L.say("s_across", "It's across from the pharmacy.", "staff")
L.say("s_left", "It's on the first floor, on the left.", "minh")
ENVELOPE = "Mai Tran|1602 Lake Rd, Apt 4|Dallas, TX 75201"
FORM = "EMERGENCY CONTACT|Name: Huy Tran|Relationship: Brother|Phone: 214-555-0150"
L.part("onlai", "Ôn lại", [
    text("Mười hai câu của tuần 5 đến tuần 8", "App không chấm điểm phần này. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn."),
    datenum("d_0922", "9/22", prompt="Nghe một ngày rồi gõ lại bằng chữ số, tháng trước, ngày sau.", review=["w5-l3/may-third", "w5-l1/9"]),
    choose("Nghe một năm rồi chọn năm đúng.", ["1958", "1985", "1995"], 1, audio="y_1985", row=True, tags=True, explain="nineteen eighty-five: 19 rồi 85.", review=["w5-l4/1990"]),
    choose("Ngày này viết theo kiểu Mỹ. Đó là ngày nào?", ["Ngày 4 tháng 7", "Ngày 7 tháng 4"], 0, tag="07/04/2026", row=True, explain="Tháng đứng trước: 07 là tháng Bảy, 04 là ngày mùng 4.", review=["w5-l6/mmddyyyy"]),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["310", "313", "330"], 0, audio="h_addr", row=True, tags=True, explain="three ten: 310.", review=["w6-l1/125"]),
    choose("Trên phong bì này, phần nào là ZIP code?", ["1602", "TX", "75201"], 2, tag=ENVELOPE, row=True, explain="ZIP code là năm chữ số ở cuối dòng ba.", review=["w6-l3/zip-code"]),
    choose("Nghe câu hỏi của tổng đài 911. Bạn cần nói gì?", ["Tên của bạn", "Địa chỉ nơi xảy ra việc", "Ngày sinh của bạn"], 1, audio="q_911", explain="What's the address of your emergency? hỏi địa chỉ nơi cần giúp.", review=["w6-l5/q-addr"]),
    choose("Bạn gọi 911 và cần thông dịch viên. Bạn nói gì?", ["Vietnamese, please.", "Excuse me.", "I'm from Vietnam."], 0, at=1, explain="Bạn nói tên ngôn ngữ của mình bằng tiếng Anh.", review=["w6-l5/vietnamese"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Một người ở Việt Nam.", "Nhiều người ở Việt Nam.", "Người nói ở Việt Nam."], 1, audio="s_they", explain="They're dùng cho hai người trở lên.", review=["w7-l3/theyre"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Một chị em gái, hai anh em trai", "Hai chị em gái, một anh em trai", "Một chị em gái, một anh em trai"], 0, audio="s_have", explain="I have one sister and two brothers.", review=["w7-l5/i-have-one", "w7-l2/sister"]),
    choose("Theo mẫu đơn này, Huy là gì của người điền đơn?", ["Con trai", "Anh hoặc em trai", "Chồng"], 1, tag=FORM, row=True, explain="Ô Relationship ghi Brother.", review=["w7-l6/relationship", "w7-l2/brother"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Cạnh nhà thuốc", "Đối diện nhà thuốc", "Trong nhà thuốc"], 1, audio="s_across", row=True, explain="across from: đối diện.", review=["w8-l3/across-from"]),
    choose("Thang máy có biển này. Bạn làm gì?", ["Đi thang máy", "Đi cầu thang bộ", "Kéo cửa"], 1, tag="OUT OF ORDER", row=True, explain="OUT OF ORDER: đang hỏng.", review=["w8-l5/out-of-order"]),
])

L.say("q_dob", "What's your date of birth?", "staff", contour="fall")
L.say("a_dob", "May third, nineteen ninety.", "lan")
L.say("q_addr", "What's your address?", "staff", contour="fall")
L.say("q_old", "How old is your son?", "staff", contour="fall")
L.say("m_ask", "Excuse me. Where is the office?", "lan", contour="fall")
L.say("m_family", "This is my son. His name is Huy. He's six.", "lan")
L.say("m_repeat", "The second floor, next to the stairs. Thank you.", "lan")
L.part("noi", "Nói", [
    text(None, "Ở ba câu đầu, bạn nói với thông tin thật của mình. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("dob", "Nói ngày sinh của bạn: tháng, ngày, năm.", "a_dob", "[tháng] [ngày], [năm sinh của bạn]", ask="q_dob", focus="Nghe xem số thứ tự của ngày có âm cuối không.", check=False),
    speak("addr", "Nói trọn địa chỉ của bạn, ngừng sau mỗi phần.", "r7", "[số nhà] [tên đường], [số căn hộ]. [thành phố], [bang], [ZIP code].", ask="q_addr", focus="Nghe xem một người đang ghi theo có kịp không.", check=False),
    speak("family", "Giới thiệu một người trong gia đình bạn bằng ba câu: là ai, tên gì, bao nhiêu tuổi.", "m_family", "This is my […]. [His / Her] name is […]. [He's / She's] […].", focus="Nghe xem his với he's, her với she's có khớp nhau không.", check=False),
    quick("school", ["Bây giờ bạn tập đáp ngay, trong vai Lan ở văn phòng trường. Ở câu cuối, bạn nhắc lại câu chỉ đường rồi cảm ơn."], [
        ("q_old", "r3", "He's six.", ["w7-l3/hes"]),
        ("r4", "r5", "May twelfth, twenty twenty.", ["w5-l5/a-dob"]),
        ("r6", "r7", "Twenty-five Oak Street, Apartment three.", ["w6-l1/q-address"]),
        ("r8", "m_repeat", "The second floor, next to the stairs. Thank you.", ["w8-l3/next-to"]),
    ], seconds=5),
])

L.part("viet", "Viết", [
    datenum("r5", "05/12/2020", prompt="Nghe ngày sinh của Huy rồi gõ lại theo kiểu MM/DD/YYYY.", note="Bạn gõ 5/12/2020 hay 05/12/2020 đều được.", review=["w5-l6/mmddyyyy"]),
    dictation("r3", "He's six.", review=["w7-l3/hes"]),
    dictation("m_ask", "Excuse me. Where is the office?", review=["w8-l1/where-is"]),
])

L.card("his-class", "His class is on the second floor.", "Lớp của cháu ở tầng hai.", "r8x")
L.say("r8x", "His class is on the second floor.", "staff")
L.save()
