import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w3-l5", "Trả tiền và nhận tiền thối",
    "Hết bài này, bạn trả lời được Cash or card?, đưa tiền với Here's twenty, và nghe ra số tiền thối.",
    ["lan", "staff"],
    realTask="Lần tới đi mua đồ, bạn nghe xem người thu ngân có hỏi Cash or card? không, và trả lời bằng tiếng Anh. Nếu trả tiền mặt, bạn nhẩm trước số tiền thối rồi nghe xem người thu ngân có nói đúng số ấy không.",
    canDo=["Trả lời Cash or card? bằng Cash hoặc Card, please.", "Đưa tiền với Here's twenty.", "Nghe ra tiền thối trong câu Your change is…", "Hỏi lại một con số: Seventeen or seventy?"],
)

dlg = L.dialogue("Tiền mặt hay thẻ", [
    ("staff", "d1", "Your total is seventeen fifty.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("seventeen fifty.", "17 đô 50.")], "Tổng cộng của chị là 17 đô 50."),
    ("lan", "d2", "Sorry? Seventeen or seventy?", [("Sorry?", "chị nói gì cơ?"), ("Seventeen", "mười bảy"), ("or", "hay"), ("seventy?", "bảy mươi?")], "Chị nói gì cơ? Mười bảy hay bảy mươi?"),
    ("staff", "d3", "Seventeen. Seventeen fifty. Cash or card?", [("Seventeen.", "mười bảy."), ("Seventeen fifty.", "17 đô 50."), ("Cash", "tiền mặt"), ("or card?", "hay thẻ?")], "Mười bảy. 17 đô 50. Chị trả tiền mặt hay thẻ?"),
    ("lan", "d4", "Cash. Here's twenty.", [("Cash.", "tiền mặt."), ("Here's", "đây là"), ("twenty.", "hai mươi đô.")], "Tiền mặt. Tôi gửi hai mươi đô."),
    ("staff", "d5", "Your change is two fifty. Here you go.", [("Your change", "tiền thối của chị"), ("is", "là"), ("two fifty.", "2 đô 50."), ("Here you go.", "của chị đây.")], "Tiền thối của chị là 2 đô 50. Của chị đây."),
    ("lan", "d6", "Thank you.", [("Thank you.", "cảm ơn chị.")], "Cảm ơn chị."),
])
# Trong câu hỏi lại và câu đáp, số có teen đứng riêng nên nhấn ở teen.
L.audio["d2"]["ipa"] = "sˈɑːɹi? sˌɛvəntˈiːn ɔːɹ sˈɛvənti?"
L.audio["d3"]["ipa"] = "sˌɛvəntˈiːn. sˈɛvəntˌiːn fˈɪfti. kˈæʃ ɔːɹ kˈɑːɹd?"

L.say("cash_or_card", "Cash or card?", "staff")
L.say("cash_or_card__2", "Cash or card?", "boss")
L.say("cash_or_card__3", "Cash or card?", "minh")
L.say("card_please", "Card, please.", "lan")
L.say("cash_please", "Cash, please.", "lan")
L.say("heres_twenty", "Here's twenty.", "lan")
L.say("your_change", "Your change is two fifty.", "staff")
L.say("ask_17", "Seventeen or seventy?", "lan", ipa="sˌɛvəntˈiːn ɔːɹ sˈɛvənti?")
L.word("cash"); L.word("card"); L.word("change")
L.word("seventeen", vary=True); L.word("seventy", vary=True)

L.part("nghe", "Nghe", [
    text("Lan trả tiền mặt", "Lan trả tiền ở quầy. Lần này người thu ngân hỏi Lan trả bằng gì, rồi đưa lại tiền thối. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Cash or card?",
         "{{cash_or_card|Tiền mặt hay thẻ?}} là câu người thu ngân hỏi để biết bạn trả bằng gì. {{cash}} là tiền mặt, {{card}} là thẻ.",
         "Bạn đáp bằng một trong hai từ ấy, và thêm please cho lịch sự: {{card_please|Thẻ ạ.}} hoặc {{cash_please|Tiền mặt ạ.}}"),
    text("Here's twenty.",
         "Khi đưa tiền, bạn nói Here's rồi tới số tiền mình đưa: {{heres_twenty|Tôi gửi hai mươi đô.}}",
         "Here's là dạng gọn của Here is. Trong câu này người ta thường bỏ chữ dollars, vì ai cũng hiểu đó là tiền."),
    text("change",
         "{{change}} ở quầy tính tiền nghĩa là tiền thối: {{your_change|Tiền thối của chị là 2 đô 50.}}",
         "Trong các tình huống khác, change còn có nghĩa là thay đổi. Ở quầy, bạn chỉ cần nghĩa tiền thối."),
    text("Nhẩm tiền thối",
         "Lan đưa 20 đô cho hóa đơn 17 đô 50, nên tiền thối là 2 đô 50.",
         "Khi đã nhẩm trước, bạn chỉ còn phải nghe xem người thu ngân có nói đúng con số ấy không. Như vậy dễ hơn nhiều so với nghe một số hoàn toàn lạ."),
    text("Hỏi lại một con số",
         "Khi chưa chắc mình nghe số nào, bạn đọc cả hai số ra và để người kia chọn: {{ask_17|Mười bảy hay bảy mươi?}}",
         "Đây là cách hỏi bạn đã gặp ở bài 2 với Fifteen or fifty? Người thu ngân sẽ nhắc lại đúng số, thường chậm và rõ hơn."),
])

L.say("t1750", "Your total is seventeen fifty.", "staff")
L.say("c350", "Your change is three fifty.", "staff")
L.say("c215", "Your change is two fifteen.", "staff")
L.part("luyen", "Luyện", [
    choose("Nghe câu hỏi của người thu ngân rồi chọn câu đáp hợp với câu ấy.", ["Card, please.", "Yes, I do.", "You, too."], 0, at=1, audio="cash_or_card", vary=True,
           explain="Cash or card? hỏi bạn trả bằng tiền mặt hay thẻ.", review=["w3-l5/cash-or-card", "w3-l5/card-please"]),
    choose("Nghe tổng tiền rồi chọn nhãn đúng.", ["$17.50", "$70.50", "$17.15"], 0, audio="t1750", row=True, tags=True,
           explain="seventeen fifty: 17 đô và 50 xu.", review=["w3-l3/twelve-fifty", "w3-l2/13-30"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["17", "70"], 1, audio="seventy", row=True, vary=True, explain="seventy là 70: đuôi ngắn, không có /n/.", review=["w3-l2/70", "w3-l2/13-30"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["17", "70"], 0, audio="seventeen", row=True, vary=True, explain="seventeen là 17: có âm /n/ ở cuối và đuôi dài.", review=["w3-l1/17", "w3-l2/13-30"]),
    choose("Tổng tiền là $17.50 và bạn đưa $20. Tiền thối là bao nhiêu?", ["$2.50", "$3.50", "$12.50"], 0, at=1, row=True, tags=True,
           explain="20 trừ 17.50 còn 2.50.", review=["w3-l5/change"]),
    choose("Nghe số tiền thối rồi chọn nhãn đúng.", ["$3.50", "$3.15", "$30.50"], 0, at=2, audio="c350", row=True, tags=True,
           explain="three fifty: 3 đô và 50 xu.", review=["w3-l5/your-change"]),
    choose("Nghe số tiền thối rồi chọn nhãn đúng.", ["$2.50", "$2.15"], 1, audio="c215", row=True, tags=True,
           explain="two fifteen: 2 đô và 15 xu. fifteen có âm /n/ ở cuối.", review=["w3-l5/your-change", "w3-l2/13-30"]),
    choose("Bạn nghe tổng tiền mà chưa chắc là 17 hay 70 đô. Bạn nói câu nào?", ["Seventeen or seventy?", "Cash or card?", "Here's twenty."], 0, at=1,
           explain="Bạn đọc cả hai số ra để người thu ngân chọn.", review=["w3-l5/seventeen-or-seventy"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Tiền thối của chị là 2 đô 50.\"", ["is", "two fifty", "Your", "change"], ["Your", "change", "is", "two fifty"],
          "your_change", "Tiền thối của chị là 2 đô 50.", review=["w3-l5/your-change"]),
])

L.say("q_bag", "Do you have a bag?", "staff", contour="rise")
L.say("yes_i_do", "Yes, I do.", "lan")
L.say("q_total15", "Your total is fifteen dollars.", "staff")
L.say("a_total15", "Fifteen dollars. Here you go.", "lan")
L.say("q_nice", "Have a nice day!", "staff")
L.say("a_nice", "Thanks. You, too.", "lan")
L.say("q_receipt", "Do you want a receipt?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn đóng vai người mua ở quầy tính tiền. Bạn nghe người thu ngân, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Người thu ngân báo tổng tiền mà bạn chưa chắc. Bạn hỏi lại: mười bảy hay bảy mươi?", "ask_17", "Seventeen or seventy?", ask="d1",
          focus="Nghe xem seventeen của bạn có âm /n/ ở cuối, còn seventy thì không."),
    speak("card", "Người thu ngân hỏi bạn trả bằng gì. Bạn trả bằng thẻ.", "card_please", "Card, please.", ask="cash_or_card",
          focus="Nghe xem cuối card có âm /d/, và cuối please có âm /z/ không."),
    speak("here", "Bạn trả tiền mặt và đưa một tờ hai mươi đô.", "heres_twenty", "Here's twenty.", focus="Nghe xem cuối Here's có âm /z/ không."),
    quick("register", ["Bây giờ bạn tập đáp ngay. Bạn đang ở quầy tính tiền, có mang túi, và trả bằng thẻ. Người thu ngân nói theo thứ tự bất kỳ.",
                       "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_bag", "yes_i_do", "Yes, I do.", ["w2-l3/yes-i-do"]),
        ("cash_or_card", "card_please", "Card, please.", ["w3-l5/card-please"]),
        ("q_total15", "a_total15", "Fifteen dollars. Here you go.", ["w3-l1/your-total"]),
        ("q_nice", "a_nice", "Thanks. You, too.", ["w3-l1/you-too"]),
        ("q_receipt", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị có lấy hóa đơn không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
])

NUM = "Nghe rồi gõ lại số tiền bằng chữ số."
L.part("viet", "Viết", [
    number("t1750", "17.50", prompt=NUM, review=["w3-l3/twelve-fifty"]),
    number("c215", "2.15", prompt=NUM, review=["w3-l5/your-change"]),
    dictation("cash_or_card", "Cash or card?", review=["w3-l5/cash-or-card"]),
    dictation("heres_twenty", "Here's twenty.", review=["w3-l5/heres-twenty"]),
])

for id, en, vi, a in [
    ("cash-or-card", "Cash or card?", "Tiền mặt hay thẻ?", "cash_or_card"), ("cash", "cash", "tiền mặt", "cash"),
    ("card-please", "Card, please.", "Thẻ ạ.", "card_please"), ("heres-twenty", "Here's twenty.", "Tôi gửi hai mươi đô.", "heres_twenty"),
    ("your-change", "Your change is…", "Tiền thối của bạn là…", "your_change"), ("change", "change", "tiền thối", "change"),
    ("seventeen-or-seventy", "Seventeen or seventy?", "Mười bảy hay bảy mươi?", "ask_17"),
]:
    L.card(id, en, vi, a)
L.save()
