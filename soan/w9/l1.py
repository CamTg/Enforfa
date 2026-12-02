import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l1", "It's cold today.",
    "Hết bài này, bạn nói được hôm nay trời thế nào với It's cold. It's sunny., nói được nhiệt độ với It's forty-five degrees., và hỏi đáp được Is it hot? Yes, it is. No, it isn't.",
    ["lan", "minh"],
    realTask="Hôm nay, bạn nhìn ra ngoài trời và nói hai câu tiếng Anh về thời tiết, thành tiếng. Nếu gặp một người hàng xóm hay đồng nghiệp nói tiếng Anh, bạn mở lời bằng một câu về thời tiết, như It's cold today!",
    canDo=["Nói It's hot. It's cold. It's sunny. It's windy.", "Nói nhiệt độ: It's forty-five degrees.", "Hỏi Is it cold? và đáp Yes, it is. hoặc No, it isn't."],
)

dlg = L.dialogue("Buổi sáng ở bến xe buýt", [
    ("minh", "d1", "Hi, Lan. It's cold today!", [("Hi, Lan.", "chào Lan."), ("It's cold", "trời lạnh"), ("today!", "hôm nay!")], "Chào Lan. Hôm nay trời lạnh quá!"),
    ("lan", "d2", "Yes, it is. It's forty-five degrees.", [("Yes, it is.", "ừ, lạnh thật."), ("It's", "trời"), ("forty-five degrees.", "bốn mươi lăm độ.")], "Ừ, lạnh thật. Bốn mươi lăm độ."),
    ("minh", "d3", "Is it windy?", [("Is it", "trời có"), ("windy?", "gió không?")], "Trời có gió không?"),
    ("lan", "d4", "No, it isn't. It's sunny.", [("No, it isn't.", "không."), ("It's sunny.", "trời nắng.")], "Không. Trời nắng."),
    ("minh", "d5", "Good. How's the weather in Vietnam?", [("Good.", "tốt."), ("How's", "thế nào"), ("the weather", "thời tiết"), ("in Vietnam?", "ở Việt Nam?")], "Tốt. Thời tiết ở Việt Nam thế nào?"),
    ("lan", "d6", "It's hot!", [("It's hot!", "nóng lắm!")], "Nóng lắm!"),
])
L.audio["d3"]["contour"] = "rise"
L.audio["d5"]["contour"] = "fall"

for w in ("hot", "cold", "warm", "cool", "sunny", "rainy", "windy", "cloudy", "weather", "degrees", "today"):
    L.word(w)
L.say("its_cold", "It's cold today.", "minh")
L.say("its_hot", "It's hot.", "lan")
L.say("its_sunny", "It's sunny.", "lan")
L.say("its_rainy", "It's rainy.", "minh")
L.say("its_45", "It's forty-five degrees.", "lan")
L.say("hows_weather", "How's the weather?", "minh", contour="fall")
L.say("is_it_cold", "Is it cold?", "minh", contour="rise")
L.say("yes_it_is", "Yes, it is.", "lan")
L.say("no_it_isnt", "No, it isn't.", "lan")

L.part("nghe", "Nghe", [
    text("Chuyện thời tiết", "Lan và Minh gặp nhau ở bến xe buýt buổi sáng. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("It's + một từ tả thời tiết",
         "Để nói trời thế nào, bạn dùng It's rồi tới một từ tả: {{its_hot|Trời nóng.}} {{its_cold|Hôm nay trời lạnh.}}",
         "Tiếng Việt nói \"trời lạnh\". Tiếng Anh không dùng từ sky ở đây mà dùng it. Chữ it này không chỉ vật nào cả, nó chỉ giữ chỗ cho chủ ngữ.",
         "Bạn đã dùng đúng khuôn này khi nói giờ ở tuần 4: It's ten o'clock."),
    text("Nóng và lạnh",
         "Bốn từ theo thứ tự từ nóng tới lạnh: {{hot|nóng}}, {{warm|ấm}}, {{cool|mát}}, {{cold|lạnh}}."),
    text("Nắng, mưa, gió, mây",
         "{{sunny|có nắng}}, {{rainy|có mưa}}, {{windy|có gió}}, {{cloudy|nhiều mây}}: {{its_sunny|Trời nắng.}} {{its_rainy|Trời mưa.}}",
         "Cả bốn từ đều kết thúc bằng chữ y, đọc là /i/. Chúng được tạo từ sun, rain, wind, cloud."),
    text("Nhiệt độ",
         "{{its_45|Trời bốn mươi lăm độ.}} Từ {{degrees|độ}} có s ở cuối, đọc là /z/.",
         "Ở Mỹ người ta đo bằng độ F. Bốn mươi lăm độ F là trời lạnh, vào khoảng bảy độ C. Bài 6 của tuần này nói kỹ hơn về độ F."),
    text("Hỏi về thời tiết",
         "Câu hỏi chung là {{hows_weather|Thời tiết thế nào?}} How's là dạng gọn của How is.",
         "Câu hỏi có hoặc không đảo is lên đầu: {{is_it_cold|Trời có lạnh không?}} Bạn đáp {{yes_it_is|Có.}} hoặc {{no_it_isnt|Không.}}"),
    text("Vì sao người Mỹ hay nói chuyện thời tiết",
         "Ở Mỹ, một câu về thời tiết là cách mở lời an toàn với người chưa quen: ở thang máy, bến xe, quầy tính tiền. Người nói không cần thông tin, họ chỉ muốn tỏ ra thân thiện.",
         "Bạn đáp lại bằng một câu ngắn là đủ: Yes, it is. Nếu muốn, bạn thêm một câu của mình."),
])

L.say("a1", "It's warm today.", "lan")
L.say("a2", "It's cloudy and cool.", "minh")
L.say("a3", "It's ninety degrees.", "lan")
L.say("a4", "It's nineteen degrees.", "minh", teen=True)
L.say("q_sunny", "Is it sunny?", "lan", contour="rise")
L.part("luyen", "Luyện", [
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["nóng", "lạnh", "mát"], 1, audio="cold", row=True, explain="cold là lạnh.", review=["w9-l1/cold"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["có mưa", "có gió", "có nắng"], 1, audio="windy", row=True, explain="windy là có gió.", review=["w9-l1/windy"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["nhiều mây", "có nắng", "có mưa"], 2, audio="rainy", row=True, explain="rainy là có mưa.", review=["w9-l1/rainy"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Hôm nay trời ấm.", "Hôm nay trời có gió.", "Hôm nay trời lạnh."], 0, audio="a1", explain="It's warm today.", review=["w9-l1/warm"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Nắng và nóng", "Nhiều mây và mát", "Mưa và lạnh"], 1, audio="a2", row=True, explain="It's cloudy and cool.", review=["w9-l1/cloudy", "w9-l1/cool"]),
    choose("Nghe một câu rồi chọn nhiệt độ đúng.", ["19°", "90°"], 1, audio="a3", row=True, tags=True, explain="ninety: 90. Đuôi ngắn, không có /n/ ở cuối.", review=["w9-l1/its-45", "w3-l2/13-30"]),
    choose("Nghe một câu rồi chọn nhiệt độ đúng.", ["19°", "90°"], 0, audio="a4", row=True, tags=True, explain="nineteen: 19. Có /n/ ở cuối và đuôi dài.", review=["w9-l1/its-45", "w3-l2/13-30"]),
    choose("Chọn từ đúng: ___ cold today.", ["I'm", "It's", "Is"], 1, row=True, explain="Nói về trời thì dùng It's.", review=["w9-l1/its-cold"]),
    choose("Trời đang mưa. Nghe câu hỏi rồi chọn câu đáp đúng.", ["Yes, it is.", "No, it isn't.", "No, I'm not."], 1, audio="q_sunny", row=True, explain="Is it sunny? Trời đang mưa, nên bạn đáp No, it isn't.", review=["w9-l1/is-it-cold"]),
    choose("Một người hàng xóm nói với bạn: It's cold today! Bạn đáp thế nào cho tự nhiên?", ["Yes, it is.", "Yes, I am.", "Thank you."], 0, at=1, row=True, explain="Bạn đồng ý về thời tiết: Yes, it is.", review=["w9-l1/is-it-cold"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Thời tiết thế nào?\"", ["weather", "How's", "the"], ["How's", "the", "weather"], "hows_weather", "Thời tiết thế nào?", review=["w9-l1/hows-weather"]),
])

L.say("m_today", "It's sunny and warm today.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nói về thời tiết thật ở nơi bạn đang sống hôm nay. Câu mẫu là của Lan, để bạn nghe nhịp của câu."),
    speak("today", "Nói hôm nay trời ở chỗ bạn thế nào, bằng hai từ tả.", "m_today", "It's [sunny / rainy / cloudy / windy] and [hot / warm / cool / cold] today.", ask="hows_weather",
          focus="Nghe xem It's có đủ âm /ts/ ở cuối không.", check=False),
    speak("deg", "Nói nhiệt độ theo mẫu.", "its_45", "It's forty-five degrees.", focus="Nghe xem cuối five có âm /v/, và cuối degrees có âm /z/ không."),
    speak("ask", "Hỏi một người ở thành phố khác xem thời tiết ở đó thế nào.", "hows_weather", "How's the weather?", focus="Nghe xem giữa weather có âm /ð/, và giọng bạn có đi xuống ở cuối câu không."),
    quick("smalltalk", ["Bây giờ bạn tập đáp ngay. Hôm nay trời lạnh, 45 độ, có nắng, không có gió."], [
        ("is_it_cold", "yes_it_is", "Yes, it is.", ["w9-l1/is-it-cold"]),
        ("d3", "no_it_isnt", "No, it isn't.", ["w9-l1/is-it-cold"]),
        ("hows_weather", "m_cold_sunny", "It's cold and sunny.", ["w9-l1/hows-weather"]),
    ]),
])
L.say("m_cold_sunny", "It's cold and sunny.", "lan")

L.part("viet", "Viết", [
    dictation("its_cold", "It's cold today.", review=["w9-l1/its-cold"]),
    dictation("its_sunny", "It's sunny.", review=["w9-l1/sunny"]),
    dictation("is_it_cold", "Is it cold?", review=["w9-l1/is-it-cold"]),
    number("a3", "90", prompt="Nghe một câu rồi gõ lại nhiệt độ bằng chữ số.", review=["w9-l1/its-45"]),
])

for id, en, vi, a in [
    ("hot", "hot", "nóng", "hot"), ("warm", "warm", "ấm", "warm"), ("cool", "cool", "mát", "cool"), ("cold", "cold", "lạnh", "cold"),
    ("sunny", "sunny", "có nắng", "sunny"), ("rainy", "rainy", "có mưa", "rainy"), ("windy", "windy", "có gió", "windy"), ("cloudy", "cloudy", "nhiều mây", "cloudy"),
    ("its-cold", "It's cold today.", "Hôm nay trời lạnh.", "its_cold"), ("its-45", "It's forty-five degrees.", "Trời bốn mươi lăm độ (độ F).", "its_45"),
    ("hows-weather", "How's the weather?", "Thời tiết thế nào?", "hows_weather"), ("is-it-cold", "Is it cold? · Yes, it is. · No, it isn't.", "Trời có lạnh không? · Có. · Không.", "is_it_cold"),
]:
    L.card(id, en, vi, a)
L.save()
