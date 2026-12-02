import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w4-l3", "Mấy giờ mở cửa?",
    "Hết bài này, bạn hỏi được một nơi mở cửa và đóng cửa lúc mấy giờ, hiểu a.m. và p.m., và nghe ra giờ trong câu trả lời.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn gọi điện hoặc ghé một cửa hàng, hiệu thuốc hay thư viện gần nhà và hỏi What time do you close? Bạn nhắc lại giờ họ nói để kiểm tra, rồi cảm ơn.",
    canDo=["Hỏi What time do you open? và What time do you close?", "Hiểu a.m. là buổi sáng, p.m. là buổi chiều và tối.", "Hiểu from nine to five."],
)

dlg = L.dialogue("Gọi tới hiệu thuốc", [
    ("lan", "d1", "Hi. What time do you open?", [("Hi.", "chào chị."), ("What time", "mấy giờ"), ("do you open?", "bên chị mở cửa?")], "Chào chị. Bên chị mấy giờ mở cửa?"),
    ("staff", "d2", "We open at nine a.m.", [("We open", "chúng tôi mở cửa"), ("at nine a.m.", "lúc chín giờ sáng.")], "Chúng tôi mở cửa lúc chín giờ sáng."),
    ("lan", "d3", "And what time do you close?", [("And", "còn"), ("what time", "mấy giờ"), ("do you close?", "bên chị đóng cửa?")], "Còn mấy giờ thì đóng cửa?"),
    ("staff", "d4", "We close at five p.m.", [("We close", "chúng tôi đóng cửa"), ("at five p.m.", "lúc năm giờ chiều.")], "Chúng tôi đóng cửa lúc năm giờ chiều."),
    ("lan", "d5", "Nine to five. Thank you.", [("Nine to five.", "chín giờ tới năm giờ."), ("Thank you.", "cảm ơn chị.")], "Chín giờ tới năm giờ. Cảm ơn chị."),
    ("staff", "d6", "You're welcome.", [("You're welcome.", "không có gì.")], "Không có gì."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"

L.say("q_open", "What time do you open?", "lan", contour="fall")
L.say("q_close", "What time do you close?", "lan", contour="fall")
L.say("we_open", "We open at nine.", "staff", ipa="wiː ˈoʊpən æt nˈaɪn")
L.say("we_close", "We close at five.", "staff", ipa="wiː klˈoʊz æt fˈaɪv")
L.say("am", "a.m.", "lan", ipa="ˌeɪ ˈɛm.")
L.say("pm", "p.m.", "lan", ipa="pˌiː ˈɛm.")
L.say("nine_am", "nine a.m.", "lan", ipa="nˈaɪn ˌeɪ ˈɛm.")
L.say("five_pm", "five p.m.", "lan", ipa="fˈaɪv pˌiː ˈɛm.")
L.say("from_to", "from nine to five", "lan")
L.say("were_open", "We're open from nine to five.", "staff")
L.say("welcome", "You're welcome.", "staff", ipa="jʊɹ wˈɛlkəm")
L.audio["d6"]["ipa"] = "jʊɹ wˈɛlkəm"
L.audio["d2"]["ipa"] = "wiː ˈoʊpən æt nˈaɪn ˌeɪ ˈɛm"
L.audio["d4"]["ipa"] = "wiː klˈoʊz æt fˈaɪv pˌiː ˈɛm"
L.word("noon"); L.word("open"); L.word("close")

L.part("nghe", "Nghe", [
    text("Lan gọi điện hỏi giờ", "Lan cần mua thuốc nên gọi tới hiệu thuốc để hỏi giờ mở cửa. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Hỏi giờ mở cửa và đóng cửa",
         "{{open}} là mở cửa, {{close}} là đóng cửa. Bạn hỏi {{q_open|Bên chị mấy giờ mở cửa?}} và {{q_close|Bên chị mấy giờ đóng cửa?}}",
         "Chữ you ở đây chỉ cả cửa hàng. Người trả lời dùng we, nghĩa là chúng tôi: {{we_open|Chúng tôi mở cửa lúc chín giờ.}} {{we_close|Chúng tôi đóng cửa lúc năm giờ.}}",
         "Chữ s trong close đọc là /z/."),
    text("a.m. và p.m.",
         "Ở Mỹ người ta dùng đồng hồ 12 giờ, nên phải nói rõ buổi nào. {{am}} đi với giờ từ nửa đêm tới trước trưa. {{pm}} đi với giờ từ trưa tới trước nửa đêm.",
         "Hai từ này đọc như tên hai chữ cái: {{nine_am|chín giờ sáng}}, {{five_pm|năm giờ chiều}}.",
         "Bảy giờ tối, mà ở Việt Nam hay viết là 19:00, ở đây là 7 p.m."),
    text("noon",
         "Mười hai giờ trưa là 12 p.m., và thường được gọi là {{noon}}. Mười hai giờ đêm là 12 a.m., gọi là midnight.",
         "Hai mốc này dễ lẫn, nên khi cần chắc chắn bạn nói noon hoặc midnight."),
    text("at và giờ",
         "Trước một giờ cụ thể, bạn dùng at: at nine, at five p.m. Bạn đã gặp cụm này ở bài 1 với It's at seven forty-five."),
    text("from … to …",
         "Để nói cả khoảng giờ mở cửa, người ta dùng from … to …: {{from_to|từ chín giờ tới năm giờ}}.",
         "Câu đầy đủ là {{were_open|Chúng tôi mở cửa từ chín giờ tới năm giờ.}} Ở đây open là một từ tả tình trạng, nghĩa là đang mở."),
    text("You're welcome.",
         "Khi được cảm ơn, người ta đáp {{welcome|Không có gì.}}"),
])

# Giọng af_jessica thêm âm "s" sau âm mũi đứng trước dấu câu, nên phiên âm các câu này bỏ dấu chấm cuối.
L.say("c830", "We close at eight thirty p.m.", "staff", ipa="wiː klˈoʊz æt ˈeɪt θˈɜːɾi pˌiː ˈɛm")
L.say("o7", "We open at seven a.m.", "staff", ipa="wiː ˈoʊpən æt sˈɛvən ˌeɪ ˈɛm")
L.say("open106", "We're open from ten to six.", "staff")
L.say("c_noon", "We close at noon today.", "staff")
L.part("luyen", "Luyện", [
    choose("Nghe câu trả lời rồi chọn giờ đóng cửa.", ["8:30 PM", "8:30 AM", "8:13 PM"], 0, at=1, audio="c830", row=True, tags=True,
           explain="eight thirty p.m.: 8 giờ 30 tối.", review=["w4-l3/pm", "w4-l1/730"]),
    choose("Nghe câu trả lời rồi chọn giờ mở cửa.", ["7 AM", "7 PM", "11 AM"], 0, audio="o7", row=True, tags=True,
           explain="seven a.m.: 7 giờ sáng.", review=["w4-l3/am"]),
    choose("Nghe câu trả lời rồi chọn biển đúng.", ["10 AM – 6 PM", "10 AM – 4 PM", "6 AM – 10 PM"], 0, at=2, audio="open106", tags=True,
           explain="from ten to six: từ 10 giờ tới 6 giờ.", review=["w4-l3/from-to"]),
    choose("Bảy giờ tối viết thế nào?", ["7 p.m.", "7 a.m.", "19 p.m."], 0, at=1, row=True,
           explain="Buổi chiều và tối đi với p.m. Đồng hồ 12 giờ không có số 19.", review=["w4-l3/pm"]),
    choose("Noon là mấy giờ?", ["12 p.m., giữa trưa", "12 a.m., nửa đêm", "9 a.m."], 0,
           explain="noon là mười hai giờ trưa.", review=["w4-l3/noon"]),
    choose("Nghe câu của nhân viên. Hôm nay nơi ấy đóng cửa lúc mấy giờ?", ["Mười hai giờ trưa", "Chín giờ tối", "Mười hai giờ đêm"], 0, at=2, audio="c_noon",
           explain="We close at noon today: hôm nay đóng cửa lúc mười hai giờ trưa.", review=["w4-l3/noon", "w4-l2/today"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["We close at five.", "It's five dollars.", "Yes, I do."], 0, at=1, audio="q_close",
           explain="Câu hỏi về giờ đóng cửa, nên câu đáp là We close at rồi tới giờ.", review=["w4-l3/q-close"]),
    choose("Bạn muốn biết thư viện mở cửa lúc mấy giờ. Bạn hỏi câu nào?", ["What time do you open?", "What time is it?", "Do you have a bag?"], 0,
           explain="What time do you open? hỏi giờ mở cửa. What time is it? hỏi bây giờ là mấy giờ.", review=["w4-l3/q-open"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Bên chị mấy giờ đóng cửa?\"", ["do", "close", "What", "you", "time"], ["What", "time", "do", "you", "close"],
          "q_close", "Bên chị mấy giờ đóng cửa?", review=["w4-l3/q-close"]),
])

L.say("m_echo", "Nine to five. Thank you.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đóng vai người gọi điện. Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("open", "Hỏi giờ mở cửa.", "q_open", "What time do you open?", focus="Nghe xem cuối open có âm /n/, và giọng bạn có xuống ở cuối câu không."),
    speak("close", "Hỏi giờ đóng cửa.", "q_close", "What time do you close?", focus="Nghe xem cuối close có âm /z/ không."),
    speak("echo", "Nhân viên nói giờ đóng cửa. Bạn nhắc lại cả khoảng giờ rồi cảm ơn.", "m_echo", "Nine to five. Thank you.", ask="d4",
          focus="Nghe xem cuối nine có /n/, và cuối five có /v/ không."),
])

L.part("viet", "Viết", [
    clock("c830", "8:30", prompt="Nghe giờ đóng cửa rồi gõ lại bằng chữ số.", review=["w4-l1/730"]),
    dictation("q_close", "What time do you close?", review=["w4-l3/q-close"]),
    dictation("we_open", "We open at nine.", review=["w4-l3/we-open"]),
])

for id, en, vi, a in [
    ("q-open", "What time do you open?", "Bên bạn mấy giờ mở cửa?", "q_open"), ("q-close", "What time do you close?", "Bên bạn mấy giờ đóng cửa?", "q_close"),
    ("we-open", "We open at nine.", "Chúng tôi mở cửa lúc chín giờ.", "we_open"), ("we-close", "We close at five.", "Chúng tôi đóng cửa lúc năm giờ.", "we_close"),
    ("am", "a.m.", "buổi sáng (từ nửa đêm tới trước trưa)", "am"), ("pm", "p.m.", "buổi chiều, tối (từ trưa tới trước nửa đêm)", "pm"),
    ("noon", "noon", "mười hai giờ trưa", "noon"), ("from-to", "from nine to five", "từ chín giờ tới năm giờ", "from_to"),
    ("welcome", "You're welcome.", "Không có gì.", "welcome"),
]:
    L.card(id, en, vi, a)
L.save()
