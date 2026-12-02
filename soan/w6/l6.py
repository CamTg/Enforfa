import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w6-l6", "Địa chỉ trên phong bì và mẫu đơn",
    "Hết bài này, bạn đọc được địa chỉ trên một phong bì, hiểu các chữ viết tắt St, Ave, Rd, Apt, điền được các ô địa chỉ của mẫu đơn, và có một tấm thẻ địa chỉ để dùng khi cần.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn lấy một lá thư gửi tới nhà mình và đọc to địa chỉ trên phong bì, đọc đủ các chữ viết tắt. Bạn làm một tấm thẻ ghi họ tên, địa chỉ và số điện thoại bằng tiếng Anh, rồi để trong ví.",
    canDo=["Đọc địa chỉ trên phong bì.", "Hiểu St, Ave, Rd, Blvd, Apt và tên bang viết tắt.", "Điền các ô Street address, City, State, ZIP code."],
)

dlg = L.dialogue("Điền ô địa chỉ", [
    ("staff", "d1", "Please write your address here.", [("Please write", "chị viết giúp"), ("your address", "địa chỉ của chị"), ("here.", "vào đây.")], "Chị viết địa chỉ vào đây giúp tôi."),
    ("lan", "d2", "Street address? What does that mean?", [("Street address?", "\"street address\" ạ?"), ("What does that", "cái đó"), ("mean?", "nghĩa là gì?")], "\"Street address\" ạ? Nghĩa là gì vậy chị?"),
    ("staff", "d3", "Your house number and your street.", [("Your house number", "số nhà của chị"), ("and your street.", "và tên đường.")], "Số nhà và tên đường của chị."),
    ("lan", "d4", "Oh, OK. Thank you.", [("Oh, OK.", "à, tôi hiểu rồi."), ("Thank you.", "cảm ơn chị.")], "À, tôi hiểu rồi. Cảm ơn chị."),
])
L.audio["d2"]["contour"] = "rise"

ENVELOPE = "Lan Nguyen|25 Oak St, Apt 3|Houston, TX 77036"
FORM = "Street address|Apt / Unit|City|State|ZIP code"
for id, t in [("street", "Street"), ("avenue", "Avenue"), ("road", "Road"), ("boulevard", "Boulevard"), ("drive", "Drive"), ("apartment", "Apartment"), ("unit", "Unit"),
              ("street_address", "street address"), ("house_number", "house number"), ("envelope_read", "Lan Nguyen. Twenty-five Oak Street, Apartment three. Houston, Texas, seven seven oh three six."),
              ("texas", "Texas"), ("california", "California"), ("what_mean", "What does that mean?")]:
    L.say(id, t, "lan")

L.part("nghe", "Nghe", [
    text("Một ô chưa hiểu", "Lan điền mẫu đơn và gặp một ô chưa hiểu, nên hỏi lại bằng câu đã học ở tuần 2. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Địa chỉ trên phong bì",
         "Địa chỉ người nhận viết ở giữa phong bì, thành ba dòng: [[" + ENVELOPE + "]]",
         "Dòng đầu là tên người nhận. Dòng hai là số nhà, tên đường và số căn hộ. Dòng ba là thành phố, bang và ZIP code.",
         "Bạn nghe cả địa chỉ được đọc thành tiếng: {{envelope_read}}"),
    text("Chữ viết tắt của tên đường",
         "Từ đi sau tên đường thường được viết tắt, nhưng khi đọc bạn đọc đầy đủ. St là {{street}}, Ave là {{avenue}}, Rd là {{road}}, Blvd là {{boulevard}}, Dr là {{drive}}.",
         "Tất cả đều chỉ một con đường. Tên gọi nào đi với đường nào là do thành phố đặt, nên bạn chỉ cần nhớ đúng từ có trong địa chỉ của mình."),
    text("Apt và Unit",
         "Apt là {{apartment}}. Có nơi dùng {{unit}} hoặc dấu # với cùng nghĩa: Apt 3, Unit 3 và #3 đều là căn số 3."),
    text("Tên bang viết tắt",
         "Tên bang viết bằng hai chữ cái in hoa, không có dấu chấm: TX là {{texas}}, CA là {{california}}.",
         "Bạn tra chữ viết tắt của bang mình trên một lá thư đã nhận, và nhớ lấy nó."),
    text("Các ô địa chỉ của mẫu đơn",
         "Mẫu đơn tách địa chỉ thành từng ô: [[" + FORM + "]]",
         "{{street_address}} là số nhà và tên đường, như 25 Oak St. {{house_number|số nhà}} không có ô riêng. Ô Apt / Unit để trống nếu bạn không ở chung cư.",
         "Gặp ô nào chưa hiểu, bạn chỉ vào và hỏi {{what_mean|Cái đó nghĩa là gì?}}"),
    text("Cách học: một tấm thẻ thông tin",
         "Bạn ghi họ tên, địa chỉ và số điện thoại bằng tiếng Anh lên một tấm thẻ nhỏ và để trong ví. Khi phải điền đơn, bạn chép từ thẻ. Khi người nghe không hiểu bạn nói, bạn đưa thẻ cho họ xem.",
         "Tấm thẻ không thay cho việc tập nói. Nó giúp bạn yên tâm trong lúc còn đang tập."),
])

L.say("r1", "Four ten Lake Avenue, Unit two.", "staff")
L.say("r2", "Nineteen oh five Park Road.", "minh")
L.say("r3", "Three thirty Main Street, Apartment twelve.", "boss")
L.part("luyen", "Luyện", [
    choose("Trên phong bì này, dòng nào cho biết thành phố?", ["Dòng một", "Dòng hai", "Dòng ba"], 2, tag=ENVELOPE, row=True, explain="Dòng ba ghi thành phố, bang và ZIP code: Houston, TX 77036.", review=["w6-l3/city"]),
    choose("St trong địa chỉ này đọc là gì?", ["State", "Street", "Stop"], 1, tag="25 Oak St", row=True, explain="St sau tên đường là Street.", review=["w6-l1/street"]),
    choose("Ave trong địa chỉ này đọc là gì?", ["Avenue", "Address", "Apartment"], 0, tag="410 Lake Ave", row=True, explain="Ave là Avenue, cũng là một con đường.", review=["w6-l6/avenue"]),
    choose("Địa chỉ nào giống với Apt 3?", ["#3", "3rd St", "ZIP 3"], 0, row=True, explain="Dấu # trước một số cũng chỉ số căn hộ.", review=["w6-l6/unit"]),
    choose("Bạn ở số 25 đường Oak. Bạn viết gì vào ô này?", ["25 Oak St", "Houston", "Apt 3"], 0, at=1, tag="Street address", row=True, explain="Street address là số nhà và tên đường.", review=["w6-l6/street-address"]),
    choose("Bạn sống ở Houston, Texas. Bạn viết gì vào ô này?", ["Houston", "TX", "77036"], 1, tag="State", row=True, explain="Ô State ghi tên bang, viết tắt bằng hai chữ cái.", review=["w6-l2/state"]),
    choose("Nghe một địa chỉ rồi chọn cách viết đúng.", ["410 Lake Ave, Unit 2", "410 Lake St, Unit 2", "4010 Lake Ave, Unit 2"], 0, audio="r1", tags=True, explain="Four ten Lake Avenue, Unit two.", review=["w6-l6/avenue", "w6-l1/125"]),
    choose("Nghe một địa chỉ rồi chọn cách viết đúng.", ["195 Park Rd", "1905 Park Rd", "1950 Park Rd"], 1, audio="r2", tags=True, explain="Nineteen oh five: 1905.", review=["w6-l6/road", "w6-l1/1408"]),
    choose("Nghe một địa chỉ rồi chọn cách viết đúng.", ["313 Main St, Apt 12", "330 Main St, Apt 20", "330 Main St, Apt 12"], 2, audio="r3", tags=True, explain="Three thirty Main Street, Apartment twelve.", review=["w6-l1/125", "w3-l2/13-30"]),
    choose("Bạn gặp ô \"Unit\" mà không hiểu. Bạn hỏi câu nào?", ["What does that mean?", "Can you say that slowly, please?", "What's your address?"], 0,
           explain="What does that mean? hỏi nghĩa của một từ bạn đang chỉ vào.", review=["w2-l6/what-does-mean"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("read", "Đọc địa chỉ trên phong bì này. Bạn đọc đủ các chữ viết tắt.", "envelope_read", "Lan Nguyen. Twenty-five Oak Street, Apartment three. Houston, Texas, seven seven oh three six.", tag=ENVELOPE,
          focus="Nghe xem bạn có đọc St thành Street, Apt thành Apartment và TX thành Texas không.", check=False),
    speak("ask", "Bạn chỉ vào một ô chưa hiểu và hỏi nghĩa.", "what_mean", "What does that mean?", focus="Nghe xem cuối that có âm /t/, và cuối mean có âm /n/ không."),
    speak("mine", "Đọc trọn địa chỉ của bạn như đọc một phong bì gửi cho mình: tên, dòng đường, dòng thành phố.", "envelope_read", "[tên bạn]. [số nhà, tên đường, số căn hộ]. [thành phố, bang, ZIP code].",
          focus="Nghe xem bạn có ngừng giữa ba dòng không.", check=False),
])

L.part("viet", "Viết", [
    {"type": "write", "mode": "dictation", "prompt": "Nghe một địa chỉ rồi gõ lại, viết số nhà bằng chữ số.", "audio": "r2", "answer": "1905 Park Road", "review": ["w6-l6/road"]},
    dictation("what_mean", "What does that mean?", review=["w2-l6/what-does-mean"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ dòng thành phố, bang và ZIP code của bạn, như trên phong bì.", "example": "Houston, TX 77036",
     "pattern": "^[a-z .']+ [a-z]{2} [0-9]{5}$", "patternOk": "Đúng mẫu rồi: thành phố, hai chữ cái của bang, rồi năm chữ số. App không lưu địa chỉ của bạn.",
     "patternHelp": "Bạn gõ tên thành phố, dấu phẩy, hai chữ cái của bang, rồi năm chữ số của ZIP code. Ví dụ:"},
])

for id, en, vi, a in [
    ("avenue", "Avenue", "đường, đại lộ (viết tắt: Ave)", "avenue"), ("road", "Road", "đường (viết tắt: Rd)", "road"), ("boulevard", "Boulevard", "đại lộ (viết tắt: Blvd)", "boulevard"),
    ("drive", "Drive", "đường (viết tắt: Dr)", "drive"), ("unit", "Unit", "căn, căn hộ (cũng viết #)", "unit"),
    ("street-address", "street address", "số nhà và tên đường", "street_address"), ("house-number", "house number", "số nhà", "house_number"),
    ("what-mean", "What does that mean?", "Cái đó nghĩa là gì?", "what_mean"),
]:
    L.card(id, en, vi, a)
L.save()
