import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w7-l6", "Ô Emergency contact trên mẫu đơn",
    "Hết bài này, bạn hiểu và điền được phần Emergency contact của một mẫu đơn: tên người cần báo tin, quan hệ với bạn và số điện thoại của họ. Bạn cũng có một cách học từ theo sơ đồ gia đình.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn chọn một người làm emergency contact của mình, rồi ghi tên, quan hệ và số điện thoại của người ấy bằng tiếng Anh vào tấm thẻ thông tin đã làm ở tuần 6. Bạn báo cho người ấy biết.",
    canDo=["Hiểu các ô Emergency contact, Name, Relationship, Phone.", "Điền ô Relationship bằng một từ về gia đình.", "Nói ai là emergency contact của mình."],
)

dlg = L.dialogue("Người cần báo tin", [
    ("staff", "d1", "Who is your emergency contact?", [("Who is", "ai là"), ("your emergency contact?", "người cần báo tin của chị?")], "Khi có việc khẩn cấp thì chúng tôi báo cho ai, thưa chị?"),
    ("lan", "d2", "My husband. His name is Nam Nguyen.", [("My husband.", "chồng tôi."), ("His name", "tên anh ấy"), ("is Nam Nguyen.", "là Nam Nguyễn.")], "Chồng tôi. Anh ấy tên là Nam Nguyễn."),
    ("staff", "d3", "What's his phone number?", [("What's", "là gì"), ("his phone number?", "số điện thoại của anh ấy?")], "Số điện thoại của anh ấy là gì?"),
    ("lan", "d4", "Seven one three, five five five, oh one nine eight.", [("Seven one three,", "bảy một ba,"), ("five five five,", "năm năm năm,"), ("oh one nine eight.", "không một chín tám.")], "713-555-0198."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"

FORM = "EMERGENCY CONTACT|Name: Nam Nguyen|Relationship: Husband|Phone: 713-555-0198"
BLANK = "EMERGENCY CONTACT|Name|Relationship|Phone"
for id, t in [("emergency_contact", "emergency contact"), ("relationship", "relationship"), ("friend", "friend"), ("who_is", "Who is your emergency contact?"),
              ("in_case", "in case of emergency")]:
    L.say(id, t, "lan")
for w in ("husband", "wife", "mother", "father", "son", "daughter", "brother", "sister"):
    L.word(w)

L.part("nghe", "Nghe", [
    text("Một ô mới trên mẫu đơn", "Lan đăng ký ở phòng khám. Sau phần tên và địa chỉ, nhân viên hỏi một câu mới. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Emergency contact là gì",
         "{{emergency_contact|người cần báo tin khi khẩn cấp}} là người mà phòng khám, trường học hay chỗ làm sẽ gọi nếu có chuyện xảy ra với bạn. Bạn đã gặp từ emergency ở bài gọi 911.",
         "Hầu hết mẫu đơn ở Mỹ đều có phần này. Có mẫu ghi {{in_case|khi có việc khẩn cấp}}, viết tắt là ICE, với cùng một nghĩa."),
    text("Ba ô của phần này",
         "Phần này thường có ba ô: [[" + BLANK + "]]",
         "Name là họ tên của người ấy. Phone là số điện thoại của người ấy, không phải số của bạn.",
         "{{relationship|quan hệ}} hỏi người ấy là gì của bạn. Bạn điền một từ về gia đình đã học trong tuần này."),
    text("Điền ô Relationship",
         "Bạn viết người ấy là gì của mình, bằng một từ: {{husband}}, {{wife}}, {{mother}}, {{father}}, {{son}}, {{daughter}}, {{brother}}, {{sister}}.",
         "Nếu người ấy không phải người nhà, bạn viết {{friend|bạn}}.",
         "Đây là phần Lan đã điền: [[" + FORM + "]]"),
    text("Chọn ai",
         "Bạn nên chọn một người ở gần, nghe máy được trong giờ làm việc, và nếu được thì nói được chút tiếng Anh. Bạn cho người ấy biết là mình đã ghi tên họ.",
         "Trường học của con bạn cũng hỏi phần này. Khi đó bạn là emergency contact của con, và ô Relationship ghi Mother hoặc Father."),
    text("Cách học: sơ đồ gia đình",
         "Bạn vẽ một sơ đồ nhỏ về gia đình mình: bố mẹ ở trên, bạn và anh chị em ở giữa, các con ở dưới. Cạnh mỗi người bạn ghi một từ tiếng Anh: mother, brother, son.",
         "Từ gắn với một người thật thì dễ nhớ hơn từ đứng một mình trong danh sách. Mỗi ngày bạn nhìn sơ đồ và nói một câu về một người: This is my mother. Her name is…"),
])

L.say("r1", "My emergency contact is my sister.", "lan")
L.say("r2", "My emergency contact is my son.", "minh")
L.audio["ph1"] = {"text": "832-555-0164", "voice": "af_bella", "spell": ["ˈeɪt θɹˈiː tˈuː,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn sˈɪks fˈɔːɹ."], "gap": 0.45}
L.part("luyen", "Luyện", [
    choose("Ô này hỏi điều gì?", ["Người ấy tên gì", "Người ấy là gì của bạn", "Người ấy ở đâu"], 1, tag="Relationship", explain="Relationship hỏi quan hệ: người ấy là gì của bạn.", review=["w7-l6/relationship"]),
    choose("Emergency contact của bạn là chồng bạn. Bạn viết gì vào ô này?", ["Husband", "Wife", "Nam"], 0, at=1, tag="Relationship", row=True, explain="Bạn viết người ấy là gì của mình: Husband.", review=["w7-l6/relationship", "w7-l1/husband"]),
    choose("Emergency contact của bạn là mẹ bạn. Bạn viết gì vào ô này?", ["Father", "Daughter", "Mother"], 2, tag="Relationship", row=True, explain="Mẹ là Mother.", review=["w7-l2/mother"]),
    choose("Ở phần Emergency contact, ô Phone ghi số của ai?", ["Số của bạn", "Số của người cần báo tin", "Số của phòng khám"], 1, tag=BLANK, explain="Mọi ô trong phần này đều nói về người cần báo tin.", review=["w7-l6/emergency-contact"]),
    choose("Theo mẫu đơn này, Nam là gì của người điền đơn?", ["Chồng", "Anh trai", "Con trai"], 0, tag=FORM, row=True, explain="Ô Relationship ghi Husband.", review=["w7-l1/husband"]),
    choose("Bạn điền đơn nhập học cho con gái, và ghi mình là người cần báo tin. Bạn là bố của bé. Ô Relationship ghi gì?", ["Daughter", "Father", "Husband"], 1, row=True,
           explain="Ô này ghi bạn là gì của người có tên trên đơn. Bạn là bố của bé: Father.", review=["w7-l6/relationship", "w7-l2/father"]),
    choose("Người cần báo tin của bạn là một người bạn. Bạn viết gì vào ô Relationship?", ["Friend", "Family", "Brother"], 0, at=2, row=True, explain="Friend là bạn.", review=["w7-l6/friend"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Người cần báo tin là chị hoặc em gái.", "Người cần báo tin là con trai.", "Người cần báo tin là con gái."], 0, audio="r1",
           explain="My emergency contact is my sister.", review=["w7-l6/emergency-contact", "w7-l2/sister"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Người cần báo tin là chồng.", "Người cần báo tin là con gái.", "Người cần báo tin là con trai."], 2, audio="r2",
           explain="My emergency contact is my son.", review=["w7-l6/emergency-contact", "w7-l1/son"]),
    number("ph1", "832-555-0164", prompt="Nghe số điện thoại của một người cần báo tin rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w6-l4/phone"]),
])

L.say("m_ec", "My emergency contact is my husband.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("who", "Nhân viên hỏi ai là người cần báo tin của bạn. Bạn nói người ấy là gì của mình, rồi nói tên.", "d2", "My [husband / wife / sister…]. [His / Her] name is [tên].", ask="d1",
          focus="Nghe xem bạn dùng his hay her có đúng không.", check=False),
    speak("phone", "Nhân viên hỏi số điện thoại của người ấy. Bạn đọc số thành ba nhóm.", "d4", "[ba số], [ba số], [bốn số].", ask="d3",
          focus="Nghe xem bạn có ngừng giữa các nhóm không.", check=False),
    speak("ec", "Đọc cả câu về người cần báo tin của Lan.", "m_ec", "My emergency contact is my husband.", focus="Nghe xem emergency có nhấn ở âm tiết thứ hai, và contact có đủ âm /kt/ ở cuối không."),
])

L.part("viet", "Viết", [
    dictation("husband", "husband", prompt="Nghe một từ rồi gõ lại.", review=["w7-l1/husband"]),
    dictation("daughter", "daughter", prompt="Nghe một từ rồi gõ lại.", review=["w7-l1/daughter"]),
    dictation("m_ec", "My emergency contact is my husband.", review=["w7-l6/emergency-contact"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ quan hệ của người cần báo tin với bạn, như bạn sẽ viết vào ô Relationship.", "example": "Sister",
     "pattern": "^(husband|wife|mother|father|son|daughter|brother|sister|friend|grandmother|grandfather)$",
     "patternOk": "Đúng rồi. Đó là từ bạn viết vào ô Relationship.", "patternHelp": "Bạn gõ một từ về gia đình đã học trong tuần này, hoặc friend. Ví dụ:"},
])

for id, en, vi, a in [
    ("emergency-contact", "emergency contact", "người cần báo tin khi có việc khẩn cấp", "emergency_contact"),
    ("relationship", "relationship", "quan hệ (người ấy là gì của bạn)", "relationship"),
    ("friend", "friend", "bạn", "friend"),
    ("who-is", "Who is your emergency contact?", "Ai là người cần báo tin của bạn?", "who_is"),
    ("my-ec", "My emergency contact is my husband.", "Người cần báo tin của tôi là chồng tôi.", "m_ec"),
]:
    L.card(id, en, vi, a)
L.save()
