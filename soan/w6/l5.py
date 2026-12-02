import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w6-l5", "Gọi cấp cứu 911",
    "Hết bài này, bạn biết nói gì trong nửa phút đầu của một cuộc gọi 911: địa chỉ của mình, I need help, loại trợ giúp cần, và Vietnamese, please để xin thông dịch viên.",
    ["lan", "dispatcher"],
    realTask="Hôm nay, bạn viết địa chỉ nhà mình bằng tiếng Anh lên một tấm thẻ và dán cạnh cửa hoặc để trong ví. Bạn tập nói to ba câu của bài này, nhưng không gọi 911 để tập: số này chỉ dùng khi có việc khẩn cấp thật.",
    canDo=["Nói địa chỉ của mình khi tổng đài 911 hỏi.", "Nói I need help. và loại trợ giúp cần: police, fire, an ambulance.", "Xin thông dịch viên bằng Vietnamese, please."],
)

dlg = L.dialogue("Cuộc gọi 911", [
    ("dispatcher", "d1", "Nine one one. What's the address of your emergency?", [("Nine one one.", "911 xin nghe."), ("What's the address", "địa chỉ ở đâu"), ("of your emergency?", "nơi xảy ra việc khẩn cấp?")], "911 xin nghe. Việc khẩn cấp xảy ra ở địa chỉ nào?"),
    ("lan", "d2", "Twenty-five Oak Street, Apartment three.", [("Twenty-five Oak Street,", "số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Số 25 đường Oak, căn hộ số 3."),
    ("dispatcher", "d3", "OK. What's your emergency?", [("OK.", "vâng."), ("What's", "là gì"), ("your emergency?", "việc khẩn cấp của chị?")], "Vâng. Chị gặp việc gì?"),
    ("lan", "d4", "I need help. I need an ambulance. Vietnamese, please.", [("I need help.", "tôi cần giúp đỡ."), ("I need", "tôi cần"), ("an ambulance.", "xe cấp cứu."), ("Vietnamese,", "tiếng Việt,"), ("please.", "làm ơn.")], "Tôi cần giúp đỡ. Tôi cần xe cấp cứu. Cho tôi nói tiếng Việt."),
    ("dispatcher", "d5", "OK. Stay on the line.", [("OK.", "vâng."), ("Stay", "chị giữ"), ("on the line.", "máy nhé.")], "Vâng. Chị giữ máy nhé."),
    ("lan", "d6", "OK.", [("OK.", "vâng.")], "Vâng."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"

L.say("nine_one_one", "nine one one", "lan")
L.say("emergency", "emergency", "lan")
L.say("q_addr", "What's the address of your emergency?", "dispatcher", contour="fall")
L.say("q_what", "What's your emergency?", "dispatcher", contour="fall")
L.say("help", "I need help.", "lan")
L.say("ambulance", "I need an ambulance.", "lan")
L.say("police", "I need the police.", "lan")
L.say("fire", "Fire!", "lan")
L.say("vietnamese", "Vietnamese, please.", "lan")
L.say("stay", "Stay on the line.", "dispatcher")
L.say("my_address", "My address is twenty-five Oak Street.", "lan")
L.say("w_ambulance", "an ambulance", "lan")
L.say("w_police", "the police", "lan")

L.part("nghe", "Nghe", [
    text("Một cuộc gọi bạn mong không bao giờ phải gọi", "Bài này chuẩn bị cho một tình huống hiếm gặp nhưng quan trọng. Trong đoạn hội thoại, Lan gọi 911 vì có người trong nhà cần cấp cứu. Bạn nghe ba lượt.",
         "Người nhận cuộc gọi nói nhanh và hỏi ngắn. Bạn không cần hiểu hết; bạn cần nói được ba điều."),
    *dlg,
])

L.part("hoc", "Học", [
    text("911",
         "Ở Mỹ, số gọi cảnh sát, cứu hỏa và cấp cứu là một số chung, đọc từng chữ số: {{nine_one_one}}. Cuộc gọi miễn phí, từ điện thoại nào cũng gọi được.",
         "{{emergency|việc khẩn cấp}} là việc nguy hiểm tới người hoặc tài sản ngay lúc này, như có người bất tỉnh, có cháy, hay có trộm đang ở trong nhà. Số này chỉ dùng cho những việc như vậy."),
    text("Điều thứ nhất: địa chỉ",
         "Câu hỏi đầu tiên thường là về nơi cần giúp: {{q_addr|Việc khẩn cấp xảy ra ở địa chỉ nào?}} Có nơi hỏi ngắn hơn, Where is your emergency?",
         "Bạn nói ngay địa chỉ đã tập ở bài 1 và bài 4: {{d2}} Nếu cuộc gọi bị ngắt, họ vẫn biết phải tới đâu. Bạn cũng có thể nói {{my_address|Địa chỉ của tôi là số 25 đường Oak.}}"),
    text("Điều thứ hai: bạn cần gì",
         "Họ hỏi tiếp {{q_what|Chị gặp việc gì?}} Câu ngắn nhất và đủ dùng là {{help|Tôi cần giúp đỡ.}}",
         "Nếu nói được thêm, bạn nói loại trợ giúp. Có người bệnh hoặc bị thương: {{ambulance|Tôi cần xe cấp cứu.}} Có trộm cướp hay đánh nhau: {{police|Tôi cần cảnh sát.}} Có cháy: {{fire|Cháy!}}",
         "Ở tuần 1 bạn đã học I need a doctor. Khuôn I need… hôm nay là khuôn ấy."),
    text("Điều thứ ba: xin thông dịch viên",
         "Bạn nói tên thứ tiếng của mình bằng tiếng Anh: {{vietnamese|Cho tôi nói tiếng Việt.}} Tổng đài 911 có dịch vụ thông dịch qua điện thoại và sẽ nối một thông dịch viên vào cuộc gọi.",
         "Trong lúc chờ nối máy, bạn có thể nghe tiếng lách cách hoặc tiếng chuông, và phải đợi một lúc. Đó là chuyện bình thường."),
    text("Không cúp máy",
         "{{stay|Chị giữ máy nhé.}} nghĩa là bạn đừng cúp máy. Bạn chỉ cúp máy khi người ở tổng đài bảo cúp.",
         "Nếu bạn lỡ bấm nhầm 911, bạn cũng đừng cúp máy. Bạn ở lại và nói đó là nhầm, nếu không họ sẽ phải gọi lại để kiểm tra."),
    text("Nguồn của bài này",
         "Các lời khuyên trên theo hướng dẫn công khai của trung tâm 911 thành phố Portland và thành phố Minneapolis: nói tên thứ tiếng của mình bằng tiếng Anh, cố nói loại trợ giúp cần và địa chỉ, và giữ máy cho tới khi tổng đài kết thúc cuộc gọi.",
         "Mỗi nơi có thể hỏi theo thứ tự hơi khác. Ba điều bạn chuẩn bị thì nơi nào cũng cần."),
])

L.part("luyen", "Luyện", [
    choose("Nghe câu hỏi của tổng đài rồi chọn câu đáp hợp với câu ấy.", ["Twenty-five Oak Street, Apartment three.", "I need help.", "Vietnamese, please."], 0, audio="q_addr",
           explain="Câu hỏi có từ address: họ hỏi địa chỉ nơi cần giúp.", review=["w6-l5/q-addr", "w6-l1/i-live-at"]),
    choose("Nghe câu hỏi của tổng đài rồi chọn câu đáp hợp với câu ấy.", ["Houston, Texas.", "I need an ambulance.", "Yes, I do."], 1, audio="q_what",
           explain="What's your emergency? hỏi bạn gặp việc gì.", review=["w6-l5/q-what", "w6-l5/ambulance"]),
    choose("Chồng bạn ngã và không dậy được. Bạn nói câu nào với 911?", ["I need the police.", "Fire!", "I need an ambulance."], 2,
           explain="Có người bị thương hay bị bệnh nặng thì cần xe cấp cứu: an ambulance.", review=["w6-l5/ambulance"]),
    choose("Bạn thấy khói và lửa trong bếp nhà hàng xóm. Bạn nói gì với 911?", ["Fire!", "I need a doctor.", "Stay on the line."], 0,
           explain="Fire nghĩa là lửa, đám cháy.", review=["w6-l5/fire"]),
    choose("Có người lạ đang cạy cửa nhà bạn. Bạn nói câu nào với 911?", ["I need an ambulance.", "I need the police.", "Vietnamese, please."], 1,
           explain="Trộm cướp là việc của cảnh sát: the police.", review=["w6-l5/police"]),
    choose("Bạn không hiểu người ở tổng đài nói gì. Bạn nói câu nào để có người nói tiếng Việt?", ["Vietnamese, please.", "I'm from Vietnam.", "Sorry?"], 0, at=1,
           explain="Bạn nói tên thứ tiếng của mình bằng tiếng Anh, và tổng đài sẽ nối thông dịch viên.", review=["w6-l5/vietnamese"]),
    choose("Nghe câu của tổng đài. Bạn nên làm gì?", ["Giữ máy, không cúp.", "Cúp máy và chờ họ gọi lại.", "Đọc lại số điện thoại."], 0, audio="stay",
           explain="Stay on the line: bạn giữ máy.", review=["w6-l5/stay"]),
    choose("Việc nào nên gọi 911?", ["Hỏi giờ mở cửa của hiệu thuốc.", "Một người bất tỉnh, gọi không dậy.", "Đặt lịch khám bác sĩ."], 1,
           explain="911 chỉ dùng cho việc nguy hiểm ngay lúc này.", review=["w6-l5/emergency"]),
    choose("Bạn lỡ bấm nhầm 911. Bạn nên làm gì?", ["Cúp máy ngay.", "Ở lại và nói đó là nhầm.", "Tắt điện thoại."], 1,
           explain="Nếu bạn cúp máy, tổng đài phải gọi lại để kiểm tra. Bạn ở lại và nói đó là nhầm.", review=["w6-l5/stay"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Tôi cần xe cấp cứu.\"", ["an", "need", "ambulance", "I"], ["I", "need", "an", "ambulance"], "ambulance", "Tôi cần xe cấp cứu.", review=["w6-l5/ambulance"]),
])

L.say("m_addr", "Twenty-five Oak Street, Apartment three.", "lan")
L.say("q_name", "What's your name?", "dispatcher", contour="fall")
L.say("a_name", "Lan Nguyen.", "lan")
L.say("help_amb", "I need help. I need an ambulance.", "lan")
L.say("q_phone", "What's your phone number?", "dispatcher", contour="fall")
L.audio["a_phone"] = {"text": "Seven one three, five five five, oh one four two.", "voice": "af_bella", "spell": ["sˈɛvən wˈʌn θɹˈiː,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn fˈɔːɹ tˈuː."], "gap": 0.4}
L.say("q_breathing", "Is he breathing?", "dispatcher", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn tập ba điều cần nói, với địa chỉ thật của mình. Bạn tập cho tới khi nói được mà không cần nhìn giấy."),
    speak("addr", "Tổng đài hỏi địa chỉ. Bạn nói địa chỉ của mình.", "m_addr", "[số nhà] [tên đường], [số căn hộ].", ask="q_addr", focus="Nghe xem bạn có nói rõ từng phần và ngừng giữa các phần không.", check=False),
    speak("help", "Tổng đài hỏi bạn gặp việc gì. Bạn nói bạn cần giúp đỡ và cần xe cấp cứu.", "help_amb", "I need help. I need an ambulance.", ask="q_what", focus="Nghe xem cuối help có âm /p/, và ambulance có nhấn ở âm tiết đầu không."),
    speak("viet", "Xin thông dịch viên tiếng Việt.", "vietnamese", "Vietnamese, please.", focus="Nghe xem Vietnamese có nhấn ở âm tiết cuối, và cuối từ có âm /z/ không.", check=False),
    quick("call", ["Bây giờ bạn tập đáp ngay, trong vai Lan Nguyen ở số 25 đường Oak, căn hộ số 3, số điện thoại 713-555-0142. Người ở tổng đài hỏi theo thứ tự bất kỳ.",
                   "Có một câu bạn chưa học. Trong một cuộc gọi thật, gặp câu không hiểu thì bạn nói Vietnamese, please."], [
        ("q_addr", "m_addr", "Twenty-five Oak Street, Apartment three.", ["w6-l5/q-addr"]),
        ("q_what", "help", "I need help.", ["w6-l5/help"]),
        ("q_name", "a_name", "Lan Nguyen.", ["w1-l3/whats-your-name"]),
        ("q_phone", "a_phone", "Seven one three, five five five, oh one four two.", ["w6-l4/phone"]),
        ("q_breathing", "vietnamese", "Vietnamese, please.", ["w6-l5/vietnamese"], "Câu này nghĩa là \"Anh ấy có còn thở không?\" Bạn chưa học câu này. Trong cuộc gọi 911, khi không hiểu, bạn xin thông dịch viên."),
    ]),
])

L.part("viet", "Viết", [
    dictation("help", "I need help.", review=["w6-l5/help"]),
    dictation("vietnamese", "Vietnamese, please.", review=["w6-l5/vietnamese"]),
    dictation("ambulance", "I need an ambulance.", review=["w6-l5/ambulance"]),
])

for id, en, vi, a in [
    ("emergency", "emergency", "việc khẩn cấp", "emergency"), ("q-addr", "What's the address of your emergency?", "Việc khẩn cấp xảy ra ở địa chỉ nào?", "q_addr"),
    ("q-what", "What's your emergency?", "Bạn gặp việc gì?", "q_what"), ("help", "I need help.", "Tôi cần giúp đỡ.", "help"),
    ("ambulance", "I need an ambulance.", "Tôi cần xe cấp cứu.", "ambulance"), ("police", "I need the police.", "Tôi cần cảnh sát.", "police"),
    ("fire", "Fire!", "Cháy!", "fire"), ("vietnamese", "Vietnamese, please.", "Cho tôi nói tiếng Việt. (xin thông dịch viên)", "vietnamese"),
    ("stay", "Stay on the line.", "Bạn giữ máy nhé.", "stay"),
]:
    L.card(id, en, vi, a)
L.save()
