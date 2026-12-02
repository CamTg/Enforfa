import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import date

L = Lesson(
    "w5-l5", "Ngày sinh của bạn",
    "Hết bài này, bạn trả lời được What's your date of birth? bằng tháng, ngày và năm sinh của mình, và nhắc lại được bằng chữ số khi người nghe chưa rõ.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn nói ngày sinh của mình thành tiếng mười lần, vào những lúc khác nhau trong ngày. Lần tới ở hiệu thuốc hay phòng khám, bạn trả lời câu What's your date of birth? bằng tiếng Anh.",
    canDo=["Hiểu câu What's your date of birth?", "Nói ngày sinh của mình: tháng, ngày, năm.", "Nhắc lại ngày sinh bằng chữ số khi người nghe chưa rõ."],
)

dlg = L.dialogue("Ở hiệu thuốc", [
    ("staff", "d1", "Hi. What's your last name?", [("Hi.", "chào chị."), ("What's", "là gì"), ("your last name?", "họ của chị?")], "Chào chị. Họ của chị là gì?"),
    ("lan", "d2", "Nguyen.", [("Nguyen.", "Nguyễn.")], "Nguyễn."),
    ("staff", "d3", "What's your date of birth?", [("What's", "là gì"), ("your date of birth?", "ngày sinh của chị?")], "Ngày sinh của chị là gì?"),
    ("lan", "d4", "May third, nineteen ninety.", [("May third,", "mùng ba tháng Năm,"), ("nineteen ninety.", "năm 1990.")], "Mùng ba tháng Năm, năm 1990."),
    ("staff", "d5", "May third or May thirtieth?", [("May third", "mùng ba tháng Năm"), ("or", "hay"), ("May thirtieth?", "ba mươi tháng Năm?")], "Mùng ba hay ba mươi tháng Năm ạ?"),
    ("lan", "d6", "May third. Zero five, zero three, nineteen ninety.", [("May third.", "mùng ba tháng Năm."), ("Zero five,", "không năm,"), ("zero three,", "không ba,"), ("nineteen ninety.", "một chín chín mươi.")], "Mùng ba tháng Năm. Không năm, không ba, 1990."),
    ("staff", "d7", "Thank you. Here you go.", [("Thank you.", "cảm ơn chị."), ("Here you go.", "thuốc của chị đây.")], "Cảm ơn chị. Thuốc của chị đây."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"

L.say("q_dob", "What's your date of birth?", "staff", contour="fall")
L.say("q_dob__2", "What's your date of birth?", "boss", contour="fall")
L.say("q_dob__3", "What's your date of birth?", "minh", contour="fall")
L.say("dob", "date of birth", "lan")
L.say("a_dob", "May third, nineteen ninety.", "lan")
L.say("digits", "Zero five, zero three, nineteen ninety.", "lan")
L.say("q_birthday", "When is your birthday?", "staff", contour="fall")
L.say("a_birthday", "It's on May third.", "lan")
L.word("date"); L.word("birth")

L.part("nghe", "Nghe", [
    text("Lan lấy thuốc", "Ở hiệu thuốc, nhân viên hỏi họ và ngày sinh để tìm đúng đơn thuốc của Lan. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Một câu hỏi bạn sẽ gặp rất nhiều",
         "{{q_dob|Ngày sinh của chị là gì?}} là câu hỏi ở hiệu thuốc, phòng khám, ngân hàng và trên điện thoại. Người ta dùng ngày sinh để chắc rằng họ đang nói chuyện với đúng người.",
         "{{dob|ngày sinh}} gồm ba từ: {{date|ngày tháng}}, of và {{birth|sự ra đời}}. Trên giấy tờ, cụm này thường viết tắt là DOB."),
    text("Câu trả lời: tháng, ngày, năm",
         "Bạn trả lời theo thứ tự tháng, ngày, rồi năm: {{a_dob|Mùng ba tháng Năm, năm 1990.}}",
         "Bạn không cần câu đầy đủ. Chỉ ba phần ấy là đủ, và người hỏi cũng chờ đúng như vậy."),
    text("date of birth và birthday",
         "{{q_birthday|Sinh nhật của bạn là khi nào?}} hỏi ngày bạn mừng sinh nhật mỗi năm, nên câu trả lời không cần năm: {{a_birthday|Vào mùng ba tháng Năm.}}",
         "Date of birth thì luôn có cả năm sinh."),
    text("Nhắc lại bằng chữ số",
         "Khi người nghe chưa rõ, bạn đọc ngày sinh thành ba nhóm số, mỗi nhóm hai chữ số cho tháng và ngày: {{digits}}",
         "Đây cũng là cách ngày sinh được viết trên mẫu đơn ở Mỹ: 05/03/1990, tháng trước, ngày sau. Bài 6 sẽ nói kỹ về cách viết này."),
    text("Giấy tờ ghi ngày sinh nào thì nói ngày ấy",
         "Bạn nói đúng ngày sinh ghi trên giấy tờ của mình ở Mỹ, vì nhân viên so câu trả lời với hồ sơ trong máy."),
])

def dob(id, m, d, y, who="staff"):
    return L.say(id, date(m, d, y) + ".", who, teen=10 < d < 20)
dob("b1", 5, 13, 1990, "lan"); dob("b2", 10, 21, 1978, "minh"); dob("b3", 3, 30, 1985, "lan"); dob("b4", 12, 2, 2005, "minh"); dob("b5", 7, 14, 1969, "boss")
HEAR = "Nghe một ngày sinh rồi chọn cách viết đúng theo kiểu Mỹ, tháng trước, ngày sau."
L.part("luyen", "Luyện", [
    choose("Nghe câu hỏi của nhân viên rồi chọn câu đáp hợp với câu ấy.", ["May third, nineteen ninety.", "It's May third.", "I'm from Vietnam."], 0, audio="q_dob", vary=True,
           explain="Date of birth cần đủ tháng, ngày và năm sinh.", review=["w5-l5/q-dob", "w5-l5/a-dob"]),
    choose(HEAR, ["05/13/1990", "05/30/1990", "05/03/1990"], 0, audio="b1", tags=True, explain="May thirteenth, nineteen ninety: ngày 13 tháng 5 năm 1990.", review=["w5-l3/13th", "w5-l4/1990"]),
    choose(HEAR, ["10/21/1978", "10/21/1987", "11/21/1978"], 0, at=1, audio="b2", tags=True, explain="October twenty-first, nineteen seventy-eight: ngày 21 tháng 10 năm 1978.", review=["w5-l3/21st", "w5-l1/10"]),
    choose(HEAR, ["03/30/1985", "03/13/1985", "05/30/1985"], 0, at=2, audio="b3", tags=True, explain="March thirtieth, nineteen eighty-five: ngày 30 tháng 3 năm 1985.", review=["w5-l3/30th", "w5-l1/3"]),
    choose(HEAR, ["12/02/2005", "12/02/2015", "02/12/2005"], 0, audio="b4", tags=True, explain="December second, two thousand five: ngày 2 tháng 12 năm 2005.", review=["w5-l4/2005", "w5-l1/12"]),
    choose("Câu hỏi nào cần câu trả lời có cả năm sinh?", ["When is your birthday?", "What's your date of birth?", "What's the date today?"], 1,
           explain="Date of birth luôn gồm tháng, ngày và năm sinh.", review=["w5-l5/q-dob"]),
    choose("DOB trên mẫu đơn nghĩa là gì?", ["ngày sinh", "ngày hôm nay", "ngày hẹn"], 0, at=1, row=True, explain="DOB là chữ viết tắt của date of birth.", review=["w5-l5/dob"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Ngày sinh của chị là gì?\"", ["of", "What's", "birth", "date", "your"], ["What's", "your", "date", "of", "birth"],
          "q_dob", "Ngày sinh của chị là gì?", review=["w5-l5/q-dob"]),
    order("Bấm lần lượt các phần để xếp thành ngày sinh 05/03/1990.", ["nineteen ninety", "third", "May"], ["May", "third", "nineteen ninety"],
          "a_dob", "Mùng ba tháng Năm, năm 1990.", review=["w5-l5/a-dob"]),
])

L.say("q_last", "What's your last name?", "staff", contour="fall")
L.say("a_last", "Nguyen.", "lan")
L.say("q_or", "May third or May thirtieth?", "staff")
L.say("a_or", "May third.", "lan")
L.say("q_verify", "Can you verify your address?", "staff", contour="rise")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Trong hai câu thu âm đầu, bạn nói ngày sinh thật của mình. Câu mẫu là ngày sinh của Lan, để bạn nghe nhịp của câu."),
    speak("dob", "Nhân viên hỏi ngày sinh của bạn. Bạn trả lời: tháng, ngày, năm.", "a_dob", "[tháng] [ngày], [năm sinh của bạn]", ask="q_dob",
          focus="Nghe xem bạn có nói đủ ba phần theo thứ tự tháng, ngày, năm, và ngày là số thứ tự không.", check=False),
    speak("digits", "Nhân viên nghe chưa rõ. Bạn nhắc lại ngày sinh của mình bằng ba nhóm số.", "digits", "[hai số của tháng], [hai số của ngày], [năm sinh]",
          focus="Nghe xem ba nhóm số của bạn có tách bạch không.", check=False),
    quick("pharmacy", ["Bây giờ bạn tập đáp ngay, trong vai Lan Nguyen, sinh ngày 3 tháng 5 năm 1990. Nhân viên hiệu thuốc hỏi theo thứ tự bất kỳ.",
                       "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_last", "a_last", "Nguyen.", ["w1-l3/last-name"]),
        ("q_dob", "a_dob", "May third, nineteen ninety.", ["w5-l5/a-dob"]),
        ("q_or", "a_or", "May third.", ["w5-l3/may-third"]),
        ("q_birthday", "a_birthday", "It's on May third.", ["w5-l1/when-birthday"]),
        ("q_verify", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Chị xác nhận lại địa chỉ được không?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
])

L.part("viet", "Viết", [
    datenum("b5", "07/14/1969", prompt="Nghe một ngày sinh rồi gõ lại bằng chữ số theo kiểu Mỹ: tháng, ngày, năm.", note="Bạn gõ 7/14/1969 hay 07/14/1969 đều được.", review=["w5-l5/a-dob"]),
    dictation("q_dob", "What's your date of birth?", review=["w5-l5/q-dob"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ ngày sinh của bạn bằng chữ, theo mẫu tháng, ngày, năm.", "example": "May 3, 1990",
     "pattern": "\\b(january|february|march|april|may|june|july|august|september|october|november|december) [0-9]{1,2}(st|nd|rd|th)?,? (19|20)[0-9]{2}\\b",
     "patternOk": "Đúng rồi. Ngày sinh của bạn viết đúng mẫu: tên tháng, ngày, rồi năm.",
     "patternHelp": "Bạn viết tên tháng đầy đủ, rồi ngày bằng chữ số, rồi năm có bốn chữ số. Ví dụ:"},
])

for id, en, vi, a in [
    ("q-dob", "What's your date of birth?", "Ngày sinh của bạn là gì?", "q_dob"), ("a-dob", "May third, nineteen ninety.", "Mùng ba tháng Năm, năm 1990.", "a_dob"),
    ("dob", "date of birth", "ngày sinh (viết tắt: DOB)", "dob"), ("digits", "Zero five, zero three, nineteen ninety.", "05/03/1990, đọc từng nhóm số", "digits"),
    ("on-may-third", "It's on May third.", "Vào mùng ba tháng Năm.", "a_birthday"),
]:
    L.card(id, en, vi, a)
L.save()
