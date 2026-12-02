import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w4-l6", "Ôn bốn tuần: nghe và đọc",
    "Bài này không có nội dung mới. Bạn nghe một đoạn hội thoại gom cả bốn tuần, rồi làm hai mươi câu ôn. Câu nào sai, thẻ từ liên quan được đưa lên đầu lịch ôn.",
    ["doc", "lan", "staff", "minh"],
    listenNote="Một đoạn hội thoại ở phòng khám nghe ba lượt, và hai mươi câu ôn",
    realTask="Hôm nay, bạn mở mục thẻ từ và ôn hết các thẻ đang tới hạn. Sau đó bạn chọn một bài trong bốn tuần mà bạn thấy khó nhất, và làm lại phần Luyện của bài ấy.",
    canDo=["Theo được một cuộc trao đổi ngắn ở quầy tiếp đón: tên, giờ hẹn, tiền.", "Biết những điểm nào của bốn tuần đầu còn cần ôn."],
)

dlg = L.dialogue("Ở phòng khám", [
    ("staff", "r1", "Hi. Do you have an appointment?", [("Hi.", "chào chị."), ("Do you have", "chị có"), ("an appointment?", "hẹn trước không?")], "Chào chị. Chị có hẹn trước không?"),
    ("lan", "r2", "Yes, I do. It's at ten fifteen.", [("Yes,", "có,"), ("I do.", "tôi có."), ("It's", "hẹn"), ("at ten fifteen.", "lúc mười giờ mười lăm.")], "Có. Hẹn lúc mười giờ mười lăm."),
    ("staff", "r3", "Can I have your last name, please?", [("Can I have", "cho tôi xin"), ("your last name,", "họ của chị,"), ("please?", "được không?")], "Chị cho tôi xin họ của chị được không?"),
    ("lan", "r4", "Nguyen. N, G, U, Y, E, N.", [("Nguyen.", "Nguyễn."), ("N, G, U, Y, E, N.", "N, G, U, Y, E, N.")], "Nguyễn. N, G, U, Y, E, N."),
    ("staff", "r5", "Thank you. Your total is twenty dollars. Cash or card?", [("Thank you.", "cảm ơn chị."), ("Your total", "tổng cộng của chị"), ("is", "là"), ("twenty dollars.", "hai mươi đô."), ("Cash", "tiền mặt"), ("or card?", "hay thẻ?")], "Cảm ơn chị. Tổng cộng là hai mươi đô. Chị trả tiền mặt hay thẻ?"),
    ("lan", "r6", "Card, please.", [("Card,", "thẻ"), ("please.", "ạ.")], "Thẻ ạ."),
    ("staff", "r7", "Thank you. Please sit. The doctor is late today.", [("Thank you.", "cảm ơn chị."), ("Please sit.", "mời chị ngồi."), ("The doctor", "bác sĩ"), ("is late", "tới trễ"), ("today.", "hôm nay.")], "Cảm ơn chị. Mời chị ngồi. Hôm nay bác sĩ tới trễ."),
    ("lan", "r8", "OK. Thank you.", [("OK.", "vâng."), ("Thank you.", "cảm ơn chị.")], "Vâng. Cảm ơn chị."),
])
L.audio["r1"]["contour"] = "rise"
L.audio["r3"]["contour"] = "rise"
L.audio["r2"]["ipa"] = teen_ipa("Yes, I do. It's at ten fifteen.")
# Câu đánh vần dùng lại đúng bản của tuần 1.
L.audio["r4"] = {"text": "Nguyen. N, G, U, Y, E, N.", "voice": "af_bella", "spell": ["ŋwˈɪn.", "ˈɛn.", "dʒˈiː.", "jˈuː.", "wˈaɪ.", "iː.", "ˈɛn."], "gap": 0.4}

L.part("nghe", "Nghe", [
    text("Bốn tuần trong một cuộc trao đổi", "Lan tới phòng khám. Ở quầy tiếp đón, Lan dùng lại những gì đã học trong bốn tuần: trả lời có hẹn hay không, nói giờ hẹn, đánh vần họ, và trả tiền. Bạn nghe đoạn hội thoại ba lượt.",
         "Có một câu ghép từ những từ bạn đã biết: The doctor is late today."),
    *dlg,
])

L.audio["q_dang"] = {"text": "D, A, N, G.", "voice": "am_michael", "spell": ["dˈiː.", "ˈeɪ.", "ˈɛn.", "dʒˈiː."], "gap": 0.5}
L.audio["q_phone"] = {"text": "346-555-0129", "voice": "am_michael", "spell": ["θɹˈiː fˈɔːɹ sˈɪks,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn tˈuː nˈaɪn."], "gap": 0.5}
for w in ("leave", "live", "bag", "back", "ship", "chip", "fourteen", "forty", "safe", "save", "late", "let"):
    L.word(w, vary=True)
L.say("q_from", "Where are you from?", "minh", contour="fall")
L.say("q_pen", "Do you have a pen?", "minh", contour="rise")
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("on12", "Ôn tuần 1 và 2", [
    text("Mười câu của tuần 1 và tuần 2", "App không chấm điểm phần này. Bạn làm thong thả, và nghe lại bao nhiêu lần cũng được."),
    choose("Nghe một họ được đánh vần rồi chọn cách viết đúng.", ["DANG", "DENG", "TANG"], 0, at=1, audio="q_dang", row=True, explain="D, A, N, G. Chữ A đọc là /eɪ/, chữ E đọc là /iː/.", review=["w1-l2/a", "w1-l2/d"]),
    choose("Nghe một số điện thoại rồi chọn số đúng.", ["346-555-0129", "346-555-0192", "364-555-0129"], 0, at=2, audio="q_phone", explain="three four six, five five five, oh one two nine.", review=["w1-l6/oh", "w1-l6/phone-number"]),
    choose(WORD, ["leave", "live"], 1, audio="live", row=True, vary=True, explain="live có âm /ɪ/ ngắn.", review=["w1-l4/live"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["I'm from Vietnam.", "I'm at work.", "Yes, I am."], 0, audio="q_from", explain="Where are you from? hỏi bạn là người nước nào, quê ở đâu.", review=["w1-l5/where-from", "w1-l5/im-from"]),
    choose("Chọn a hay an trước từ ID.", ["a", "an"], 1, row=True, explain="ID bắt đầu bằng một nguyên âm khi đọc: an ID.", review=["w2-l1/id"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["No, it isn't.", "No, I don't."], 1, audio="q_pen", row=True, explain="Câu hỏi mở bằng Do, nên câu đáp dùng do.", review=["w2-l3/no-i-dont"]),
    choose(WORD, ["bag", "back"], 0, audio="bag", row=True, vary=True, explain="bag có nguyên âm dài hơn và kết thúc bằng /ɡ/.", review=["w2-l2/bag"]),
    choose(WORD, ["ship", "chip"], 1, audio="chip", row=True, vary=True, explain="chip bắt đầu bằng /tʃ/, có một cú chặn ở đầu.", review=["w2-l4/chair"]),
    choose("Chọn in hay at: ___ work.", ["in", "at"], 1, row=True, explain="at work là cụm học thuộc: ở chỗ làm.", review=["w2-l5/at-work"]),
    choose("Bạn nghe rõ từ \"copay\" mà không biết nghĩa. Bạn hỏi câu nào?", ["Can you say that again?", "How do you say this in English?", "What does copay mean?"], 2,
           explain="What does … mean? hỏi nghĩa của một từ bạn vừa nghe.", review=["w2-l6/what-does-mean"]),
])

L.say("p999", "nine ninety-nine", "staff")
L.say("cash_or_card", "Cash or card?", "staff")
L.say("s640", "It's six forty.", "minh")
L.say("q_close", "What time do you close?", "lan", contour="fall")
SIGN = "Mon–Fri   8 AM – 5 PM|Sat   9 AM – 12 PM|Sun   CLOSED"
L.part("on34", "Ôn tuần 3 và 4", [
    text("Mười câu của tuần 3 và tuần 4", "Phần này ôn số, giá tiền và giờ."),
    choose("Nghe một số rồi chọn số bạn vừa nghe.", ["14", "40"], 0, audio="fourteen", row=True, vary=True, explain="fourteen là 14: có âm /n/ ở cuối và đuôi dài.", review=["w3-l2/13-30", "w3-l1/14"]),
    choose("Nghe một giá tiền rồi chọn nhãn đúng.", ["$9.99", "$19.99", "$9.90"], 0, at=1, audio="p999", row=True, tags=True, explain="nine ninety-nine: 9 đô và 99 xu.", review=["w3-l3/twelve-fifty"]),
    choose(WORD, ["safe", "save"], 0, audio="safe", row=True, vary=True, explain="safe kết thúc bằng /f/: chỉ có hơi, không rung.", review=["w3-l4/half"]),
    choose("Nghe câu hỏi của người thu ngân rồi chọn câu đáp hợp với câu ấy.", ["Yes, I do.", "Card, please.", "It's ten fifteen."], 1, audio="cash_or_card", explain="Cash or card? hỏi bạn trả bằng tiền mặt hay thẻ.", review=["w3-l5/cash-or-card"]),
    choose("Một cái túi giá $30 có thêm nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$15", "$25", "$30"], 0, tag="50% OFF", row=True, tags=True, explain="Giảm 50 phần trăm là giảm một nửa: 30 đô còn 15 đô.", review=["w3-l6/fifty-percent-off"]),
    choose("Nghe một câu nói giờ rồi chọn đồng hồ đúng.", ["6:14", "6:40"], 1, audio="s640", row=True, tags=True, explain="six forty: forty có đuôi ngắn, không có /n/.", review=["w4-l4/715-750"]),
    choose(WORD, ["late", "let"], 0, audio="late", row=True, vary=True, explain="late có âm /eɪ/: dài, và miệng khép dần lại.", review=["w4-l2/late"]),
    choose("Chín giờ tối viết thế nào?", ["9 a.m.", "9 p.m.", "21 p.m."], 1, row=True, explain="Buổi chiều và tối đi với p.m.", review=["w4-l3/pm"]),
    choose("Bạn nhìn biển rồi trả lời. Bây giờ là 2 giờ chiều thứ Bảy. Nơi này có mở cửa không?", ["Có", "Không"], 1, tag=SIGN, row=True,
           explain="Thứ Bảy nơi này chỉ mở tới 12 PM, tức là mười hai giờ trưa.", review=["w4-l5/sat", "w4-l3/noon"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's five o'clock.", "We close at five.", "It's five dollars."], 1, audio="q_close",
           explain="Câu hỏi về giờ đóng cửa, nên câu đáp là We close at rồi tới giờ.", review=["w4-l3/q-close", "w4-l3/we-close"]),
])

L.say("w_again", "Can you say that again?", "lan", contour="rise")
L.say("w_1750", "Your total is seventeen fifty.", "staff")
L.say("w_813", "It's eight thirteen.", "minh", teen=True)
L.say("w_late", "The doctor is late today.", "staff")
L.part("viet", "Viết", [
    dictation("w_again", "Can you say that again?", review=["w2-l6/say-again"]),
    number("w_1750", "17.50", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", review=["w3-l3/twelve-fifty", "w3-l2/13-30"]),
    clock("w_813", "8:13", review=["w4-l4/715-750"]),
    dictation("w_late", "The doctor is late today.", review=["w4-l2/late", "w4-l2/today"]),
])

L.card("doctor-late", "The doctor is late today.", "Hôm nay bác sĩ tới trễ.", "w_late")
L.card("at-1015", "It's at ten fifteen.", "Hẹn lúc mười giờ mười lăm.", "r2")
L.save()
