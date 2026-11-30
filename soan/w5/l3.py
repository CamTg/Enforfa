import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import MONTHS, ORD, ordinal, nth, date

L = Lesson(
    "w5-l3", "Ngày và tháng",
    "Hết bài này, bạn nói được một ngày bất kỳ trong năm, như May third hay October twenty-first, và nghe ra ngày hẹn người khác nói.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và mười số thứ tự từ 11th đến 31st",
    realTask="Hôm nay, bạn nói to ngày hôm nay bằng tiếng Anh, với It's… Sau đó bạn nói thêm ba ngày quan trọng với mình, như sinh nhật của người thân, theo cách tháng trước, ngày sau.",
    canDo=["Nói một ngày theo cách tháng trước, ngày sau: May third.", "Nói các số thứ tự từ eleventh đến thirty-first.", "Nghe ra ngày hẹn trong câu It's on…"],
)

dlg = L.dialogue("Ngày hẹn", [
    ("lan", "d1", "Sorry, what's the date today?", [("Sorry,", "xin lỗi,"), ("what's", "là gì"), ("the date", "ngày tháng"), ("today?", "hôm nay?")], "Xin lỗi, hôm nay ngày mấy ạ?"),
    ("staff", "d2", "It's May third.", [("It's", "hôm nay là"), ("May third.", "mùng ba tháng Năm.")], "Hôm nay mùng ba tháng Năm."),
    ("lan", "d3", "May third. Thank you.", [("May third.", "mùng ba tháng Năm."), ("Thank you.", "cảm ơn chị.")], "Mùng ba tháng Năm. Cảm ơn chị."),
    ("staff", "d4", "Your next appointment is on May twenty-first.", [("Your next appointment", "lần hẹn tới của chị"), ("is", "là"), ("on May twenty-first.", "vào ngày hai mươi mốt tháng Năm.")], "Lần hẹn tới của chị là ngày hai mươi mốt tháng Năm."),
    ("lan", "d5", "May twenty-first. OK.", [("May twenty-first.", "hai mươi mốt tháng Năm."), ("OK.", "vâng.")], "Hai mươi mốt tháng Năm. Vâng."),
])
L.audio["d1"]["contour"] = "fall"

MORE = [11, 12, 13, 15, 20, 21, 22, 23, 30, 31]
for n in MORE:
    if ordinal(n) in IPA: L.word(f"o{n}", ordinal(n))   # giọng đọc do chon_giong.py chọn
    else: L.say(f"o{n}", ordinal(n), "af_bella")

def d(m, day, who="staff", pre=""):
    id = f"{'s' if pre else 'd'}{m}_{day}"
    return L.say(id, pre + date(m, day) + ("." if pre else ""), who, teen=10 < day < 20)
for m, day in [(5, 3), (5, 21), (7, 4), (10, 31), (1, 1), (12, 25)]:
    d(m, day, "lan")
L.say("whats_date", "What's the date today?", "lan", contour="fall")
L.say("on_may_21", "on May twenty-first", "lan")
L.say("in_may", "in May", "lan")

L.part("nghe", "Nghe", [
    text("Lan đặt lịch hẹn", "Ở quầy tiếp đón, Lan hỏi ngày hôm nay để điền mẫu đơn, rồi nghe ngày hẹn lần tới. Bạn nghe đoạn hội thoại ba lượt, rồi nghe mười số thứ tự từ 11th đến 31st."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Từ 11th đến 31st", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": f"o{n}", "chunks": [{"en": ordinal(n), "vi": nth(n), "audio": f"o{n}"}]} for n in MORE]},
])

L.part("hoc", "Học", [
    text("Tháng trước, ngày sau",
         "Người Mỹ nói tháng trước rồi tới ngày, và ngày là một số thứ tự: {{d5_3|mùng ba tháng Năm}}.",
         "Đây là thứ tự ngược với tiếng Việt, nên lúc đầu bạn cần nghĩ một chút. Trên giấy, người ta viết May 3 hoặc May 3rd, và đọc cả hai là May third."),
    text("Từ 11th đến 19th",
         "Các số này thêm th vào số đếm: {{o11}}, {{o13}}, {{o15}}. Số 12 đổi chữ viết: twelve thành {{o12}}.",
         "Viết bằng chữ số, cả nhóm này đều dùng th: 11th, 12th, 13th."),
    text("20th, 30th và các số ghép",
         "Hai số tròn chục đổi y thành ie rồi thêm th: {{o20}}, {{o30}}. Chúng có thêm một âm tiết so với twenty, thirty.",
         "Với số ghép, chỉ phần cuối đổi thành số thứ tự: {{o21}}, {{o22}}, {{o23}}, {{o31}}. Viết bằng chữ số là 21st, 22nd, 23rd, 31st."),
    text("Cặp dễ lẫn: thirteenth và thirtieth",
         "Cặp teen và ty của tuần 3 trở lại ở đây: {{o13}} là ngày 13, {{o30}} là ngày 30.",
         "Khi chưa chắc, bạn hỏi lại bằng số đếm, như đã làm với giá tiền và giờ: One three or three zero?"),
    text("What's the date today?",
         "{{whats_date|Hôm nay ngày mấy?}} hỏi ngày và tháng. Câu trả lời mở bằng It's: {{d2|Hôm nay mùng ba tháng Năm.}}",
         "Bạn đừng lẫn với What time is it?, là câu hỏi giờ."),
    text("on và ngày, in và tháng",
         "Trước một ngày cụ thể, bạn dùng on: {{on_may_21|vào ngày hai mươi mốt tháng Năm}}. Trước riêng tên tháng, bạn dùng in: {{in_may|vào tháng Năm}}.",
         "Tuần này bạn học hai cụm ấy như hai mẫu có sẵn: on May twenty-first, in May."),
])

for m, day in [(5, 13), (5, 30), (6, 2), (8, 22), (3, 12), (11, 15)]:
    d(m, day, "staff", pre="It's on ")
HEAR = "Nghe ngày hẹn rồi chọn ngày đúng."
L.part("luyen", "Luyện", [
    choose(HEAR, ["May 13", "May 30", "May 3"], 0, audio="s5_13", row=True, tags=True, explain="May thirteenth: thirteenth có /n/ trước /θ/ và nhấn ở teen.", review=["w5-l3/13th", "w3-l2/13-30"]),
    choose(HEAR, ["May 13", "May 30", "May 3"], 1, audio="s5_30", row=True, tags=True, explain="May thirtieth: thirtieth nhấn ở âm tiết đầu và không có /n/.", review=["w5-l3/30th", "w3-l2/13-30"]),
    choose(HEAR, ["June 2", "July 2", "June 22"], 0, at=1, audio="s6_2", row=True, tags=True, explain="June second: mùng hai tháng Sáu.", review=["w5-l2/2nd", "w5-l1/6"]),
    choose(HEAR, ["August 22", "August 2", "April 22"], 0, audio="s8_22", row=True, tags=True, explain="August twenty-second: ngày hai mươi hai tháng Tám.", review=["w5-l3/21st", "w5-l1/8"]),
    choose(HEAR, ["March 12", "May 12", "March 20"], 0, at=2, audio="s3_12", row=True, tags=True, explain="March twelfth: ngày mười hai tháng Ba.", review=["w5-l3/12th", "w5-l1/3"]),
    choose("Ngày này đọc thế nào?", ["July fourth", "July four", "fourth July"], 0, tag="July 4", explain="Tháng đọc trước, và ngày là số thứ tự: July fourth.", review=["w5-l3/may-third", "w5-l2/4th"]),
    choose("Ngày này đọc thế nào?", ["October thirty-first", "October thirty-one", "October thirtieth-first"], 0, at=1, tag="Oct 31",
           explain="Với số ghép, chỉ phần cuối đổi thành số thứ tự: thirty-first.", review=["w5-l3/31st"]),
    choose("Chọn in hay on: My birthday is ___ May.", ["in", "on"], 0, row=True, explain="Trước riêng tên tháng thì dùng in.", review=["w5-l1/in-may"]),
    choose("Chọn in hay on: My appointment is ___ May 21st.", ["in", "on"], 1, row=True, explain="Trước một ngày cụ thể thì dùng on.", review=["w5-l3/on-may-21"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's seven thirty.", "It's May third.", "It's in my bag."], 1, audio="whats_date",
           explain="What's the date today? hỏi ngày và tháng.", review=["w5-l2/whats-the-date", "w5-l3/may-third"]),
])

READ = "Bạn nhìn ngày trên nhãn rồi đọc thành tiếng, tháng trước, ngày sau."
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("d1", READ, "d5_3", "May third", tag="May 3", focus="Nghe xem cuối third có âm /d/ không.", check=False),
    speak("d2", READ, "d7_4", "July fourth", tag="July 4", focus="Nghe xem July có nhấn ở âm tiết thứ hai, và cuối fourth có /θ/ không.", check=False),
    speak("d3", READ, "d10_31", "October thirty-first", tag="Oct 31", focus="Nghe xem cuối first có đủ /st/ không."),
    speak("echo", "Nhân viên nói ngày hẹn. Bạn nhắc lại ngày ấy để kiểm tra.", "d5", "May twenty-first. OK.", ask="d4", focus="Nghe xem bạn có nhắc lại đủ cả tháng lẫn ngày không."),
    speak("today", "Nói ngày hôm nay, mở đầu bằng It's.", "d2", "It's [tháng] [ngày].", ask="whats_date", focus="Nghe xem bạn có nói tháng trước, ngày sau, và ngày là số thứ tự không.", check=False),
])

L.part("viet", "Viết", [
    datenum("s5_30", "5/30", prompt="Nghe ngày hẹn rồi gõ lại bằng chữ số, tháng trước, ngày sau.", review=["w5-l3/30th"]),
    datenum("s8_22", "8/22", prompt="Nghe ngày hẹn rồi gõ lại bằng chữ số, tháng trước, ngày sau.", review=["w5-l3/21st"]),
    datenum("s11_15", "11/15", prompt="Nghe ngày hẹn rồi gõ lại bằng chữ số, tháng trước, ngày sau.", review=["w5-l1/11"]),
    dictation("whats_date", "What's the date today?", review=["w5-l2/whats-the-date"]),
])

for id, en, vi, a in [
    ("may-third", "May third", "mùng ba tháng Năm (viết: May 3 hoặc May 3rd)", "d5_3"),
    ("on-may-21", "on May twenty-first", "vào ngày hai mươi mốt tháng Năm", "on_may_21"),
    ("11th", "eleventh", "11th", "o11"), ("12th", "twelfth", "12th", "o12"), ("13th", "thirteenth", "13th", "o13"),
    ("20th", "twentieth", "20th", "o20"), ("21st", "twenty-first", "21st", "o21"), ("30th", "thirtieth", "30th", "o30"), ("31st", "thirty-first", "31st", "o31"),
    ("next-appointment", "Your next appointment is on May twenty-first.", "Lần hẹn tới của bạn là ngày hai mươi mốt tháng Năm.", "d4"),
]:
    L.card(id, en, vi, a)
L.save()
