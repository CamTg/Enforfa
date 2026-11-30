import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import date

L = Lesson(
    "w5-l6", "Ô Date of birth trên mẫu đơn",
    "Hết bài này, bạn điền được ô Date of birth theo kiểu MM/DD/YYYY, đọc được một ngày viết bằng số theo kiểu Mỹ, và có một cách để nói ngày sinh mà không phải nghĩ.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn tìm ba ngày viết bằng số trên những thứ quanh mình, như hạn dùng trên hộp sữa, hộp thuốc hay một lá thư, rồi đọc to từng ngày theo kiểu Mỹ.",
    canDo=["Điền ô Date of birth theo kiểu MM/DD/YYYY.", "Đọc 05/03/1990 là May third, không phải ngày 5 tháng 3.", "Hiểu DOB, EXP và Today's date trên giấy tờ."],
)

dlg = L.dialogue("Điền mẫu đơn", [
    ("staff", "d1", "Please write your date of birth here.", [("Please write", "chị viết giúp"), ("your date of birth", "ngày sinh của chị"), ("here.", "vào đây.")], "Chị viết ngày sinh vào đây giúp tôi."),
    ("lan", "d2", "Month first?", [("Month first?", "tháng trước ạ?")], "Tháng trước ạ?"),
    ("staff", "d3", "Yes. Month, day, year.", [("Yes.", "vâng."), ("Month, day, year.", "tháng, ngày, năm.")], "Vâng. Tháng, ngày, năm."),
    ("lan", "d4", "OK. Thank you.", [("OK.", "vâng."), ("Thank you.", "cảm ơn chị.")], "Vâng. Cảm ơn chị."),
])
L.audio["d2"]["contour"] = "rise"

L.say("mdy", "Month, day, year.", "lan")
L.say("month_first", "Month first?", "lan", contour="rise")
L.say("d53", "May third, nineteen ninety", "lan")
L.say("todays_date", "today's date", "lan")
L.say("exp", "expiration date", "lan")
L.word("day"); L.word("month"); L.word("year")

FORM = "Date of birth|MM / DD / YYYY"
L.part("nghe", "Nghe", [
    text("Tháng trước hay ngày trước", "Lan điền một mẫu đơn và hỏi lại cách viết ngày sinh. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Ô ngày sinh trên mẫu đơn",
         "Mẫu đơn ở Mỹ thường có ô này: [[" + FORM + "]]",
         "MM là hai chữ số của tháng, viết tắt từ {{month}}. DD là hai chữ số của ngày, từ {{day}}. YYYY là bốn chữ số của năm, từ {{year}}.",
         "Tháng và ngày nhỏ hơn 10 thì thêm số 0 ở trước: tháng Năm là 05, mùng ba là 03."),
    text("Tháng đứng trước",
         "Ở Mỹ, [[05/03/1990]] là {{d53|mùng ba tháng Năm năm 1990}}. Ở Việt Nam, cũng dãy số ấy lại là ngày 5 tháng 3.",
         "Đây là chỗ rất dễ nhầm, và nhầm thì hồ sơ ghi sai ngày sinh của bạn. Mỗi lần viết ngày bằng số ở Mỹ, bạn tự nhắc {{mdy|tháng, ngày, năm}}.",
         "Khi chưa chắc mẫu đơn muốn thứ tự nào, bạn hỏi như Lan: {{month_first|Tháng trước ạ?}}"),
    text("Ba chữ hay gặp cạnh một ngày",
         "DOB là date of birth, ngày sinh. {{todays_date|ngày hôm nay}} hoặc chỉ Date là ô để ghi ngày bạn điền đơn.",
         "EXP trên thẻ, hộp thuốc và đồ ăn viết tắt từ {{exp|ngày hết hạn}}. [[EXP 08/2027]] nghĩa là hết hạn vào tháng 8 năm 2027."),
    text("Cách học: thuộc lòng một câu mình cần",
         "Có vài câu bạn sẽ phải nói rất nhiều lần ở Mỹ, và ngày sinh đứng đầu danh sách ấy. Với những câu như vậy, cách tốt nhất là học thuộc lòng tới mức nói ra không cần nghĩ.",
         "Bạn viết ngày sinh của mình bằng chữ lên một mảnh giấy, đọc to mười lần mỗi ngày trong tuần này, và thu âm một lần để nghe lại. Tới cuối tuần, bạn sẽ trả lời câu hỏi ấy nhanh như nói tên mình."),
])

def dd(id, m, d, y, who="staff"):
    return L.say(id, date(m, d, y) + ".", who, teen=10 < d < 20)
dd("h1", 7, 4, 2010); dd("h2", 11, 12, 1982, "boss"); dd("h3", 1, 31, 1975, "minh"); dd("h4", 9, 9, 1999, "boss")
L.part("luyen", "Luyện", [
    choose("Ngày sinh của Lan là mùng ba tháng Năm năm 1990. Lan điền ô này thế nào?", ["05/03/1990", "03/05/1990", "1990/05/03"], 0, at=1, tag=FORM, tags=True,
           explain="MM/DD/YYYY: tháng 05 trước, rồi ngày 03, rồi năm.", review=["w5-l6/mmddyyyy"]),
    choose("Một mẫu đơn ở Mỹ ghi ngày này. Đó là ngày nào?", ["Ngày 1 tháng 12 năm 2024", "Ngày 12 tháng 1 năm 2024"], 0, at=1, tag="12/01/2024",
           explain="Tháng đứng trước: 12 là December, 01 là ngày mùng một.", review=["w5-l6/mmddyyyy", "w5-l1/12"]),
    choose("Ngày này đọc thế nào?", ["August second", "February eighth", "August two"], 0, tag="08/02", explain="Tháng đứng trước: 08 là August, 02 là second.", review=["w5-l6/mmddyyyy", "w5-l1/8"]),
    choose("Trên mẫu đơn, MM nghĩa là gì?", ["hai chữ số của tháng", "hai chữ số của phút", "tên đệm"], 0, explain="MM viết tắt từ month. DD là ngày, YYYY là năm.", review=["w5-l6/mmddyyyy"]),
    choose("Hộp thuốc ghi dòng này. Dòng ấy nghĩa là gì?", ["Hết hạn vào tháng 8 năm 2027.", "Sản xuất vào tháng 8 năm 2027.", "Uống 8 viên mỗi ngày."], 0, at=2, tag="EXP 08/2027",
           explain="EXP là ngày hết hạn.", review=["w5-l6/exp"]),
    choose("Nghe một ngày rồi chọn cách viết đúng theo kiểu Mỹ.", ["07/04/2010", "04/07/2010", "07/04/2012"], 0, audio="h1", tags=True, explain="July fourth, twenty ten: tháng 07, ngày 04, năm 2010.", review=["w5-l6/mmddyyyy", "w5-l1/7"]),
    choose("Nghe một ngày rồi chọn cách viết đúng theo kiểu Mỹ.", ["11/12/1982", "12/11/1982", "11/20/1982"], 0, at=1, audio="h2", tags=True, explain="November twelfth, nineteen eighty-two: tháng 11, ngày 12, năm 1982.", review=["w5-l3/12th", "w5-l1/11"]),
    choose("Nghe một ngày rồi chọn cách viết đúng theo kiểu Mỹ.", ["01/31/1975", "01/13/1975", "07/31/1975"], 0, at=2, audio="h3", tags=True, explain="January thirty-first, nineteen seventy-five: tháng 01, ngày 31, năm 1975.", review=["w5-l3/31st", "w5-l1/1"]),
    choose("Bạn không chắc mẫu đơn muốn viết ngày trước hay tháng trước. Bạn hỏi câu nào?", ["Month first?", "What time is it?", "Cash or card?"], 0,
           explain="Month first? hỏi xem có phải viết tháng trước không.", review=["w5-l6/month-first"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Hỏi xem có phải viết tháng trước không.", "month_first", "Month first?", focus="Nghe xem cuối month có /nθ/, và giọng bạn có lên ở cuối không.", check=False),
    speak("mdy", "Tự nhắc thứ tự viết ngày ở Mỹ.", "mdy", "month, day, year", focus="Nghe xem ba từ có tách bạch không.", check=False),
    speak("read", "Đọc ngày này theo kiểu Mỹ.", "d53", "May third, nineteen ninety", tag="05/03/1990", focus="Nghe xem bạn đọc tháng trước hay ngày trước."),
    speak("mine", "Nói ngày sinh của bạn, như bạn đã tập ở bài 5. Bạn thử nói nhanh hơn hôm qua một chút.", "d53", "[tháng] [ngày], [năm sinh của bạn]",
          focus="Nghe xem bạn có nói liền một hơi, không dừng giữa chừng không.", check=False),
])

L.part("viet", "Viết", [
    datenum("h4", "09/09/1999", prompt="Nghe một ngày rồi gõ vào theo kiểu MM/DD/YYYY.", note="Tháng và ngày nhỏ hơn 10 thì bạn thêm số 0 ở trước, như 09.", review=["w5-l6/mmddyyyy"]),
    datenum("h2", "11/12/1982", prompt="Nghe một ngày rồi gõ vào theo kiểu MM/DD/YYYY.", note="Tháng đứng trước, rồi tới ngày, rồi tới năm.", review=["w5-l6/mmddyyyy"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ ngày sinh của bạn vào ô Date of birth, theo kiểu MM/DD/YYYY.", "example": "05/03/1990",
     "pattern": "^(0?[1-9]|1[0-2]) (0?[1-9]|[12][0-9]|3[01]) (19|20)[0-9]{2}$",
     "patternOk": "Đúng mẫu rồi: tháng, ngày, rồi năm có bốn chữ số. App không lưu ngày sinh của bạn.",
     "patternHelp": "Bạn gõ hai số của tháng, hai số của ngày, rồi bốn số của năm, cách nhau bằng dấu gạch chéo. Tháng phải từ 01 tới 12. Ví dụ:"},
])

for id, en, vi, a in [
    ("mmddyyyy", "month, day, year", "tháng, ngày, năm (thứ tự viết ngày ở Mỹ: MM/DD/YYYY)", "mdy"),
    ("month-first", "Month first?", "Tháng trước ạ?", "month_first"),
    ("exp", "expiration date", "ngày hết hạn (viết tắt: EXP)", "exp"),
    ("todays-date", "today's date", "ngày hôm nay (ô ghi ngày điền đơn)", "todays_date"),
    ("write-here", "Please write your date of birth here.", "Bạn viết ngày sinh vào đây giúp tôi.", "d1"),
]:
    L.card(id, en, vi, a)
L.save()
