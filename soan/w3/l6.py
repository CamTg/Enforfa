import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w3-l6", "Đọc nhãn giá",
    "Hết bài này, bạn đọc được sáu kiểu nhãn giá hay gặp, hiểu vì sao số tiền ở quầy cao hơn giá trên nhãn, và có ba cách kiểm tra lại một con số vừa nghe.",
    ["lan", "staff"],
    realTask="Lần tới vào cửa hàng, bạn tìm ba nhãn giá có chữ each, SALE hoặc OFF và đọc to từng nhãn. Ở quầy, bạn nhìn màn hình khi người thu ngân đọc tổng tiền, rồi so số mình nghe với số mình thấy.",
    canDo=["Đọc được nhãn có each, 2 for $5, SALE, 50% OFF.", "Hiểu plus tax: giá trên nhãn chưa gồm thuế.", "Kiểm tra lại một con số bằng cách nhắc lại với giọng lên."],
)

dlg = L.dialogue("Cộng thêm thuế", [
    ("staff", "d1", "Your total is ten eighty-three.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("ten eighty-three.", "10 đô 83.")], "Tổng cộng của chị là 10 đô 83."),
    ("lan", "d2", "Ten eighty-three?", [("Ten eighty-three?", "10 đô 83 ạ?")], "10 đô 83 ạ?"),
    ("staff", "d3", "Yes. Ten dollars, plus tax.", [("Yes.", "vâng."), ("Ten dollars,", "mười đô,"), ("plus tax.", "cộng thêm thuế.")], "Vâng. Mười đô, cộng thêm thuế."),
    ("lan", "d4", "Oh, OK. Thank you.", [("Oh, OK.", "à, tôi hiểu rồi."), ("Thank you.", "cảm ơn chị.")], "À, tôi hiểu rồi. Cảm ơn chị."),
])
L.audio["d2"]["contour"] = "rise"

L.say("p399", "three ninety-nine", "lan")
L.say("each149", "one forty-nine each", "lan")
L.say("two_for_five", "two for five dollars", "lan")
L.say("fifty_percent_off", "fifty percent off", "lan")
L.say("fifteen_percent_off", "fifteen percent off", "lan", ipa="fˌɪftˈiːn pɚsˈɛnt ˈɔf")
L.say("plus_tax", "plus tax", "lan")
L.say("write_down", "Can you write it down?", "lan", contour="rise")
L.say("echo", "Ten eighty-three?", "lan", contour="rise")
for w in ("each", "sale", "tax", "percent"):
    L.word(w)

L.part("nghe", "Nghe", [
    text("Giá trên nhãn và giá ở quầy", "Lan mua một món có nhãn ghi 10 đô, nhưng ở quầy người thu ngân báo một số khác. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Vì sao ở quầy lại cao hơn",
         "Ở phần lớn nước Mỹ, giá trên nhãn chưa gồm thuế bán hàng. Tới quầy, máy mới cộng thuế vào. {{tax}} là thuế, và {{plus_tax|cộng thêm thuế}} nghĩa là giá ấy chưa gồm thuế.",
         "Mức thuế mỗi nơi một khác. Ở Houston, nơi Lan sống, thuế là 8,25 phần trăm, nên món 10 đô thành 10 đô 83.",
         "Vì vậy khi thấy tổng tiền cao hơn nhãn một chút, bạn biết đó là thuế."),
    text("Nhãn giá thường",
         "Nhãn giá ghi số đô, dấu chấm, rồi số xu: [[$3.99]] đọc là {{p399}}.",
         "Nhiều giá kết thúc bằng 99 xu. Khi nhẩm, bạn cứ coi $3.99 là 4 đô."),
    text("each",
         "{{each}} nghĩa là mỗi cái. Nhãn [[$1.49|each]] đọc là {{each149|mỗi cái 1 đô 49}}. Mua hai cái thì bạn trả hai lần giá ấy."),
    text("2 for $5",
         "Nhãn [[2 for $5]] đọc là {{two_for_five|hai cái năm đô}}: mua hai cái thì tổng cộng là 5 đô."),
    text("SALE và 50% OFF",
         "[[SALE]] cho biết món ấy đang giảm giá: {{sale}}.",
         "[[50% OFF]] đọc là {{fifty_percent_off|giảm năm mươi phần trăm}}. {{percent}} là phần trăm. Giảm 50 phần trăm chính là half off bạn học ở bài 4.",
         "Với những nhãn này, bạn nghe kỹ số đứng trước percent: {{fifty_percent_off}} khác xa {{fifteen_percent_off|giảm mười lăm phần trăm}}."),
    text("Ba cách kiểm tra một con số",
         "Cách thứ nhất là nhắc lại con số với giọng lên ở cuối, như Lan: {{echo}} Nếu bạn nghe đúng, người kia nói Yes. Nếu sai, họ sẽ đọc lại.",
         "Cách thứ hai là nhìn màn hình ở quầy. Tổng tiền gần như luôn hiện trên đó, và bạn so số mình nghe với số mình thấy.",
         "Cách thứ ba là nhờ viết ra, bằng câu bạn học ở tuần 2: {{write_down|Chị viết ra giúp tôi được không?}}"),
])

L.say("t1083", "Your total is ten eighty-three.", "staff")
L.say("ten_plus_tax", "Ten dollars, plus tax.", "staff")
L.part("luyen", "Luyện", [
    choose("Nhãn này nghĩa là gì?", ["Mỗi cái giá 1 đô 49.", "Hai cái giá 1 đô 49.", "Giảm 1 đô 49."], 0, at=1, tag="$1.49|each",
           explain="each nghĩa là mỗi cái.", review=["w3-l6/each"]),
    choose("Bạn mua hai cái theo nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$2.98", "$1.49", "$3.49"], 0, at=2, tag="$1.49|each", row=True, tags=True,
           explain="Mỗi cái 1.49, hai cái là 2.98.", review=["w3-l6/each"]),
    choose("Nhãn này nghĩa là gì?", ["Mua hai cái thì tổng cộng 5 đô.", "Mỗi cái 5 đô.", "Mua hai cái thì giảm 5 đô."], 0, tag="2 for $5",
           explain="2 for $5: hai cái, tổng cộng 5 đô.", review=["w3-l6/two-for-five"]),
    choose("Một cái áo giá $20 có thêm nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$10", "$15", "$19.50"], 0, at=1, tag="50% OFF", row=True, tags=True,
           explain="Giảm 50 phần trăm là giảm một nửa: 20 đô còn 10 đô.", review=["w3-l6/fifty-percent-off", "w3-l4/half-off"]),
    choose("Nghe rồi chọn nhãn đúng.", ["50% OFF", "15% OFF"], 0, at=1, audio="fifty_percent_off", row=True, tags=True,
           explain="fifty percent off: fifty có đuôi ngắn, không có /n/.", review=["w3-l6/fifty-percent-off", "w3-l2/13-30"]),
    choose("Nghe rồi chọn nhãn đúng.", ["$1.49 each", "$1.94 each", "$149"], 0, audio="each149", row=True, tags=True,
           explain="one forty-nine each: mỗi cái 1 đô 49.", review=["w3-l6/each"]),
    choose("Nghe câu của người thu ngân. Câu ấy nghĩa là gì?", ["Mười đô, chưa gồm thuế.", "Mười đô, đã gồm thuế.", "Giảm mười đô."], 0, at=2, audio="ten_plus_tax",
           explain="plus tax: cộng thêm thuế, tức là giá ấy chưa gồm thuế.", review=["w3-l6/plus-tax", "w3-l6/tax"]),
    choose("Nhãn ghi $10 mà ở quầy báo $10.83. Lý do dễ gặp nhất là gì?", ["Quầy đã cộng thêm thuế.", "Món ấy đã hết giảm giá.", "Bạn đã lấy hai cái."], 0, at=1,
           explain="Giá trên nhãn thường chưa gồm thuế bán hàng.", review=["w3-l6/tax"]),
    choose("Bạn nghe được \"ten eighty-three\" mà chưa chắc. Bạn nói gì để kiểm tra lại?", ["Ten eighty-three?", "Yes, I do.", "You, too."], 0, at=2,
           explain="Bạn nhắc lại con số với giọng lên ở cuối.", review=["w3-l6/echo"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Chị viết ra giúp tôi được không?\"", ["write", "down", "Can", "it", "you"], ["Can", "you", "write", "it", "down"],
          "write_down", "Chị viết ra giúp tôi được không?", review=["w2-l6/write-down"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("echo", "Người thu ngân báo tổng tiền. Bạn nhắc lại con số để kiểm tra.", "echo", "Ten eighty-three?", ask="d1",
          focus="Nghe xem giọng bạn có lên ở cuối không."),
    speak("each", "Đọc nhãn giá này.", "each149", "one forty-nine each", tag="$1.49|each", focus="Nghe xem cuối each có âm /tʃ/ không."),
    speak("off", "Đọc nhãn giảm giá này.", "fifty_percent_off", "fifty percent off", tag="50% OFF", focus="Nghe xem cuối off có âm /f/, và cuối percent có âm /t/ không."),
    speak("write", "Bạn vẫn chưa chắc con số. Bạn nhờ người thu ngân viết ra.", "write_down", "Can you write it down?", focus="Nghe xem write it down có nối liền nhau không."),
])

L.part("viet", "Viết", [
    number("t1083", "10.83", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", review=["w3-l3/twelve-fifty"]),
    dictation("plus_tax", "plus tax", prompt="Nghe một cụm từ rồi gõ lại.", review=["w3-l6/plus-tax"]),
    dictation("fifty_percent_off", "fifty percent off", prompt="Nghe một cụm từ rồi gõ lại.", review=["w3-l6/fifty-percent-off"]),
])

for id, en, vi, a in [
    ("each", "each", "mỗi cái", "each"), ("two-for-five", "two for five dollars", "hai cái năm đô (nhãn 2 for $5)", "two_for_five"),
    ("sale", "sale", "đợt giảm giá; đang giảm giá", "sale"), ("fifty-percent-off", "fifty percent off", "giảm 50 phần trăm", "fifty_percent_off"),
    ("tax", "tax", "thuế", "tax"), ("plus-tax", "plus tax", "cộng thêm thuế (giá chưa gồm thuế)", "plus_tax"),
    ("echo", "Ten eighty-three?", "10 đô 83 ạ? (nhắc lại con số để kiểm tra)", "echo"),
]:
    L.card(id, en, vi, a)
L.save()
