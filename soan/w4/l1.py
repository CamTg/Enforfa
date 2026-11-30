import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import clock as say_time

L = Lesson(
    "w4-l1", "Mấy giờ rồi?",
    "Hết bài này, bạn hỏi được What time is it?, nói được giờ theo cách đọc đồng hồ số, như seven thirty, và nghe ra giờ người khác nói.",
    ["lan", "minh"],
    realTask="Hôm nay, mỗi lần xem đồng hồ hay điện thoại, bạn nói thầm giờ bằng tiếng Anh với It's… Nếu có dịp, bạn hỏi một người What time is it? rồi nhắc lại giờ họ nói.",
    canDo=["Hỏi giờ bằng What time is it?", "Nói giờ theo cách đọc đồng hồ số: seven o'clock, seven thirty, six oh five.", "Nghe ra giờ trong câu It's…"],
)

dlg = L.dialogue("Buổi sáng ở nhà", [
    ("lan", "d1", "What time is it?", [("What time", "mấy giờ"), ("is it?", "rồi?")], "Mấy giờ rồi?"),
    ("minh", "d2", "It's seven thirty.", [("It's", "bây giờ là"), ("seven thirty.", "bảy giờ ba mươi.")], "Bảy giờ ba mươi rồi."),
    ("lan", "d3", "Seven thirty? Oh no!", [("Seven thirty?", "bảy giờ ba mươi à?"), ("Oh no!", "ôi không!")], "Bảy giờ ba mươi à? Ôi không!"),
    ("minh", "d4", "What time is your bus?", [("What time", "mấy giờ"), ("is your bus?", "xe buýt của bạn chạy?")], "Xe buýt của bạn mấy giờ chạy?"),
    ("lan", "d5", "It's at seven forty-five. Bye!", [("It's", "nó chạy"), ("at seven forty-five.", "lúc bảy giờ bốn mươi lăm."), ("Bye!", "chào nhé!")], "Lúc bảy giờ bốn mươi lăm. Chào nhé!"),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

# Giờ đứng riêng (cho ô chữ trong bài) và giờ trong câu It's… (cho bài nghe).
def t(h, m=0, who="lan"):
    return L.say(f"t{h}{m:02d}", say_time(h, m), who, teen=10 < m < 20)
def its(h, m=0, who="minh"):
    return L.say(f"i{h}{m:02d}", f"It's {say_time(h, m)}.", who, teen=10 < m < 20)

for h, m in [(7, 0), (7, 30), (7, 15), (7, 45), (6, 5), (10, 0), (12, 20)]:
    t(h, m)
L.say("what_time", "What time is it?", "lan", contour="fall")
L.say("what_time_bus", "What time is your bus?", "minh", contour="fall")
L.say("at_745", "It's at seven forty-five.", "lan")
L.say("oclock", "o'clock", "lan")

L.part("nghe", "Nghe", [
    text("Lan sắp trễ xe buýt", "Buổi sáng ở nhà, Lan hỏi Minh mấy giờ rồi. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("What time is it?",
         "{{what_time|Mấy giờ rồi?}} là câu hỏi giờ. Câu trả lời mở bằng It's rồi tới giờ: {{d2|Bảy giờ ba mươi rồi.}}",
         "Chữ it ở đây không chỉ vật nào cả. Tiếng Anh cần một chủ ngữ trong mọi câu, nên khi nói về giờ người ta dùng it."),
    text("Giờ chẵn",
         "Giờ chẵn đọc là số giờ rồi thêm {{oclock}}: [[7:00]] là {{t700|bảy giờ}}, [[10:00]] là {{t1000|mười giờ}}.",
         "o'clock chỉ dùng với giờ chẵn. Trọng âm rơi vào clock, và cuối từ có âm /k/."),
    text("Giờ và phút",
         "Khi có phút, bạn đọc hai số liền nhau như trên đồng hồ số: số giờ rồi số phút. [[7:30]] là {{t730}}, [[7:15]] là {{t715}}, [[7:45]] là {{t745}}.",
         "Cách đọc này giống cách đọc gọn giá tiền ở tuần 3: twelve fifty là 12 đô 50, còn {{t1220}} là 12 giờ 20."),
    text("Phút nhỏ hơn 10",
         "Khi số phút nhỏ hơn 10, số 0 đọc là oh, như với số xu: [[6:05]] là {{t605}}."),
    text("Hỏi giờ của một việc",
         "Muốn hỏi một việc diễn ra lúc mấy giờ, bạn thay it bằng việc ấy: {{what_time_bus|Xe buýt của bạn mấy giờ chạy?}}",
         "Câu trả lời có thêm at trước giờ: {{at_745|Lúc bảy giờ bốn mươi lăm.}} Tuần này bạn học at cùng với giờ như một cụm: at seven, at seven thirty."),
    text("Một cách đọc khác bạn sẽ nghe",
         "Ngoài đời bạn còn nghe những cách nói như half past seven (7:30) hay a quarter after seven (7:15). Bạn chưa cần dùng các cách ấy.",
         "Khi gặp, bạn hỏi lại bằng cách đọc số: Seven thirty? Người kia sẽ xác nhận."),
])

for h, m in [(7, 30), (7, 15), (6, 5), (9, 45), (3, 0), (8, 20), (11, 10)]:
    its(h, m)
HEAR = "Nghe một câu nói giờ rồi chọn đồng hồ đúng."
L.part("luyen", "Luyện", [
    choose(HEAR, ["7:30", "7:13", "7:03"], 0, audio="i730", row=True, tags=True, explain="seven thirty: 7 giờ 30. thirty có đuôi ngắn, không có /n/.", review=["w4-l1/730", "w3-l2/13-30"]),
    choose(HEAR, ["7:50", "7:15"], 1, audio="i715", row=True, tags=True, explain="seven fifteen: 7 giờ 15. fifteen có âm /n/ ở cuối.", review=["w4-l1/715", "w3-l2/13-30"]),
    choose(HEAR, ["6:50", "6:15", "6:05"], 2, audio="i605", row=True, tags=True, explain="six oh five: số phút nhỏ hơn 10 nên có oh ở giữa.", review=["w4-l1/605"]),
    choose(HEAR, ["9:45", "9:54", "5:45"], 0, audio="i945", row=True, tags=True, explain="nine forty-five: 9 giờ 45.", review=["w4-l1/745"]),
    choose(HEAR, ["3:00", "3:30", "8:00"], 0, audio="i300", row=True, tags=True, explain="three o'clock: 3 giờ chẵn.", review=["w4-l1/oclock"]),
    choose("Đồng hồ này đọc thế nào?", ["eight twenty", "eight twelve", "twenty eight"], 0, at=1, tag="8:20",
           explain="Số giờ đọc trước, rồi tới số phút: eight twenty.", review=["w4-l1/730"]),
    choose("Đồng hồ này đọc thế nào?", ["two o'clock", "two zero zero", "two oh"], 0, tag="2:00",
           explain="Giờ chẵn đọc là số giờ rồi thêm o'clock.", review=["w4-l1/oclock"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's seven thirty.", "It's seven dollars.", "Yes, it is."], 0, at=2, audio="what_time",
           explain="What time is it? hỏi giờ, nên câu đáp là It's rồi tới giờ.", review=["w4-l1/what-time"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's at seven forty-five.", "It's in my bag.", "Yes, I do."], 0, at=1, audio="what_time_bus",
           explain="Câu hỏi về giờ xe buýt chạy, nên câu đáp có at và giờ.", review=["w4-l1/what-time-bus", "w4-l1/at-745"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Mấy giờ rồi?\"", ["is", "time", "it", "What"], ["What", "time", "is", "it"], "what_time", "Mấy giờ rồi?", review=["w4-l1/what-time"]),
])

L.say("m730", "It's seven thirty.", "lan")
L.say("m915", "It's nine fifteen.", "lan", teen=True)
L.say("m605", "It's six oh five.", "lan")
L.say("echo", "Seven thirty?", "lan", contour="rise")
READ = "Bạn nhìn đồng hồ rồi nói giờ, mở đầu bằng It's."
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Hỏi giờ.", "what_time", "What time is it?", focus="Nghe xem giọng bạn có xuống ở cuối câu, và cuối it có âm /t/ không."),
    speak("t1", READ, "m730", "It's seven thirty.", tag="7:30", focus="Nghe xem thirty của bạn có đuôi ngắn, không có /n/ ở cuối không."),
    speak("t2", READ, "m915", "It's nine fifteen.", tag="9:15", focus="Nghe xem fifteen của bạn có âm /n/ ở cuối và đuôi dài không."),
    speak("t3", READ, "m605", "It's six oh five.", tag="6:05", focus="Nghe xem cuối six có /ks/, và cuối five có /v/ không."),
    speak("echo", "Minh nói giờ. Bạn nhắc lại giờ ấy với giọng lên để kiểm tra.", "echo", "Seven thirty?", ask="d2", focus="Nghe xem giọng bạn có lên ở cuối không."),
])

L.part("viet", "Viết", [
    clock("i820", "8:20", review=["w4-l1/730"]),
    clock("i1110", "11:10", review=["w4-l1/730"]),
    clock("i605", "6:05", review=["w4-l1/605"]),
    dictation("what_time", "What time is it?", review=["w4-l1/what-time"]),
])

for id, en, vi, a in [
    ("what-time", "What time is it?", "Mấy giờ rồi?", "what_time"), ("its-730", "It's seven thirty.", "Bảy giờ ba mươi rồi.", "d2"),
    ("oclock", "seven o'clock", "7:00 (giờ chẵn)", "t700"), ("730", "seven thirty", "7:30", "t730"), ("715", "seven fifteen", "7:15", "t715"),
    ("745", "seven forty-five", "7:45", "t745"), ("605", "six oh five", "6:05", "t605"),
    ("what-time-bus", "What time is your bus?", "Xe buýt của bạn mấy giờ chạy?", "what_time_bus"), ("at-745", "It's at seven forty-five.", "Lúc bảy giờ bốn mươi lăm.", "at_745"),
]:
    L.card(id, en, vi, a)
L.save()
