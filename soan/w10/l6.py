import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l6", "Đọc hoá đơn tính tiền",
    "Hết bài này, bạn đọc được một tờ hoá đơn tính tiền: từng món, số lượng, Subtotal, Tax, Total, tiền đã đưa và tiền thối. Bạn cũng biết xin hoá đơn và có một cách học từ những tờ giấy thật.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn lấy một tờ hoá đơn thật trong ví hoặc trong túi đi chợ, tìm dòng Subtotal, Tax và Total, rồi đọc to ba con số ấy bằng tiếng Anh. Bạn dò lại xem từng món trên hoá đơn có đúng với thứ mình đã mua không.",
    canDo=["Tìm được Subtotal, Tax và Total trên hoá đơn.", "Hiểu dòng ghi số lượng, như 2 @ 3.50.", "Xin hoá đơn bằng Can I have a receipt, please?"],
)

dlg = L.dialogue("Ở quầy tính tiền", [
    ("staff", "d1", "Your total is twenty-one sixty-four.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("twenty-one sixty-four.", "21 đô 64.")], "Tổng cộng của chị là 21 đô 64."),
    ("lan", "d2", "Here's twenty-five.", [("Here's", "đây là"), ("twenty-five.", "hai mươi lăm đô.")], "Tôi gửi hai mươi lăm đô."),
    ("staff", "d3", "Your change is three thirty-six. Do you want your receipt?", [("Your change", "tiền thối của chị"), ("is three thirty-six.", "là 3 đô 36."), ("Do you want", "chị có lấy"), ("your receipt?", "hoá đơn không?")], "Tiền thối của chị là 3 đô 36. Chị có lấy hoá đơn không?"),
    ("lan", "d4", "Yes, please.", [("Yes,", "có"), ("please.", "ạ.")], "Có ạ."),
])
L.audio["d3"]["contour"] = "rise"

RECEIPT = "CITY MARKET|Shirt   12.99|Socks  2 @ 3.50   7.00|Subtotal   19.99|Tax   1.65|TOTAL   21.64|Cash   25.00|Change   3.36"
for w in ("receipt", "subtotal", "item", "price"):
    L.word(w)
L.say("tax", "tax", "lan"); L.say("total", "total", "lan"); L.say("cash", "cash", "lan"); L.say("change", "change", "lan")
L.say("want_receipt", "Do you want your receipt?", "staff", contour="rise")
L.say("can_receipt", "Can I have a receipt, please?", "lan", contour="rise")
L.say("yes_please", "Yes, please.", "lan")
L.say("two_at", "two at three fifty", "lan")
L.say("sub_1999", "The subtotal is nineteen ninety-nine.", "lan", teen=True)
L.say("tax_165", "The tax is one sixty-five.", "lan")
L.say("total_2164", "The total is twenty-one sixty-four.", "lan")
L.say("card", "card", "lan")

L.part("nghe", "Nghe", [
    text("Lan trả tiền", "Lan mua một cái áo và hai đôi tất, rồi trả bằng tiền mặt. Bạn nghe đoạn hội thoại ba lượt. Các khuôn câu về tiền đều là của tuần 3."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Tờ hoá đơn",
         "{{receipt|hoá đơn tính tiền}} là tờ giấy bạn nhận sau khi trả tiền. Chữ p trong receipt không đọc: ri-SEET.",
         "Đây là hoá đơn của Lan: [[" + RECEIPT + "]]",
         "Dòng trên cùng là tên cửa hàng. Tiếp theo là từng {{item|món hàng}} và {{price|giá}} của nó."),
    text("Dòng có số lượng",
         "Khi bạn mua nhiều hơn một món cùng loại, hoá đơn ghi số lượng, dấu @ và giá một món. Dấu @ đọc là at.",
         "Socks 2 @ 3.50 đọc là {{two_at|hai món, mỗi món 3 đô 50}}. Con số ở cuối dòng, 7.00, là tiền của cả hai."),
    text("Subtotal, Tax, Total",
         "{{subtotal|tổng trước thuế}} là tiền của tất cả các món cộng lại: {{sub_1999|Tổng trước thuế là 19 đô 99.}}",
         "{{tax|thuế}} là thuế bán hàng mà bạn đã gặp ở tuần 3: {{tax_165|Thuế là 1 đô 65.}}",
         "{{total|tổng cộng}} là số tiền bạn thật sự trả, bằng Subtotal cộng Tax: {{total_2164|Tổng cộng là 21 đô 64.}}"),
    text("Hai dòng cuối",
         "Dòng {{cash|tiền mặt}} ghi số tiền bạn đã đưa. Nếu bạn trả bằng thẻ, dòng này ghi {{card|thẻ}} hoặc tên loại thẻ, kèm bốn số cuối của thẻ.",
         "Dòng {{change|tiền thối}} ghi số tiền bạn nhận lại. Bạn đếm tiền thối và so với dòng này trước khi rời quầy."),
    text("Xin và giữ hoá đơn",
         "Người thu ngân có thể hỏi {{want_receipt|Bạn có lấy hoá đơn không?}} Bạn đáp {{yes_please|Có ạ.}} Nếu họ không hỏi, bạn xin: {{can_receipt|Cho tôi xin hoá đơn.}}",
         "Ở Mỹ, muốn trả lại hoặc đổi hàng thì hầu như nơi nào cũng đòi hoá đơn. Với quần áo, giày dép và đồ điện, bạn nên giữ hoá đơn ít nhất vài tuần."),
    text("Cách học: đọc những tờ giấy thật",
         "Hoá đơn, nhãn giá, thư từ, tờ quảng cáo trong hộp thư đều là bài đọc tiếng Anh có sẵn, và chúng nói về chính cuộc sống của bạn.",
         "Mỗi ngày bạn chọn một tờ, tìm ba từ mình đã biết và một từ chưa biết. Từ chưa biết ấy bạn tra, rồi ghi vào sổ kèm theo nơi bạn đã thấy nó."),
])

R2 = "QUICK STOP|Coffee   2.25|Donut  3 @ 1.50   4.50|Subtotal   6.75|Tax   0.56|TOTAL   7.31|Card   7.31"
L.say("r1", "Your total is seven thirty-one.", "staff")
L.say("r2", "Your change is four eighty.", "staff")
L.part("luyen", "Luyện", [
    choose("Bạn nhìn hoá đơn rồi trả lời. Khách đã trả tất cả bao nhiêu tiền?", ["$19.99", "$21.64", "$25.00"], 1, tag=RECEIPT, row=True, tags=True, explain="Dòng TOTAL ghi 21.64.", review=["w10-l6/total"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Thuế là bao nhiêu?", ["$1.65", "$3.36", "$7.00"], 0, tag=RECEIPT, row=True, tags=True, explain="Dòng Tax ghi 1.65.", review=["w10-l6/tax"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Một đôi tất giá bao nhiêu?", ["$7.00", "$2.00", "$3.50"], 2, tag=RECEIPT, row=True, tags=True, explain="2 @ 3.50: hai đôi, mỗi đôi 3.50.", review=["w10-l6/two-at"]),
    choose("Bạn nhìn hoá đơn rồi trả lời. Khách nhận lại bao nhiêu tiền thối?", ["$3.36", "$1.65", "$25.00"], 0, at=1, tag=RECEIPT, row=True, tags=True, explain="Dòng Change ghi 3.36.", review=["w3-l5/your-change"]),
    choose("Dòng nào là tiền của các món cộng lại, chưa có thuế?", ["Subtotal", "Total", "Change"], 0, row=True, tags=True, explain="Subtotal là tổng trước thuế.", review=["w10-l6/subtotal"]),
    choose("Bạn nhìn hoá đơn này rồi trả lời. Khách mua mấy cái bánh donut?", ["1", "2", "3"], 2, tag=R2, row=True, explain="Donut 3 @ 1.50: ba cái, mỗi cái 1.50.", review=["w10-l6/two-at"]),
    choose("Bạn nhìn hoá đơn này rồi trả lời. Khách trả bằng gì?", ["Tiền mặt", "Thẻ"], 1, tag=R2, row=True, explain="Dòng cuối ghi Card.", review=["w3-l5/cash-or-card"]),
    choose("Nghe câu của người thu ngân rồi chọn hoá đơn khớp với câu ấy.", ["TOTAL 7.13", "TOTAL 7.31", "TOTAL 17.31"], 1, audio="r1", row=True, tags=True, explain="seven thirty-one: 7 đô 31.", review=["w3-l1/your-total"]),
    choose("Bạn muốn trả lại một cái áo đã mua. Bạn cần mang theo gì?", ["The receipt", "The subtotal", "The change"], 0, at=2, row=True, explain="Muốn trả lại hàng, bạn cần hoá đơn.", review=["w10-l6/receipt"]),
    number("r2", "4.80", prompt="Nghe câu của người thu ngân rồi gõ lại tiền thối bằng chữ số.", review=["w3-l5/your-change"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Người thu ngân không đưa hoá đơn. Bạn xin.", "can_receipt", "Can I have a receipt, please?", focus="Nghe xem receipt có nhấn ở âm tiết sau, và không có âm /p/ không."),
    speak("total", "Đọc dòng TOTAL của hoá đơn này thành một câu.", "total_2164", "The total is twenty-one sixty-four.", tag=RECEIPT, focus="Nghe xem bạn có đọc giá thành hai cụm số không: twenty-one, sixty-four."),
    speak("tax", "Đọc dòng Tax của hoá đơn này thành một câu.", "tax_165", "The tax is one sixty-five.", tag=RECEIPT, focus="Nghe xem cuối tax có đủ /ks/ không."),
    speak("mine", "Lấy một hoá đơn thật của bạn và đọc dòng tổng cộng thành một câu.", "total_2164", "The total is […].", focus="Nghe xem con số của bạn có rõ không.", check=False),
])

L.part("viet", "Viết", [
    dictation("receipt", "receipt", prompt="Nghe một từ rồi gõ lại. Từ này có một chữ p không đọc.", review=["w10-l6/receipt"]),
    dictation("can_receipt", "Can I have a receipt, please?", review=["w10-l6/can-receipt"]),
    number("d1", "21.64", prompt="Nghe câu của người thu ngân rồi gõ lại tổng tiền bằng chữ số.", review=["w3-l1/your-total"]),
])

for id, en, vi, a in [
    ("receipt", "receipt", "hoá đơn tính tiền /rɪˈsiːt/", "receipt"), ("subtotal", "subtotal", "tổng trước thuế", "subtotal"),
    ("tax", "tax", "thuế", "tax"), ("total", "total", "tổng cộng (số tiền phải trả)", "total"),
    ("two-at", "2 @ 3.50", "hai món, mỗi món 3 đô 50 (two at three fifty)", "two_at"),
    ("can-receipt", "Can I have a receipt, please?", "Cho tôi xin hoá đơn.", "can_receipt"), ("want-receipt", "Do you want your receipt?", "Bạn có lấy hoá đơn không?", "want_receipt"),
]:
    L.card(id, en, vi, a)
L.save()
