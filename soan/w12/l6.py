import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l6", "Kiểm tra chặng 1: đọc và viết",
    "Bài kiểm tra này có mười tám câu, chia ba phần: đọc biển và giấy tờ, xếp câu, và nghe rồi viết. Cuối bài, app cho bạn biết bạn đúng bao nhiêu câu ngay lần đầu và phần nào cần ôn thêm.",
    ["doc", "lan", "staff", "minh", "anna"],
    listenNote="Mười tám câu: chín câu đọc, bốn câu xếp chữ, năm câu nghe rồi viết",
    realTask="Hôm nay, bạn tìm quanh mình một thứ có chữ tiếng Anh mà bạn đọc hiểu được: một hoá đơn, một biển giờ mở cửa, một nhãn giá. Bạn đọc to từng dòng và nói nghĩa bằng tiếng Việt.",
    canDo=["Biết mình đọc và viết được tới đâu sau mười hai tuần: biển, hoá đơn, mẫu đơn, câu ngắn.", "Biết phần nào cần ôn trước khi sang chặng 2."],
)

L.part("mo", "Trước khi làm", [
    text("Cách làm bài kiểm tra này",
         "Bài này chấm như bài nghe hôm trước: app đếm những câu bạn làm đúng ngay lần đầu. Câu sai vẫn làm lại được.",
         "Ở phần viết, chữ hoa chữ thường và dấu chấm câu không bị tính lỗi. Lỗi chính tả thì có."),
])

SIGN = "CITY LIBRARY|Mon–Thu   9 AM – 8 PM|Fri–Sat   10 AM – 5 PM|Sun   CLOSED"
RECEIPT = "FRESH MARKET|Rice   8.99|Milk  2 @ 3.50   7.00|Subtotal   15.99|Tax   0.00|TOTAL   15.99"
DIR = "DIRECTORY|1  Front Desk · Pharmacy|2  Dr. Lee · Dr. Tran|3  Lab · Office"
DAYS = "Houston · 3 days|Thu · Rain · 52° / 41°|Fri · Cloudy · 60° / 45°|Sat · Sunny · 71° / 50°"
EC = "Emergency contact|Name: Nam Nguyen|Relationship: ________|Phone: 713-555-0142"
L.part("doc", "Đọc", [
    text(None, "Phần này có chín câu. Mỗi câu có một tấm biển, một hoá đơn hay một ô của mẫu đơn. Bạn nhìn rồi trả lời."),
    choose("Bây giờ là 6 giờ chiều thứ Sáu. Thư viện có mở cửa không?", ["Có", "Không"], 1, tag=SIGN, row=True, explain="Fri–Sat mở tới 5 PM. Sáu giờ chiều thì đã đóng cửa.", review=["w4-l5/fri", "w4-l5/is-open"]),
    choose("Thứ Ba, thư viện đóng cửa lúc mấy giờ?", ["5 giờ chiều", "8 giờ tối", "9 giờ sáng"], 1, tag=SIGN, explain="Thứ Ba nằm trong Mon–Thu: 9 AM – 8 PM.", review=["w4-l5/tue", "w4-l5/mon-fri"]),
    choose("Một cái áo khoác giá $40 có thêm nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$39.50", "$20", "$10"], 1, tag="50% OFF", row=True, tags=True, explain="50% OFF là giảm một nửa: 40 còn 20.", review=["w3-l6/fifty-percent-off"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Một hộp sữa giá bao nhiêu?", ["$7.00", "$3.50", "$2.00"], 1, tag=RECEIPT, row=True, tags=True, explain="2 @ 3.50 nghĩa là hai hộp, mỗi hộp 3 đô 50.", review=["w10-l6/two-at"]),
    choose("Ngày sinh là mùng 2 tháng Mười năm 1988. Ô MM/DD/YYYY điền thế nào?", ["02/10/1988", "10/02/1988", "1988/10/02"], 1, tag="Date of birth|MM / DD / YYYY", tags=True, explain="Tháng đứng trước: 10, rồi ngày 02, rồi năm.", review=["w5-l6/mmddyyyy", "w5-l6/month-first"]),
    choose("Bạn có hẹn với bác sĩ Lee. Bạn lên tầng mấy?", ["Tầng một", "Tầng hai", "Tầng ba"], 1, tag=DIR, row=True, explain="Dr. Lee nằm ở dòng số 2.", review=["w8-l5/directory"]),
    choose("Thang máy có biển này. Bạn làm gì?", ["Đi thang máy", "Chờ ở đó", "Đi cầu thang bộ"], 2, tag="OUT OF ORDER", row=True, explain="OUT OF ORDER: thang máy đang hỏng.", review=["w8-l5/out-of-order"]),
    choose("Bạn nhìn dự báo rồi trả lời. Thứ Năm, lúc lạnh nhất là bao nhiêu độ?", ["52°", "41°", "45°"], 1, tag=DAYS, row=True, tags=True, explain="Số sau dấu gạch chéo là nhiệt độ thấp nhất trong ngày.", review=["w9-l6/low", "w9-l5/thursday"]),
    choose("Nam là chồng của Lan. Lan điền gì vào ô Relationship?", ["Husband", "Wife", "Nam"], 0, tag=EC, row=True, explain="Ô Relationship hỏi người ấy là gì của bạn: Husband.", review=["w7-l6/relationship", "w7-l1/husband"]),
])

L.say("o1", "Can you speak slowly, please?", "lan", contour="rise")
L.say("o2", "What time do you open?", "minh", contour="fall")
L.say("o3", "My daughter is ten years old.", "lan")
L.say("o4", "I work at a hotel from Monday to Friday.", "anna")
L.part("xep", "Xếp câu", [
    text(None, "Phần này có bốn câu. Bạn bấm lần lượt các chữ để xếp thành câu có nghĩa đã cho."),
    order("Xếp thành câu \"Chị nói chậm giúp tôi được không?\"", ["slowly", "you", "please", "Can", "speak"], ["Can", "you", "speak", "slowly", "please"], "o1", "Chị nói chậm giúp tôi được không?", review=["w1-l1/speak-slowly"]),
    order("Xếp thành câu \"Mấy giờ bên mình mở cửa?\"", ["do", "open", "What", "you", "time"], ["What", "time", "do", "you", "open"], "o2", "Mấy giờ bên mình mở cửa?", review=["w4-l3/q-open"]),
    order("Xếp thành câu \"Con gái tôi mười tuổi.\"", ["is", "years", "My", "old", "daughter", "ten"], ["My", "daughter", "is", "ten", "years", "old"], "o3", "Con gái tôi mười tuổi.", review=["w7-l3/years-old", "w7-l1/daughter"]),
    order("Xếp thành câu \"Tôi làm ở một khách sạn từ thứ Hai tới thứ Sáu.\"", ["at", "from", "I", "a hotel", "to Friday", "work", "Monday"], ["I", "work", "at", "a hotel", "from", "Monday", "to Friday"], "o4", "Tôi làm ở một khách sạn từ thứ Hai tới thứ Sáu.", review=["w11-l3/i-work-at", "w11-l3/mon-fri"]),
])

L.say("w1", "Nice to meet you.", "anna")
L.say("w2", "Where is the exit?", "minh", contour="fall")
L.say("w3", "It's cold and windy today.", "lan")
L.say("w4", "Can I have a receipt, please?", "lan", contour="rise")
L.say("c1", "What's your name?", "staff", contour="fall")
L.say("c2", "My name is Lan Nguyen.", "lan")
L.say("c3", "What's your address?", "staff", contour="fall")
L.say("c4", "I live at twenty-five Oak Street.", "lan")
L.say("c5", "And your phone number?", "staff", contour="rise")
L.say("c6", "It's seven one three, five five five, oh one four two.", "lan")
L.part("viet", "Nghe rồi viết", [
    text(None, "Phần này có năm câu. Bốn câu đầu bạn nghe rồi gõ lại cả câu. Ở câu cuối, bạn nghe một cuộc trao đổi ở quầy và gõ những chữ còn trống."),
    dictation("w1", "Nice to meet you.", review=["w1-l1/nice-to-meet-you"]),
    dictation("w2", "Where is the exit?", review=["w8-l1/where-is", "w8-l1/exit"]),
    dictation("w3", "It's cold and windy today.", review=["w9-l1/its-cold", "w9-l1/windy"]),
    dictation("w4", "Can I have a receipt, please?", review=["w10-l6/can-receipt"]),
    {"type": "cloze", "id": "desk", "prompt": "Nghe cuộc trao đổi rồi gõ những chữ còn trống.", "review": ["w6-l1/i-live-at", "w1-l6/phone-number"], "lines": [
        {"speaker": "staff", "audio": "c1", "text": "What's your [[1:name]]?"},
        {"speaker": "lan", "audio": "c2", "text": "My name [[1:is]] Lan Nguyen."},
        {"speaker": "staff", "audio": "c3", "text": "What's your [[2:address]]?"},
        {"speaker": "lan", "audio": "c4", "text": "I [[1:live]] at 25 Oak [[2:Street]]."},
        {"speaker": "staff", "audio": "c5", "text": "And your [[1:phone]] [[2:number]]?"},
        {"speaker": "lan", "audio": "c6", "text": "It's 713-555-[[1:0142]]."},
    ]},
])

L.part("ketqua", "Kết quả", [
    {"type": "result", "prompt": "Kết quả phần đọc và viết", "bands": [
        {"min": 0.85, "body": ["Bạn đọc và viết vững nội dung của chặng 1. Những câu còn sai đã nằm sẵn trong lịch ôn thẻ từ."]},
        {"min": 0.6, "body": ["Bạn đọc và viết được phần lớn nội dung của chặng 1. Bạn xem phần nào có ít câu đúng nhất ở bảng trên, rồi ôn phần ấy trong vài ngày tới song song với việc học tiếp."]},
        {"min": 0, "body": ["Nhiều chỗ của chặng 1 còn chưa chắc. Bạn nên dành một tuần ôn lại trước khi sang chặng 2, bắt đầu từ phần có ít câu đúng nhất."]},
     ], "body": [
        "Phần Đọc thấp: bạn làm lại các bài đọc biển, nhãn giá, hoá đơn và mẫu đơn: bài 6 của các tuần 3, 5, 6, 7, 9, 10 và 11, cùng bài 5 của tuần 4 và tuần 8.",
        "Phần Xếp câu thấp: bạn làm lại phần Luyện ở bài 1 và bài 3 của mỗi tuần.",
        "Phần Nghe rồi viết thấp: bạn làm lại phần Viết ở cuối mỗi bài. Mỗi ngày ba câu là đủ.",
        "Bài cuối của chặng là bài nói và bảng tự đánh giá."]},
])

L.save()
