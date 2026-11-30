import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l1", "Ôn tuần 1 đến 4",
    "Tuần này không có nội dung mới. Bài này ôn bốn tuần đầu: chào hỏi, đánh vần tên, số điện thoại, tên đồ vật, hỏi lại khi chưa hiểu, giá tiền và giờ giấc.",
    ["doc", "lan", "staff", "minh"],
    listenNote="Một đoạn hội thoại nghe ba lượt, và mười hai câu ôn",
    realTask="Hôm nay, bạn mở mục thẻ từ và ôn hết các thẻ đang tới hạn. Rồi bạn nói to, không nhìn giấy: tên mình, cách đánh vần họ của mình, số điện thoại của mình, và giờ lúc này.",
    canDo=["Theo được một cuộc trao đổi ở quầy đăng ký: tên, đánh vần, giấy tờ, tiền, giờ.", "Biết những điểm nào của tuần 1 đến tuần 4 còn cần ôn."],
)

dlg = L.dialogue("Đăng ký lớp học ở trung tâm cộng đồng", [
    ("staff", "r1", "Hello. What's your name?", [("Hello.", "chào chị."), ("What's", "là gì"), ("your name?", "tên chị?")], "Chào chị. Chị tên gì?"),
    ("lan", "r2", "My name is Lan Nguyen.", [("My name is", "tên tôi là"), ("Lan Nguyen.", "Lan Nguyễn.")], "Tên tôi là Lan Nguyễn."),
    ("staff", "r3", "Can you spell that?", [("Can you spell", "chị đánh vần"), ("that?", "tên đó được không?")], "Chị đánh vần giúp tôi được không?"),
    ("lan", "r4", "Nguyen. N, G, U, Y, E, N.", [("Nguyen.", "Nguyễn."), ("N, G, U, Y, E, N.", "N, G, U, Y, E, N.")], "Nguyễn. N, G, U, Y, E, N."),
    ("staff", "r5", "Thank you. Do you have an ID?", [("Thank you.", "cảm ơn chị."), ("Do you have", "chị có"), ("an ID?", "giấy tờ tuỳ thân không?")], "Cảm ơn chị. Chị có giấy tờ tuỳ thân không?"),
    ("lan", "r6", "Yes, I do. Here you go.", [("Yes, I do.", "có."), ("Here you go.", "của chị đây.")], "Có. Của chị đây."),
    ("staff", "r7", "The class is ten dollars.", [("The class", "lớp học"), ("is ten dollars.", "giá mười đô.")], "Lớp học giá mười đô."),
    ("lan", "r8", "Here's twenty. What time do you close?", [("Here's twenty.", "tôi gửi hai mươi đô."), ("What time", "mấy giờ"), ("do you close?", "ở đây đóng cửa?")], "Tôi gửi hai mươi đô. Mấy giờ ở đây đóng cửa?"),
    ("staff", "r9", "Your change is ten dollars. We close at eight thirty.", [("Your change", "tiền thối của chị"), ("is ten dollars.", "là mười đô."), ("We close", "chúng tôi đóng cửa"), ("at eight thirty.", "lúc tám rưỡi.")], "Tiền thối của chị là mười đô. Chúng tôi đóng cửa lúc tám rưỡi."),
])
L.audio["r1"]["contour"] = "fall"
L.audio["r3"]["contour"] = "rise"
L.audio["r5"]["contour"] = "rise"
L.audio["r5"]["ipa"] = "θˈæŋk juː. dˈuː juː hæv ɐn ˈaɪ.dˈiː.?"
L.audio["r4"] = {"text": "Nguyen. N, G, U, Y, E, N.", "voice": "af_bella", "spell": ["ŋwˈɪn.", "ˈɛn.", "dʒˈiː.", "jˈuː.", "wˈaɪ.", "iː.", "ˈɛn."], "gap": 0.4}

L.part("nghe", "Nghe", [
    text("Bốn tuần đầu trong một cuộc trao đổi", "Lan đăng ký một lớp học ở trung tâm cộng đồng. Mọi câu trong đoạn này đều thuộc tuần 1 đến tuần 4. Bạn nghe ba lượt như mọi bài."),
    *dlg,
])

L.audio["q_tran"] = {"text": "T, R, A, N.", "voice": "am_michael", "spell": ["tˈiː.", "ˈɑːɹ.", "ˈeɪ.", "ˈɛn."], "gap": 0.5}
L.audio["q_phone"] = {"text": "832-555-0174", "voice": "af_bella", "spell": ["ˈeɪt θɹˈiː tˈuː,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn sˈɛvən fˈɔːɹ."], "gap": 0.5}
L.say("q_how", "How are you?", "minh", contour="fall")
L.say("q_this", "What's this?", "minh", contour="fall")
L.say("q_where", "Where are you?", "minh", contour="fall")
L.say("q_mean", "What does total mean?", "lan", contour="fall")
L.say("p1750", "Your total is seventeen fifty.", "staff", teen=True)
L.say("t915", "It's nine fifteen.", "minh", teen=True)
L.say("q_open", "What time do you open?", "lan", contour="fall")
SIGN = "Mon–Fri   9 AM – 6 PM|Sat   10 AM – 2 PM|Sun   CLOSED"
L.part("onlai", "Ôn lại", [
    text("Mười hai câu của bốn tuần đầu", "App không chấm điểm phần này. Câu nào bạn chọn sai, thẻ từ liên quan được đưa lên đầu lịch ôn."),
    choose("Nghe câu chào rồi chọn câu đáp hợp với câu ấy.", ["Good, thanks. And you?", "My name is Lan.", "I'm from Vietnam."], 0, audio="q_how", explain="How are you? là lời chào hỏi thăm.", review=["w1-l1/how-are-you", "w1-l1/good-thanks"]),
    choose("Nghe một họ được đánh vần rồi chọn cách viết đúng.", ["TRAN", "TRAM", "TREN"], 0, at=1, audio="q_tran", row=True, explain="T, R, A, N.", review=["w1-l2/a", "w1-l3/n"]),
    number("q_phone", "832-555-0174", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w1-l6/phone-number"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's a key.", "I'm at home.", "Yes, I do."], 0, audio="q_this", explain="What's this? hỏi tên một vật.", review=["w2-l1/whats-this", "w2-l1/its-a"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's a bag.", "I'm at work.", "I'm fine."], 1, audio="q_where", explain="Where are you? hỏi bạn đang ở đâu.", review=["w2-l5/where-are-you", "w2-l5/at-work"]),
    choose("Bạn không nghe kịp một câu. Bạn nói gì?", ["Can you say that again?", "What's this?", "Here you go."], 0, at=2, explain="Can you say that again? nhờ người kia nói lại.", review=["w2-l6/say-again"]),
    choose("Nghe câu của người thu ngân rồi chọn số tiền đúng.", ["$17.50", "$70.50", "$17.15"], 0, audio="p1750", row=True, tags=True, explain="seventeen fifty: 17 đô 50.", review=["w3-l1/your-total", "w3-l2/13-30"]),
    choose("Một đôi giày giá $40 có nhãn này. Chưa tính thuế, bạn trả bao nhiêu?", ["$20", "$30", "$35"], 0, at=1, tag="HALF OFF", row=True, tags=True, explain="Half off là giảm một nửa: 40 đô còn 20 đô.", review=["w3-l4/half-off"]),
    choose("Nghe một câu nói giờ rồi chọn đồng hồ đúng.", ["9:50", "9:15"], 1, audio="t915", row=True, tags=True, explain="nine fifteen: fifteen có /n/ ở cuối và đuôi dài.", review=["w4-l4/715-750"]),
    choose("Tám giờ sáng viết thế nào?", ["8 a.m.", "8 p.m."], 0, row=True, explain="Buổi sáng đi với a.m.", review=["w4-l3/am"]),
    choose("Bạn nhìn biển rồi trả lời. Thứ Bảy nơi này đóng cửa lúc mấy giờ?", ["6 giờ chiều", "2 giờ chiều", "Cả ngày không mở"], 1, tag=SIGN, explain="Dòng Sat ghi 10 AM – 2 PM.", review=["w4-l5/sat"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's nine o'clock.", "We open at nine.", "It's nine dollars."], 1, audio="q_open", explain="What time do you open? hỏi giờ mở cửa.", review=["w4-l3/q-open", "w4-l3/we-open"]),
])

L.say("m_name", "My name is Lan Nguyen.", "lan")
L.say("q_spell", "Can you spell that?", "staff", contour="rise")
L.say("q_id", "Do you have an ID?", "staff", contour="rise", ipa="dˈuː juː hæv ɐn ˈaɪ.dˈiː.?")
L.say("a_id", "Yes, I do. Here you go.", "lan")
L.say("q_phone_q", "What's your phone number?", "staff", contour="fall")
L.audio["a_phone"] = {"text": "713-555-0142", "voice": "af_heart", "spell": ["sˈɛvən wˈʌn θɹˈiː,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn fˈɔːɹ tˈuː."], "gap": 0.45}
L.say("q_time", "What time is it?", "minh", contour="fall")
L.say("a_time", "It's ten thirty.", "lan")
L.part("noi", "Nói", [
    text(None, "Ở ba câu đầu, bạn nói với thông tin thật của mình. Sau đó bạn đáp nhanh trong vai Lan."),
    speak("name", "Nói họ tên của bạn.", "m_name", "My name is [họ tên của bạn].", ask="r1", focus="Nghe xem name có âm /m/ ở cuối không.", check=False),
    speak("spell", "Nhân viên nhờ bạn đánh vần. Bạn đọc họ của mình, rồi đánh vần từng chữ cái.", "r4", "[họ của bạn]. [từng chữ cái]", ask="q_spell",
          focus="Nghe xem bạn có đọc đúng tên từng chữ cái không, nhất là A, E, I và G, J.", check=False),
    speak("phone", "Đọc số điện thoại của bạn thành ba nhóm.", "a_phone", "[ba số], [ba số], [bốn số]", ask="q_phone_q", focus="Nghe xem bạn có ngừng giữa các nhóm không.", check=False),
    quick("desk", ["Bây giờ bạn tập đáp ngay, trong vai Lan ở quầy đăng ký. Lúc này là mười rưỡi."], [
        ("r1", "m_name", "My name is Lan Nguyen.", ["w1-l1/my-name-is"]),
        ("q_id", "a_id", "Yes, I do. Here you go.", ["w2-l3/yes-i-do", "w2-l3/here-you-go"]),
        ("q_time", "a_time", "It's ten thirty.", ["w4-l1/its-730"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("r3", "Can you spell that?", review=["w1-l2/spell-that"]),
    dictation("r8x", "What time do you close?", review=["w4-l3/q-close"]),
    number("p1750", "17.50", prompt="Nghe câu của người thu ngân rồi gõ lại số tiền bằng chữ số.", review=["w3-l1/your-total"]),
])
L.say("r8x", "What time do you close?", "lan", contour="fall")

L.card("class-ten", "The class is ten dollars.", "Lớp học giá mười đô.", "r7")
L.save()
