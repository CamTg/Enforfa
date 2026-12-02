import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w9-l6", "Đọc dự báo thời tiết trên điện thoại",
    "Hết bài này, bạn đọc được màn hình dự báo thời tiết trên điện thoại: nhiệt độ bây giờ, cao nhất và thấp nhất trong ngày, và dự báo cho từng ngày. Bạn cũng ước lượng được độ F nóng lạnh ra sao.",
    ["lan", "minh"],
    realTask="Hôm nay, bạn mở ứng dụng thời tiết trên điện thoại, để ở tiếng Anh và độ F, rồi nói to ba câu: trời bây giờ thế nào, bao nhiêu độ, và ngày mai thế nào. Từ mai, mỗi sáng bạn làm việc này một lần trước khi ra khỏi nhà.",
    canDo=["Đọc nhiệt độ bây giờ, cao nhất (H) và thấp nhất (L).", "Đọc dự báo theo ngày: Mon, Tue, Wed.", "Ước lượng độ F: 32 là đóng băng, 70 là dễ chịu, 90 là nóng."],
)

dlg = L.dialogue("Mai có mưa không", [
    ("minh", "d1", "How's the weather tomorrow?", [("How's", "thế nào"), ("the weather", "thời tiết"), ("tomorrow?", "ngày mai?")], "Ngày mai thời tiết thế nào?"),
    ("lan", "d2", "Rain. The high is fifty-two.", [("Rain.", "mưa."), ("The high", "nhiệt độ cao nhất"), ("is fifty-two.", "là năm mươi hai.")], "Mưa. Cao nhất là năm mươi hai độ."),
    ("minh", "d3", "And on Wednesday?", [("And", "còn"), ("on Wednesday?", "thứ Tư?")], "Còn thứ Tư?"),
    ("lan", "d4", "Sunny and warm. Seventy degrees!", [("Sunny", "nắng"), ("and warm.", "và ấm."), ("Seventy degrees!", "bảy mươi độ!")], "Nắng và ấm. Bảy mươi độ!"),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

NOW = "Houston|45°|Cloudy|H: 52° · L: 41°"
WEEK = "Houston · 4 days|Mon · Cloudy · 52° / 41°|Tue · Rain · 50° / 44°|Wed · Sunny · 70° / 48°|Thu · Sunny · 75° / 55°"
for w in ("rain", "snow", "high", "low", "degrees", "sunny", "cloudy"):
    L.word(w)
L.say("the_high", "The high is fifty-two.", "lan")
L.say("the_low", "The low is forty-one.", "lan")
L.say("now45", "It's forty-five degrees and cloudy.", "lan")
L.say("f32", "thirty-two degrees", "lan")
L.say("f50", "fifty degrees", "lan")
L.say("f70", "seventy degrees", "lan")
L.say("f90", "ninety degrees", "lan")
L.say("fahrenheit", "Fahrenheit", "lan")

L.part("nghe", "Nghe", [
    text("Lan xem điện thoại", "Minh hỏi về thời tiết mấy ngày tới, và Lan đọc từ ứng dụng thời tiết trên điện thoại. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Màn hình bây giờ",
         "Phần trên cùng của ứng dụng thời tiết cho biết lúc này: [[" + NOW + "]]",
         "Dòng đầu là tên thành phố. Số lớn là nhiệt độ bây giờ. Dưới đó là một từ tả trời: {{sunny}}, {{cloudy}}, {{rain|mưa}}, {{snow|tuyết}}.",
         "Bạn đọc màn hình này thành một câu: {{now45|Trời bốn mươi lăm độ và nhiều mây.}}"),
    text("H và L",
         "H là {{high|cao}}, tức nhiệt độ cao nhất trong ngày, thường vào buổi chiều. L là {{low|thấp}}, tức nhiệt độ thấp nhất, thường vào lúc gần sáng.",
         "{{the_high|Cao nhất là năm mươi hai độ.}} {{the_low|Thấp nhất là bốn mươi mốt độ.}}",
         "Con số H cho bạn biết ban ngày nên mặc gì. Con số L cho biết sáng sớm và đêm lạnh tới đâu."),
    text("Dự báo theo ngày",
         "Phần dưới là dự báo từng ngày, với tên ngày viết tắt mà bạn đã học: [[" + WEEK + "]]",
         "Dòng đầu là tên thành phố. Mỗi dòng sau có tên ngày, trời thế nào, rồi hai con số. Số lớn là cao nhất, số nhỏ là thấp nhất.",
         "Trên dự báo, người ta viết Rain và Snow, là danh từ. Khi nói thành câu, bạn dùng It's rainy hoặc It's raining; cả hai đều được hiểu."),
    text("Độ F nóng lạnh ra sao",
         "Mỹ dùng độ {{fahrenheit}}, viết là °F. Bốn mốc đáng nhớ: {{f32}} là nước đóng băng, tức 0 độ C. {{f50}} là trời mát, cần áo khoác. {{f70}} là dễ chịu. {{f90}} là nóng.",
         "Muốn đổi nhanh sang độ C, bạn lấy số độ F trừ 30 rồi chia đôi. 70 trừ 30 là 40, chia đôi là 20: bảy mươi độ F vào khoảng hai mươi độ C.",
         "Cách đổi này chỉ gần đúng, sai lệch một hai độ, nhưng đủ để bạn chọn áo."),
    text("Cách học: gắn tiếng Anh vào một việc có sẵn",
         "Bạn đã xem thời tiết mỗi sáng rồi. Bạn chỉ thêm một bước: đọc to màn hình ấy bằng tiếng Anh. Mỗi ngày con số và từ tả trời đổi khác, nên bạn có một bài tập mới mà không phải soạn.",
         "Cách này dùng được cho nhiều việc: đọc to giờ trên đồng hồ, giá trên hoá đơn, ngày trên lịch. Một việc đã thành nếp thì kéo theo được việc mới."),
])

L.say("r1", "The high is seventy-five.", "minh")
L.say("r2", "The low is thirty-two.", "lan")
L.say("r3", "It's sixty degrees and sunny.", "minh")
L.part("luyen", "Luyện", [
    choose("Bạn nhìn màn hình rồi trả lời. Bây giờ trời bao nhiêu độ?", ["41°", "45°", "52°"], 1, tag=NOW, row=True, tags=True, explain="Số lớn ở giữa là nhiệt độ bây giờ: 45°.", review=["w9-l1/its-45"]),
    choose("Bạn nhìn màn hình rồi trả lời. Hôm nay nhiệt độ cao nhất là bao nhiêu?", ["41°", "45°", "52°"], 2, tag=NOW, row=True, tags=True, explain="H là high, cao nhất: 52°.", review=["w9-l6/high"]),
    choose("Bạn nhìn dự báo rồi trả lời. Ngày nào có mưa?", ["Monday", "Tuesday", "Wednesday"], 1, tag=WEEK, row=True, explain="Dòng Tue ghi Rain.", review=["w9-l6/rain", "w9-l5/tuesday"]),
    choose("Bạn nhìn dự báo rồi trả lời. Ngày nào ấm nhất?", ["Tuesday", "Wednesday", "Thursday"], 2, tag=WEEK, row=True, explain="Thu có số cao nhất là 75°.", review=["w9-l6/high", "w9-l5/thursday"]),
    choose("Bạn nhìn dự báo rồi trả lời. Thứ Tư, nhiệt độ thấp nhất là bao nhiêu?", ["48°", "70°", "44°"], 0, tag=WEEK, row=True, tags=True, explain="Dòng Wed: 70° là cao nhất, 48° là thấp nhất.", review=["w9-l6/low"]),
    choose("Nhiệt độ nào là trời rất lạnh, nước đóng băng?", ["32°F", "70°F", "90°F"], 0, at=1, row=True, tags=True, explain="32 độ F là 0 độ C.", review=["w9-l6/f32"]),
    choose("Dự báo ghi H: 90°. Bạn nên mặc gì?", ["Áo khoác dày", "Áo cộc tay", "Áo mưa"], 1, row=True, explain="90 độ F là trời nóng, khoảng 30 độ C.", review=["w9-l6/f32"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cao nhất 75°", "Thấp nhất 75°", "Cao nhất 57°"], 0, audio="r1", row=True, explain="The high is seventy-five.", review=["w9-l6/high"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cao nhất 32°", "Thấp nhất 32°", "Thấp nhất 23°"], 1, audio="r2", row=True, explain="The low is thirty-two.", review=["w9-l6/low"]),
    number("r3", "60", prompt="Nghe một câu rồi gõ lại nhiệt độ bằng chữ số.", review=["w9-l1/its-45"]),
])

L.say("m_wed", "On Wednesday, it's sunny. The high is seventy.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("now", "Đọc màn hình này thành một câu.", "now45", "It's forty-five degrees and cloudy.", tag=NOW, focus="Nghe xem cuối degrees có âm /z/ không."),
    speak("high", "Nói nhiệt độ cao nhất của hôm nay theo màn hình này.", "the_high", "The high is fifty-two.", tag=NOW, focus="Nghe xem giọng bạn có đi xuống ở cuối câu không."),
    speak("wed", "Bạn nhìn dự báo và nói về thứ Tư.", "m_wed", "On Wednesday, it's sunny. The high is seventy.", tag=WEEK, focus="Nghe xem Wednesday có đúng hai âm tiết không.", check=False),
    speak("mine", "Mở ứng dụng thời tiết của bạn và đọc màn hình bây giờ thành một câu.", "now45", "It's [số] degrees and [sunny / cloudy / rainy…].",
          focus="Nghe xem bạn có nói đủ cả con số lẫn từ tả trời không.", check=False),
])

L.part("viet", "Viết", [
    dictation("the_high", "The high is fifty-two.", review=["w9-l6/high"]),
    dictation("rain", "rain", prompt="Nghe một từ rồi gõ lại.", review=["w9-l6/rain"]),
    number("r2", "32", prompt="Nghe một câu rồi gõ lại nhiệt độ bằng chữ số.", review=["w9-l6/low"]),
])

for id, en, vi, a in [
    ("high", "The high is fifty-two.", "Nhiệt độ cao nhất là 52 độ. (H)", "the_high"), ("low", "The low is forty-one.", "Nhiệt độ thấp nhất là 41 độ. (L)", "the_low"),
    ("rain", "rain", "mưa", "rain"), ("snow", "snow", "tuyết", "snow"),
    ("f32", "32°F · 50°F · 70°F · 90°F", "đóng băng · mát · dễ chịu · nóng", "f32"),
    ("now45", "It's forty-five degrees and cloudy.", "Trời bốn mươi lăm độ và nhiều mây.", "now45"),
]:
    L.card(id, en, vi, a)
L.save()
