import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w3-l7", "Ôn tuần và thử ngoài đời",
    "Bài này thêm ba câu mới quanh những gì bạn đã học. Bạn ôn cả tuần qua một lần đi mua ô, làm một bài kiểm tra nhỏ, rồi tự đánh giá và đặt mục tiêu cho tuần sau.",
    ["doc", "lan", "minh", "staff"],
    listenNote="Một đoạn hội thoại ở cửa hàng nghe ba lượt, và một bài kiểm tra nhỏ mười câu",
    realTask="Tuần này, bạn chọn một trong hai việc. Một là mua một món nhỏ và làm trọn việc trả tiền bằng tiếng Anh: nghe tổng tiền, nhắc lại con số, trả lời Cash or card?, rồi đáp lời chào. Hai là đọc to mười nhãn giá trong một cửa hàng hay trên một tờ quảng cáo.",
    canDo=["Làm trọn việc trả tiền ở quầy bằng tiếng Anh.", "Biết những phần nào của tuần 3 còn cần ôn.", "Chọn một việc muốn làm được trong tuần sau."],
)

dlg = L.dialogue("Mua một cái ô", [
    ("minh", "r1", "Nice umbrella! Is it half off?", [("Nice umbrella!", "ô đẹp đấy!"), ("Is it", "nó có đang"), ("half off?", "giảm nửa giá không?")], "Ô đẹp đấy! Nó có đang giảm nửa giá không?"),
    ("lan", "r2", "Yes, it is. It's fifteen dollars.", [("Yes,", "có,"), ("it is.", "đúng vậy."), ("It's", "giá là"), ("fifteen dollars.", "mười lăm đô.")], "Có. Giá là mười lăm đô."),
    ("staff", "r3", "Hi. Your total is sixteen twenty-four.", [("Hi.", "chào chị."), ("Your total", "tổng cộng của chị"), ("is", "là"), ("sixteen twenty-four.", "16 đô 24.")], "Chào chị. Tổng cộng của chị là 16 đô 24."),
    ("lan", "r4", "Sorry? Sixteen or sixty?", [("Sorry?", "chị nói gì cơ?"), ("Sixteen", "mười sáu"), ("or", "hay"), ("sixty?", "sáu mươi?")], "Chị nói gì cơ? Mười sáu hay sáu mươi?"),
    ("staff", "r5", "Sixteen. Sixteen twenty-four. Fifteen dollars, plus tax.", [("Sixteen.", "mười sáu."), ("Sixteen twenty-four.", "16 đô 24."), ("Fifteen dollars,", "mười lăm đô,"), ("plus tax.", "cộng thêm thuế.")], "Mười sáu. 16 đô 24. Mười lăm đô, cộng thêm thuế."),
    ("lan", "r6", "OK. Here's twenty.", [("OK.", "vâng."), ("Here's", "đây là"), ("twenty.", "hai mươi đô.")], "Vâng. Tôi gửi hai mươi đô."),
    ("staff", "r7", "Your change is three seventy-six. Have a nice day!", [("Your change", "tiền thối của chị"), ("is", "là"), ("three seventy-six.", "3 đô 76."), ("Have", "chúc chị có"), ("a nice day!", "một ngày tốt lành!")], "Tiền thối của chị là 3 đô 76. Chúc chị một ngày tốt lành!"),
    ("lan", "r8", "Thanks. You, too.", [("Thanks.", "cảm ơn."), ("You, too.", "chị cũng vậy nhé.")], "Cảm ơn. Chị cũng vậy nhé."),
])
L.audio["r1"]["contour"] = "rise"
L.audio["r4"]["ipa"] = "sˈɑːɹi? sˌɪkstˈiːn ɔːɹ sˈɪksti?"
L.audio["r5"]["ipa"] = "sˌɪkstˈiːn. sˈɪkstiːn twˈɛntifˈɔːɹ. fˈɪftiːn dˈɑːlɚz, plˈʌs tˈæks."

L.say("is_it_half_off", "Is it half off?", "minh", contour="rise")
L.say("yes_it_is", "Yes, it is.", "lan")
L.say("ask_16", "Sixteen or sixty?", "lan", ipa="sˌɪkstˈiːn ɔːɹ sˈɪksti?")
L.part("nghe", "Nghe", [
    text("Lan mua ô", "Bài này ôn lại cả tuần qua một lần đi mua đồ. Lan và Minh xem một cái ô đang giảm giá, rồi Lan ra quầy trả tiền. Bạn nghe đoạn hội thoại ba lượt như mọi bài."),
    *dlg,
    text("Hai câu ghép từ cái đã học",
         "Minh hỏi {{is_it_half_off|Nó có đang giảm nửa giá không?}} Đây là khuôn Is it…? của tuần 2, ghép với half off của bài 4. Lan đáp {{yes_it_is|Có.}}",
         "Ở quầy, Lan hỏi lại {{ask_16|Mười sáu hay sáu mươi?}}, theo đúng cách của Fifteen or fifty? và Seventeen or seventy?"),
])

for w in ("thirteen", "thirty", "sixteen", "sixty", "half", "have"):
    L.word(w, vary=True)
L.say("p1999", "nineteen ninety-nine", "staff")
L.say("p305", "three oh five", "staff")
L.say("cash_or_card", "Cash or card?", "staff")
L.say("nice_day", "Have a nice day!", "staff")
L.say("c376", "Your change is three seventy-six.", "staff")
L.part("onlai", "Ôn lại", [
    text("Kiểm tra nhỏ", "Phần này có mười câu, ôn lại bài 1 đến bài 6. App không chấm điểm. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn để bạn gặp lại sớm."),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["13", "30"], 1, audio="thirty", row=True, vary=True, explain="thirty là 30: đuôi ngắn, không có /n/.", review=["w3-l2/30", "w3-l2/13-30"]),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["16", "60"], 0, audio="sixteen", row=True, vary=True, explain="sixteen là 16: có âm /n/ ở cuối và đuôi dài.", review=["w3-l1/16", "w3-l2/13-30"]),
    choose("Nghe một giá tiền rồi chọn nhãn đúng.", ["$19.99", "$90.99", "$19.90"], 0, at=1, audio="p1999", row=True, tags=True, explain="nineteen ninety-nine: 19 đô và 99 xu.", review=["w3-l3/twelve-fifty", "w3-l3/99"]),
    choose("Nghe một giá tiền rồi chọn nhãn đúng.", ["$3.50", "$3.05"], 1, audio="p305", row=True, tags=True, explain="three oh five: số xu nhỏ hơn 10 nên có oh ở giữa.", review=["w3-l3/oh-five"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["half", "have"], 0, audio="half", row=True, vary=True, explain="half kết thúc bằng /f/: chỉ có hơi, không rung.", review=["w3-l4/half"]),
    choose("Nghe câu hỏi của người thu ngân rồi chọn câu đáp hợp với câu ấy.", ["Cash, please.", "Yes, it is.", "You, too."], 0, at=2, audio="cash_or_card",
           explain="Cash or card? hỏi bạn trả bằng tiền mặt hay thẻ.", review=["w3-l5/cash-or-card"]),
    choose("Nghe câu của người thu ngân rồi chọn câu đáp hợp với câu ấy.", ["Thanks. You, too.", "Yes, I do.", "Here's twenty."], 0, audio="nice_day",
           explain="Have a nice day! là lời chúc khi chia tay. Bạn cảm ơn và chúc lại.", review=["w3-l1/nice-day", "w3-l1/you-too"]),
    choose("Bạn mua hai cái theo nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$5", "$10", "$2.50"], 0, at=1, tag="2 for $5", row=True, tags=True,
           explain="2 for $5: hai cái, tổng cộng 5 đô.", review=["w3-l6/two-for-five"]),
    choose("Cái ô có nhãn $15 mà ở quầy Lan trả $16.24. Vì sao?", ["Quầy đã cộng thêm thuế.", "Cái ô đã hết giảm giá.", "Lan mua hai cái ô."], 0, at=2,
           explain="Fifteen dollars, plus tax: giá trên nhãn chưa gồm thuế.", review=["w3-l6/plus-tax", "w3-l6/tax"]),
    number("c376", "3.76", prompt="Nghe số tiền thối rồi gõ lại bằng chữ số.", review=["w3-l5/your-change", "w3-l3/twelve-fifty"]),
])

L.say("m_here", "OK. Here's twenty.", "lan")
L.say("card_please", "Card, please.", "lan")
L.say("a_nice", "Thanks. You, too.", "lan")
L.say("q_need_bag", "Do you need a bag?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.say("q_total", "Your total is twelve fifty.", "staff")
L.say("a_total", "Twelve fifty. Here you go.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đóng vai Lan ở quầy tính tiền. Bạn nghe người thu ngân rồi thu âm câu của mình."),
    speak("ask", "Người thu ngân báo tổng tiền mà bạn chưa chắc. Bạn hỏi lại: mười sáu hay sáu mươi?", "ask_16", "Sixteen or sixty?", ask="r3",
          focus="Nghe xem sixteen của bạn có âm /n/ ở cuối, còn sixty thì không."),
    speak("pay", "Người thu ngân nhắc lại tổng tiền. Bạn đưa một tờ hai mươi đô.", "m_here", "OK. Here's twenty.", ask="r5",
          focus="Nghe xem cuối Here's có âm /z/ không."),
    quick("register", ["Bây giờ bạn tập đáp ngay. Bạn đang ở quầy tính tiền với cái ô giảm nửa giá, và bạn trả bằng thẻ. Minh và người thu ngân nói theo thứ tự bất kỳ.",
                       "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("is_it_half_off", "yes_it_is", "Yes, it is.", ["w3-l7/is-it-half-off"]),
        ("q_total", "a_total", "Twelve fifty. Here you go.", ["w3-l3/twelve-fifty"]),
        ("cash_or_card", "card_please", "Card, please.", ["w3-l5/card-please"]),
        ("nice_day", "a_nice", "Thanks. You, too.", ["w3-l1/you-too"]),
        ("q_need_bag", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị có cần túi không?\" Bạn chưa học từ need, nên hỏi lại là cách đáp đúng."),
    ]),
    {"type": "compare", "prompt": "So với đầu tuần", "first": "w3-l1/pay", "latest": "w3-l7/pay", "firstLabel": "Bản thu ở bài 1: Twelve dollars. Here you go.", "latestLabel": "Bản thu hôm nay",
     "body": ["Bạn nghe bản thu câu trả tiền ở bài 1, rồi nghe bản vừa thu. Để ý xem con số trong bản hôm nay có rõ hơn không, và các âm cuối có đủ không."]},
])

L.part("viet", "Viết", [
    {"type": "cloze", "id": "store", "prompt": "Nghe lại đoạn hội thoại rồi gõ những chữ còn trống.", "review": ["w3-l5/your-change", "w3-l4/half-off"], "lines": [
        {"speaker": "minh", "audio": "r1", "text": "Nice umbrella! Is it [[1:half]] [[2:off]]?"},
        {"speaker": "lan", "audio": "r2", "text": "Yes, it is. It's [[1:fifteen]] dollars."},
        {"speaker": "staff", "audio": "r3", "text": "Hi. Your [[1:total]] is sixteen [[2:twenty-four]]."},
        {"speaker": "lan", "audio": "r4", "text": "Sorry? [[2:Sixteen]] or [[1:sixty]]?"},
        {"speaker": "staff", "audio": "r5", "text": "Sixteen. Sixteen twenty-four. Fifteen [[2:dollars]], plus [[1:tax]]."},
        {"speaker": "lan", "audio": "r6", "text": "OK. Here's [[1:twenty]]."},
        {"speaker": "staff", "audio": "r7", "text": "Your [[1:change]] is three [[2:seventy-six]]. Have a nice day!"},
        {"speaker": "lan", "audio": "r8", "text": "Thanks. You, [[2:too]]."},
    ]},
])

VOA = "https://learningenglish.voanews.com/a/lets-learn-english-lesson-23-what-do-you-want/3413753.html"
L.part("tongket", "Tổng kết", [
    {"type": "checklist", "id": "week3", "prompt": "Bạn đánh dấu những việc đã làm được",
     "note": "Không ai chấm phần này. Việc nào chưa đánh dấu được, bạn ôn lại bài có việc ấy.",
     "items": ["Tôi đếm được từ 1 đến 100.", "Tôi nghe ra thirteen với thirty, và hỏi lại được khi chưa chắc.",
               "Tôi nghe ra một giá tiền đọc gọn, như twelve fifty.", "Tôi trả lời được Cash or card? và nghe được tiền thối.",
               "Tôi đọc đủ âm /f/ cuối của half và off."]},
    {"type": "goal", "key": "w3", "week": 3, "showGoal": "w2", "prompt": "Mục tiêu tuần sau",
     "body": ["Bạn chọn một việc muốn làm được bằng tiếng Anh trong tuần tới, rồi gõ vào ô dưới đây.",
              "Nếu giờ học của tuần này chưa hợp, bạn ghi luôn giờ học mới vào ô."],
     "label": "Mục tiêu và giờ học của bạn cho tuần sau", "placeholder": "Ví dụ: nói được hôm nay là thứ mấy; học lúc 8 giờ tối ở bàn ăn"},
    text("Nghe thêm",
         "Nếu còn thời gian, bạn xem một bài của VOA Learning English có cảnh mua đồ ăn, trả tiền và nhận tiền thối: [Let's Learn English, Lesson 23: What Do You Want?](" + VOA + ")",
         "Bài ấy dài hơn và có nhiều từ bạn chưa học. Bạn chỉ cần nghe ra các con số và từ change. Liên kết mở trang của VOA và cần có mạng."),
])

for id, en, vi, a in [
    ("is-it-half-off", "Is it half off?", "Nó có đang giảm nửa giá không?", "is_it_half_off"),
    ("sixteen-or-sixty", "Sixteen or sixty?", "Mười sáu hay sáu mươi?", "ask_16"),
    ("need-a-bag", "Do you need a bag?", "Bạn có cần túi không?", "q_need_bag"),
]:
    L.card(id, en, vi, a)
L.save()
