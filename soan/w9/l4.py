import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l4", "Giọng xuống ở cuối câu kể",
    "Hết bài này, bạn nghe ra một câu là câu kể hay câu hỏi nhờ giọng lên hay xuống ở cuối, và tự nói được câu kể với giọng đi xuống rõ ở từ cuối.",
    ["doc", "lan", "minh"],
    listenNote="Bốn cặp câu: cùng một câu, một lần giọng xuống, một lần giọng lên",
    realTask="Hôm nay, bạn nói ba câu kể It's cold. I'm tired. It's Monday. và để giọng rơi hẳn xuống ở từ cuối. Rồi bạn nói ba câu hỏi Is it cold? Are you tired? Is it Monday? với giọng đi lên. Bạn thu âm cả sáu câu và nghe lại.",
    canDo=["Nghe ra câu kể và câu hỏi nhờ giọng cuối câu.", "Nói câu kể với giọng đi xuống.", "Nói câu hỏi có hoặc không với giọng đi lên."],
)

P = [("cold", "It's cold", "Trời lạnh"), ("tired", "You're tired", "Bạn mệt"), ("monday", "It's Monday", "Hôm nay thứ Hai"), ("sick", "He's sick", "Anh ấy ốm")]
for id, t, _ in P:
    L.say(f"{id}_f", t + ".", "lan", contour="fall")
    L.say(f"{id}_r", t + "?", "lan", contour="rise")

L.part("nghe", "Nghe", [
    text("Cùng một câu, hai ý", "Tiếng Việt dùng thanh điệu để phân biệt từ, như \"ma\" với \"má\". Tiếng Anh dùng độ cao của giọng cho việc khác: cho biết cả câu là câu kể hay câu hỏi.",
         "Bạn nghe bốn cặp câu. Trong mỗi cặp, chữ giống hệt nhau. Lần đầu giọng đi xuống, đó là câu kể. Lần sau giọng đi lên, đó là câu hỏi."),
    {"type": "listen", "pass": 1, "title": "Giọng xuống, rồi giọng lên", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"{id}_f", "chunks": [{"en": t + ".", "vi": vi + ".", "audio": f"{id}_f"}, {"en": t + "?", "vi": vi + " à?", "audio": f"{id}_r"}]} for id, t, vi in P]},
])

L.say("q_yn", "Is it cold?", "minh", contour="rise")
L.say("q_wh", "How's the weather?", "minh", contour="fall")
L.say("a_long", "It's cold and windy today.", "lan", contour="fall")
L.say("list", "It's cold, windy, and rainy.", "lan")
L.part("hoc", "Học", [
    text("Câu kể: giọng đi xuống",
         "Ở câu kể, giọng lên cao nhất ở từ quan trọng cuối cùng rồi rơi xuống: {{cold_f}} {{sick_f}}",
         "Giọng rơi xuống báo cho người nghe biết bạn đã nói xong và chắc chắn về điều mình nói."),
    text("Vì sao người Việt cần tập điều này",
         "Trong tiếng Việt, mỗi tiếng giữ thanh điệu riêng của nó, nên cuối câu không nhất thiết đi xuống. Khi nói tiếng Anh, nhiều người Việt giữ giọng ngang hoặc hơi lên ở cuối câu kể.",
         "Người bản xứ nghe giọng ngang ấy như là bạn chưa nói xong, hoặc chưa chắc, và họ chờ bạn nói tiếp."),
    text("Câu hỏi có hoặc không: giọng đi lên",
         "{{q_yn}} Câu hỏi mà câu đáp là yes hoặc no thì giọng đi lên ở cuối.",
         "Trong lời nói hằng ngày, người ta còn hỏi bằng cách giữ nguyên câu kể và chỉ đưa giọng lên: {{cold_r}} Lúc đó giọng là dấu hiệu duy nhất cho biết đó là câu hỏi."),
    text("Câu hỏi có từ để hỏi: giọng đi xuống",
         "{{q_wh}} Câu hỏi mở bằng What, Where, When, Who, How thì giọng đi xuống như câu kể. Từ để hỏi ở đầu câu đã cho biết đó là câu hỏi rồi.",
         "Bạn đã nói theo cách này từ tuần 1 với What's your name? và Where are you from?"),
    text("Câu dài hơn",
         "Dù câu dài bao nhiêu, giọng chỉ rơi một lần, ở từ quan trọng cuối cùng: {{a_long}}",
         "Khi kể một dãy, giọng hơi lên ở từng mục và chỉ rơi ở mục cuối: {{list}}"),
])

L.say("t1", "She's hungry.", "minh", contour="fall")
L.say("t2", "She's hungry?", "minh", contour="rise")
L.say("t3", "It's sunny?", "lan", contour="rise")
L.say("t4", "It's forty degrees.", "minh", contour="fall")
L.say("t5", "You're OK?", "lan", contour="rise")
L.say("t6", "Where's the exit?", "lan", contour="fall")
KQ = ["Câu kể", "Câu hỏi"]
ASK = "Nghe một câu rồi chọn: đó là câu kể hay câu hỏi?"
L.part("luyen", "Luyện", [
    text("Kể hay hỏi", "Ở phần này bạn không nhìn thấy dấu câu. Bạn chỉ dựa vào giọng ở cuối câu để chọn."),
    choose(ASK, KQ, 0, audio="cold_f", row=True, explain="Giọng đi xuống: It's cold.", review=["w9-l4/fall"]),
    choose(ASK, KQ, 1, audio="tired_r", row=True, explain="Giọng đi lên: You're tired?", review=["w9-l4/rise"]),
    choose(ASK, KQ, 1, audio="t2", row=True, explain="Giọng đi lên: She's hungry?", review=["w9-l4/rise"]),
    choose(ASK, KQ, 0, audio="t1", row=True, explain="Giọng đi xuống: She's hungry.", review=["w9-l4/fall"]),
    choose(ASK, KQ, 1, audio="t3", row=True, explain="Giọng đi lên: It's sunny?", review=["w9-l4/rise"]),
    choose(ASK, KQ, 0, audio="t4", row=True, explain="Giọng đi xuống: It's forty degrees.", review=["w9-l4/fall"]),
    choose(ASK, KQ, 1, audio="t5", row=True, explain="Giọng đi lên: You're OK?", review=["w9-l4/rise"]),
    choose("Nghe câu này. Giọng ở cuối câu đi lên hay đi xuống?", ["Đi lên", "Đi xuống"], 1, audio="t6", row=True, explain="Câu hỏi mở bằng Where thì giọng đi xuống.", review=["w9-l4/wh"]),
    choose("Câu nào có giọng đi lên ở cuối?", ["What time is it?", "Is it nine o'clock?", "It's nine o'clock."], 1, explain="Chỉ câu hỏi có hoặc không mới có giọng đi lên.", review=["w9-l4/rise"]),
    choose("Bạn nói I'm tired với giọng ngang ở cuối. Người nghe dễ hiểu thế nào?", ["Bạn đã nói xong.", "Bạn còn định nói tiếp.", "Bạn đang hỏi họ."], 1,
           explain="Giọng không rơi xuống thì người nghe chờ bạn nói tiếp.", review=["w9-l4/fall"]),
])

L.part("noi", "Nói", [
    text(None, "Mỗi câu bạn đọc theo mẫu, thu âm lại, rồi nghe bản thu. Bạn có thể đưa tay lên xuống theo giọng trong lúc đọc; cách này giúp nhiều người."),
    speak("f1", "Đọc câu kể với giọng đi xuống.", "cold_f", "It's cold. ↘", focus="Nghe xem giọng bạn có rơi hẳn xuống ở cold không.", check=False),
    speak("r1", "Đọc cùng câu ấy như một câu hỏi, với giọng đi lên.", "cold_r", "It's cold? ↗", focus="Nghe xem hai bản thu của bạn có khác nhau rõ không.", check=False),
    speak("f2", "Đọc một câu kể dài hơn. Giọng chỉ rơi một lần, ở cuối.", "a_long", "It's cold and windy today. ↘", focus="Nghe xem bạn có giữ giọng cho tới today rồi mới rơi không.", check=False),
    speak("r2", "Đọc một câu hỏi có hoặc không.", "q_yn", "Is it cold? ↗", focus="Nghe xem giọng bạn có đi lên ở cold không.", check=False),
    speak("wh", "Đọc một câu hỏi có từ để hỏi. Giọng đi xuống.", "q_wh", "How's the weather? ↘", focus="Nghe xem giọng bạn có đi xuống ở weather không.", check=False),
])

L.part("viet", "Viết", [
    text(None, "Bạn nghe rồi gõ lại, và tự đặt dấu chấm hoặc dấu hỏi theo giọng bạn nghe được. App không chấm dấu câu, nên bạn tự so với đáp án."),
    dictation("tired_r", "You're tired?", review=["w9-l4/rise"]),
    dictation("monday_f", "It's Monday.", review=["w9-l4/fall"]),
    dictation("sick_r", "He's sick?", review=["w9-l4/rise"]),
])

for id, en, vi, a in [
    ("fall", "It's cold. ↘", "Câu kể: giọng đi xuống ở cuối.", "cold_f"),
    ("rise", "It's cold? ↗ · Is it cold? ↗", "Câu hỏi có hoặc không: giọng đi lên ở cuối.", "cold_r"),
    ("wh", "How's the weather? ↘", "Câu hỏi có từ để hỏi: giọng đi xuống.", "q_wh"),
]:
    L.card(id, en, vi, a)
L.save()
