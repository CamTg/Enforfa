import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l6", "Điền trọn một mẫu đăng ký",
    "Hết bài này, bạn điền được một mẫu đăng ký đầy đủ: họ tên, ngày sinh, địa chỉ, số điện thoại, nghề nghiệp, nơi làm việc, người cần báo tin, chữ ký và ngày ký. Bạn cũng có một tờ mẫu đã điền sẵn để chép lại khi cần.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn lấy một tờ giấy và tự kẻ lại mẫu đăng ký trong bài, rồi điền thông tin thật của mình bằng chữ in hoa. Bạn giữ tờ ấy trong ví hoặc chụp ảnh lại, để lần sau gặp mẫu đơn thật thì chép theo.",
    canDo=["Hiểu các ô Occupation, Employer, Signature, Date.", "Phân biệt Print name và Signature.", "Điền trọn một mẫu đăng ký bằng thông tin của mình."],
)

dlg = L.dialogue("Ở quầy đăng ký lớp học", [
    ("staff", "d1", "Please fill out this form.", [("Please fill out", "chị điền giúp"), ("this form.", "mẫu đơn này.")], "Chị điền mẫu đơn này giúp tôi."),
    ("lan", "d2", "OK. Excuse me. What does occupation mean?", [("OK.", "vâng."), ("Excuse me.", "xin lỗi chị."), ("What does", "nghĩa là gì"), ("occupation", "\"occupation\""), ("mean?", "vậy?")], "Vâng. Xin lỗi chị. \"Occupation\" nghĩa là gì ạ?"),
    ("staff", "d3", "Your job. What do you do?", [("Your job.", "nghề của chị."), ("What do you do?", "chị làm nghề gì?")], "Là nghề của chị. Chị làm nghề gì?"),
    ("lan", "d4", "Oh, I'm a cook. Thank you.", [("Oh,", "à,"), ("I'm a cook.", "tôi là đầu bếp."), ("Thank you.", "cảm ơn chị.")], "À, tôi là đầu bếp. Cảm ơn chị."),
    ("staff", "d5", "Please sign here, and write today's date.", [("Please sign", "chị ký"), ("here,", "vào đây,"), ("and write", "và ghi"), ("today's date.", "ngày hôm nay.")], "Chị ký vào đây và ghi ngày hôm nay."),
])
L.audio["d2"]["contour"] = "fall"

BLANK = "REGISTRATION FORM|First name · Last name|Date of birth (MM/DD/YYYY)|Street address · Apt|City · State · ZIP code|Phone|Occupation · Employer|Emergency contact · Relationship · Phone|Signature · Date"
FILLED = "REGISTRATION FORM|First name: LAN · Last name: NGUYEN|Date of birth: 05/03/1990|Street address: 25 OAK ST · Apt: 3|City: HOUSTON · State: TX · ZIP code: 77036|Phone: 713-555-0142|Occupation: COOK · Employer: SAIGON KITCHEN|Emergency contact: NAM NGUYEN · Relationship: HUSBAND · Phone: 713-555-0198|Signature: Lan Nguyen · Date: 11/30/2026"
for w in ("occupation", "employer", "signature"):
    L.word(w)
L.say("fill_out", "Please fill out this form.", "staff")
L.say("sign_here", "Please sign here.", "staff")
L.say("print_name", "Print your name.", "staff")
L.say("what_mean", "What does occupation mean?", "lan", contour="fall")
L.say("first_name", "first name", "lan")
L.say("last_name", "last name", "lan")
L.say("dob", "date of birth", "lan")
L.say("todays_date", "today's date", "lan")
L.say("na", "N, A", "lan", ipa="ˈɛn ˈeɪ.")
L.say("registration", "registration form", "lan")

L.part("nghe", "Nghe", [
    text("Lan điền đơn đăng ký lớp học", "Trước buổi học đầu tiên, Lan phải điền một mẫu đăng ký. Có một ô Lan chưa hiểu. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Một mẫu đăng ký đầy đủ",
         "{{registration|mẫu đăng ký}} ở phòng khám, trường học, thư viện hay lớp học đều hỏi gần như cùng những điều ấy: [[" + BLANK + "]]",
         "Bạn đã học cách điền hầu hết các dòng này: họ tên ở tuần 1, ngày sinh ở tuần 5, địa chỉ ở tuần 6, người cần báo tin ở tuần 7. Bài này thêm ba ô mới và ghép tất cả lại."),
    text("Occupation và Employer",
         "{{occupation|nghề nghiệp}} hỏi bạn làm nghề gì. Bạn viết tên nghề, không cần a: Cook, Cashier, Student. Nếu không đi làm, bạn viết Homemaker, Retired hoặc Student.",
         "{{employer|nơi làm việc, chủ lao động}} hỏi bạn làm cho ai. Bạn viết tên công ty hoặc cửa hàng nơi bạn làm, như Saigon Kitchen.",
         "Ô nào không áp dụng cho bạn, bạn viết {{na}}, là chữ viết tắt của not applicable. Để trống thì người nhận đơn có thể nghĩ bạn bỏ sót."),
    text("Signature và Print",
         "{{signature|chữ ký}} là ô để bạn ký tên, theo cách bạn vẫn ký. Người ta nói {{sign_here|Chị ký vào đây.}}",
         "Print nghĩa là viết chữ in rời từng chữ cái, thường là in hoa, để ai cũng đọc được: {{print_name|Chị viết tên bằng chữ in.}} Nhiều mẫu đơn có cả hai ô: Print name để viết tên rõ ràng, và Signature để ký.",
         "Cạnh ô chữ ký luôn có ô Date. Đó là {{todays_date|ngày hôm nay}}, viết theo kiểu MM/DD/YYYY."),
    text("Mẫu đơn của Lan",
         "Đây là mẫu đơn Lan đã điền: [[" + FILLED + "]]",
         "Lan viết chữ in hoa ở mọi ô, trừ ô chữ ký. Tên đường viết tắt St, bang viết tắt TX, như bạn đã học ở tuần 6."),
    text("Gặp ô chưa hiểu",
         "Mẫu đơn thật luôn có vài ô bạn chưa gặp. Bạn chỉ vào ô ấy và hỏi: {{what_mean|\"Occupation\" nghĩa là gì?}}",
         "Nhân viên thường giải thích bằng một từ dễ hơn, như Your job. Bạn không cần hiểu cả lời giải thích; bắt được một từ quen là đủ."),
    text("Cách học: một tờ mẫu đã điền sẵn",
         "Bạn điền một lần thật cẩn thận ở nhà, nhờ người kiểm tra lại, rồi giữ tờ ấy bên mình. Lần sau gặp mẫu đơn thật, bạn chép từng dòng theo tờ mẫu.",
         "Sau vài lần chép, bạn sẽ thuộc cách viết địa chỉ và ngày sinh của mình mà không cần nhìn nữa. Tấm thẻ thông tin của tuần 6 là bước đầu của cách làm này."),
])

L.say("r1", "What's your occupation?", "staff", contour="fall")
L.say("r2", "Who is your employer?", "staff", contour="fall")
L.part("luyen", "Luyện", [
    choose("Ô này hỏi điều gì?", ["Bạn làm nghề gì", "Bạn làm cho ai", "Bạn sống ở đâu"], 0, tag="Occupation", explain="Occupation là nghề nghiệp.", review=["w11-l6/occupation"]),
    choose("Ô này hỏi điều gì?", ["Bạn làm nghề gì", "Bạn làm cho ai", "Ai là người cần báo tin"], 1, tag="Employer", explain="Employer là nơi bạn làm việc.", review=["w11-l6/employer"]),
    choose("Lan là đầu bếp ở nhà hàng Saigon Kitchen. Lan viết gì vào ô này?", ["Saigon Kitchen", "Cook", "Houston"], 1, tag="Occupation", row=True, explain="Occupation ghi tên nghề: Cook.", review=["w11-l6/occupation"]),
    choose("Lan là đầu bếp ở nhà hàng Saigon Kitchen. Lan viết gì vào ô này?", ["Saigon Kitchen", "Cook", "Nam Nguyen"], 0, tag="Employer", row=True, explain="Employer ghi tên nơi làm việc.", review=["w11-l6/employer"]),
    choose("Ô này bảo bạn làm gì?", ["Ký tên", "Viết tên bằng chữ in rõ ràng", "Ghi ngày hôm nay"], 1, tag="Print name", explain="Print là viết chữ in rời, thường in hoa.", review=["w11-l6/print"]),
    choose("Ô này bảo bạn làm gì?", ["Ký tên", "Viết tên bằng chữ in rõ ràng", "Ghi ngày sinh"], 0, tag="Signature", explain="Signature là chữ ký.", review=["w11-l6/signature"]),
    choose("Bạn đã nghỉ hưu và không có nơi làm việc. Bạn viết gì vào ô Employer?", ["N/A", "No", "Để trống"], 0, row=True, explain="N/A nghĩa là không áp dụng.", review=["w11-l6/na"]),
    choose("Bạn ký đơn vào ngày 7 tháng 12 năm 2026. Bạn viết gì vào ô Date cạnh chữ ký?", ["07/12/2026", "12/07/2026", "2026/12/07"], 1, row=True, tags=True, explain="Kiểu Mỹ: tháng trước, ngày sau.", review=["w5-l6/mmddyyyy"]),
    choose("Theo mẫu đơn của Lan, ai là người cần báo tin?", ["Lan Nguyen", "Nam Nguyen", "Saigon Kitchen"], 1, tag=FILLED, explain="Ô Emergency contact ghi NAM NGUYEN.", review=["w7-l6/emergency-contact"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm a cook.", "I'm from Vietnam.", "Yes, I do."], 0, at=1, audio="r1", explain="What's your occupation? hỏi nghề, giống What do you do?", review=["w11-l6/occupation"]),
])

L.say("m_occ", "I'm a cook. I work at Saigon Kitchen.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Bạn gặp ô Employer mà chưa hiểu. Bạn hỏi nhân viên.", "what_mean_emp", "What does employer mean?", focus="Nghe xem employer có nhấn ở âm tiết giữa không: em-PLOY-er."),
    speak("occ", "Nhân viên hỏi nghề và nơi làm của bạn để điền giúp. Bạn trả lời thật.", "m_occ", "I'm [a / an] [nghề]. I work at [nơi làm].", ask="r1",
          focus="Nghe xem bạn có nói rõ tên nơi làm không.", check=False),
    speak("read", "Đọc to ba dòng đầu trong mẫu đơn của Lan, như khi đọc cho nhân viên ghi.", "read3", "Lan Nguyen. May third, nineteen ninety. Twenty-five Oak Street, Apartment three.", tag=FILLED,
          focus="Nghe xem bạn có ngừng giữa ba dòng không.", check=False),
])
L.say("what_mean_emp", "What does employer mean?", "lan", contour="fall")
L.say("read3", "Lan Nguyen. May third, nineteen ninety. Twenty-five Oak Street, Apartment three.", "lan")

L.part("viet", "Viết", [
    text(None, "Phần này bạn điền năm ô bằng thông tin thật của mình. App chỉ xem bạn gõ có đúng mẫu không, và không lưu lại những gì bạn gõ."),
    {"type": "write", "mode": "intro", "prompt": "Ô Date of birth: gõ ngày sinh của bạn theo kiểu MM/DD/YYYY.", "example": "05/03/1990",
     "pattern": "^(0?[1-9]|1[0-2]) (0?[1-9]|[12][0-9]|3[01]) (19|20)[0-9]{2}$", "patternOk": "Đúng mẫu rồi: tháng, ngày, rồi năm.",
     "patternHelp": "Bạn gõ tháng trước, rồi ngày, rồi năm đủ bốn chữ số, cách nhau bằng dấu gạch chéo. Ví dụ:"},
    {"type": "write", "mode": "intro", "prompt": "Dòng City, State, ZIP code: gõ thành phố, bang và ZIP code của bạn.", "example": "Houston, TX 77036",
     "pattern": "^[a-z .']+ [a-z]{2} [0-9]{5}$", "patternOk": "Đúng mẫu rồi: thành phố, hai chữ cái của bang, rồi năm chữ số.",
     "patternHelp": "Bạn gõ tên thành phố, dấu phẩy, hai chữ cái của bang, rồi năm chữ số của ZIP code. Ví dụ:"},
    {"type": "write", "mode": "intro", "prompt": "Ô Occupation: gõ nghề của bạn bằng một hoặc hai từ.", "example": "Cook",
     "pattern": "^[a-z]+( [a-z]+){0,2}$", "patternOk": "Tốt. Trên mẫu đơn, bạn viết tên nghề mà không cần a.",
     "patternHelp": "Bạn gõ tên nghề, không có I'm a ở trước. Ví dụ:"},
    {"type": "write", "mode": "intro", "prompt": "Ô Relationship của người cần báo tin: gõ người ấy là gì của bạn.", "example": "Husband",
     "pattern": "^(husband|wife|mother|father|son|daughter|brother|sister|friend|grandmother|grandfather)$", "patternOk": "Đúng rồi.",
     "patternHelp": "Bạn gõ một từ về gia đình của tuần 7, hoặc friend. Ví dụ:"},
    dictation("sign_here", "Please sign here.", review=["w11-l6/signature"]),
])

for id, en, vi, a in [
    ("occupation", "occupation", "nghề nghiệp (ô trên mẫu đơn)", "occupation"), ("employer", "employer", "nơi làm việc, chủ lao động", "employer"),
    ("signature", "signature", "chữ ký", "signature"), ("print", "Print your name.", "Viết tên bằng chữ in rõ ràng.", "print_name"),
    ("sign-here", "Please sign here.", "Xin ký vào đây.", "sign_here"), ("na", "N/A", "không áp dụng (not applicable)", "na"),
    ("fill-out", "Please fill out this form.", "Xin điền mẫu đơn này.", "fill_out"),
]:
    L.card(id, en, vi, a)
L.save()
