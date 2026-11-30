import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w4-l5", "Đọc biển giờ mở cửa",
    "Hết bài này, bạn đọc được một biển giờ mở cửa, nhận ra tên viết tắt của bảy ngày trong tuần, và hỏi được một nơi có đang mở cửa không.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và tên bảy ngày trong tuần",
    realTask="Hôm nay, bạn tìm biển giờ mở cửa của một nơi bạn hay tới, trên cửa hoặc trên mạng, rồi đọc to từng dòng. Bạn ghi lại giờ đóng cửa của hôm nay.",
    canDo=["Đọc một biển giờ mở cửa có Mon–Fri, Sat, Sun.", "Hiểu OPEN và CLOSED.", "Hỏi Is the store open now? và hiểu câu trả lời."],
)

dlg = L.dialogue("Trước cửa hàng", [
    ("minh", "d1", "Is the store open now?", [("Is the store", "cửa hàng có"), ("open", "mở cửa"), ("now?", "bây giờ không?")], "Bây giờ cửa hàng có mở cửa không?"),
    ("lan", "d2", "No. It's closed.", [("No.", "không."), ("It's closed.", "nó đóng cửa rồi.")], "Không. Nó đóng cửa rồi."),
    ("minh", "d3", "Closed? It's nine thirty.", [("Closed?", "đóng cửa à?"), ("It's", "bây giờ là"), ("nine thirty.", "chín giờ ba mươi mà.")], "Đóng cửa à? Chín giờ ba mươi rồi mà."),
    ("lan", "d4", "It's Sunday. It's open from ten to two.", [("It's Sunday.", "hôm nay là Chủ nhật."), ("It's open", "nó mở cửa"), ("from ten to two.", "từ mười giờ tới hai giờ.")], "Hôm nay là Chủ nhật. Nó mở cửa từ mười giờ tới hai giờ."),
])
L.audio["d1"]["contour"] = "rise"

DAYS = [("Monday", "Mon", "thứ Hai", "/ˈmʌndeɪ/"), ("Tuesday", "Tue", "thứ Ba", "/ˈtuːzdeɪ/"), ("Wednesday", "Wed", "thứ Tư", "/ˈwɛnzdeɪ/"), ("Thursday", "Thu", "thứ Năm", "/ˈθɜːrzdeɪ/"),
        ("Friday", "Fri", "thứ Sáu", "/ˈfraɪdeɪ/"), ("Saturday", "Sat", "thứ Bảy", "/ˈsætərdeɪ/"), ("Sunday", "Sun", "Chủ nhật", "/ˈsʌndeɪ/")]
for full, _, _, _ in DAYS:
    L.word(full.lower(), full)
L.say("is_open", "Is the store open now?", "minh", contour="rise")
L.say("its_open", "It's open.", "lan")
L.say("its_closed", "It's closed.", "lan")
L.say("mon_fri", "Monday to Friday", "lan")
L.say("open_10_2", "It's open from ten to two.", "lan")
L.word("now")

SIGN = "Mon–Fri   9 AM – 6 PM|Sat   10 AM – 4 PM|Sun   CLOSED"
L.part("nghe", "Nghe", [
    text("Cửa hàng chưa mở", "Sáng Chủ nhật, Minh và Lan tới một cửa hàng. Bạn nghe đoạn hội thoại ba lượt, rồi nghe tên bảy ngày trong tuần.",
         "Tuần này bạn chỉ cần nhận ra tên các ngày khi đọc biển. Tới tuần 9 bạn sẽ luyện nói các tên này."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Bảy ngày trong tuần", "layout": "list",
     "lines": [{"speaker": "doc", "audio": full.lower(), "chunks": [{"en": full, "vi": f"{abbr} · {vi} · {show}", "audio": full.lower()}]} for full, abbr, vi, show in DAYS]},
])

L.part("hoc", "Học", [
    text("OPEN và CLOSED",
         "Trên cửa thường có một trong hai biển: [[OPEN]] là đang mở cửa, [[CLOSED]] là đã đóng cửa.",
         "Khi nói, bạn dùng It's: {{its_open|Nó đang mở cửa.}} {{its_closed|Nó đóng cửa rồi.}}"),
    text("Một biển giờ mở cửa",
         "Biển giờ mở cửa ghi ngày ở bên trái và giờ ở bên phải: [[" + SIGN + "]]",
         "Dòng đầu cho biết từ thứ Hai tới thứ Sáu, nơi này mở từ 9 giờ sáng tới 6 giờ chiều. Thứ Bảy mở từ 10 giờ tới 4 giờ. Chủ nhật đóng cửa cả ngày.",
         "Trên biển, AM và PM thường viết hoa và không có dấu chấm."),
    text("Tên ngày viết tắt",
         "Trên biển, tên ngày thường chỉ còn ba chữ cái đầu: Mon, Tue, Wed, Thu, Fri, Sat, Sun. Có nơi viết Tues và Thurs.",
         "Dấu gạch giữa hai ngày đọc là to: Mon–Fri là {{mon_fri|từ thứ Hai tới thứ Sáu}}.",
         "Tên ngày trong tiếng Anh luôn viết hoa chữ đầu. Lịch ở Mỹ thường bắt đầu tuần bằng Chủ nhật."),
    text("Hỏi một nơi có đang mở cửa không",
         "{{is_open|Bây giờ cửa hàng có mở cửa không?}} dùng khuôn Is…? bạn đã học ở tuần 2. {{now}} nghĩa là bây giờ.",
         "Câu trả lời có thể kèm khoảng giờ: {{open_10_2|Nó mở cửa từ mười giờ tới hai giờ.}}"),
    text("Cách học: ghi con số xuống ngay",
         "Giờ giấc và con số rất dễ quên sau vài phút. Khi nghe một giờ hẹn hay giờ mở cửa, bạn ghi ngay vào điện thoại hoặc một mảnh giấy, rồi đọc lại cho người kia nghe.",
         "Người kia sẽ sửa nếu bạn ghi sai, và bạn có luôn một ghi chú để xem lại."),
])

L.say("q_sat", "We're open Monday to Friday, from nine to six.", "boss")
L.say("q_sun", "Sorry, we're closed on Sunday.", "boss")
ASK = "Bạn nhìn biển rồi trả lời."
L.part("luyen", "Luyện", [
    choose(f"{ASK} Thứ Bảy, nơi này đóng cửa lúc mấy giờ?", ["4 giờ chiều", "6 giờ chiều", "10 giờ sáng"], 0, at=1, tag=SIGN,
           explain="Dòng Sat ghi 10 AM – 4 PM, nên thứ Bảy đóng cửa lúc 4 giờ chiều.", review=["w4-l5/sat"]),
    choose(f"{ASK} Bây giờ là 5 giờ chiều thứ Tư. Nơi này có mở cửa không?", ["Có", "Không"], 0, tag=SIGN, row=True,
           explain="Wed nằm trong khoảng Mon–Fri, và 5 giờ chiều còn trước 6 PM.", review=["w4-l5/wed", "w4-l5/mon-fri"]),
    choose(f"{ASK} Bây giờ là 9 giờ 30 sáng thứ Bảy. Nơi này có mở cửa không?", ["Có", "Không"], 1, tag=SIGN, row=True,
           explain="Thứ Bảy nơi này mở lúc 10 AM, nên 9 giờ 30 còn chưa mở.", review=["w4-l5/sat"]),
    choose(f"{ASK} Ngày nào nơi này đóng cửa cả ngày?", ["Chủ nhật", "Thứ Bảy", "Thứ Hai"], 0, at=2, tag=SIGN, row=True,
           explain="Dòng Sun ghi CLOSED.", review=["w4-l5/sun"]),
    choose("Thu trên biển là ngày nào?", ["thứ Năm", "thứ Ba", "thứ Sáu"], 0, at=1, row=True, explain="Thu là Thursday, thứ Năm. Tue là Tuesday, thứ Ba.", review=["w4-l5/thu", "w4-l5/tue"]),
    choose("Nghe một tên ngày rồi chọn cách viết tắt của ngày ấy.", ["Tue", "Thu", "Sat"], 0, audio="tuesday", row=True, explain="Tuesday viết tắt là Tue.", review=["w4-l5/tue"]),
    choose("Nghe một tên ngày rồi chọn cách viết tắt của ngày ấy.", ["Sun", "Sat", "Mon"], 0, at=1, audio="sunday", row=True, explain="Sunday viết tắt là Sun.", review=["w4-l5/sun"]),
    choose("Nghe câu của nhân viên rồi chọn biển đúng.", ["Mon–Fri   9 AM – 6 PM", "Mon–Sat   9 AM – 6 PM", "Mon–Fri   6 AM – 9 PM"], 0, audio="q_sat", tags=True,
           explain="Monday to Friday, from nine to six.", review=["w4-l5/mon-fri", "w4-l3/from-to"]),
    choose("Nghe câu của nhân viên. Chủ nhật bạn có tới nơi ấy được không?", ["Được", "Không"], 1, audio="q_sun", row=True,
           explain="We're closed on Sunday: Chủ nhật đóng cửa.", review=["w4-l4/were-closed", "w4-l5/sun"]),
    choose("Nghe câu hỏi. Bạn đang đứng trước biển CLOSED. Bạn đáp thế nào?", ["No. It's closed.", "Yes, it is.", "It's nine thirty."], 0, at=2, audio="is_open",
           explain="Câu hỏi là cửa hàng có mở không, và biển ghi CLOSED.", review=["w4-l5/is-open", "w4-l5/its-closed"]),
])

L.say("q_time", "What time is it?", "minh", contour="fall")
L.say("a_time", "It's nine thirty.", "lan")
L.say("q_10_2", "Is it open from ten to two?", "minh", contour="rise")
L.say("yes_it_is", "Yes, it is.", "lan")
L.say("q_when", "When does it close?", "minh", contour="fall")
L.say("m_again", "Sorry? Can you say that again?", "lan", contour="rise")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Hỏi xem bây giờ cửa hàng có mở cửa không.", "is_open", "Is the store open now?", focus="Nghe xem giọng bạn có lên ở cuối câu không."),
    speak("closed", "Minh hỏi cửa hàng có mở không. Bạn thấy biển CLOSED.", "d2", "No. It's closed.", ask="d1", tag="CLOSED", focus="Nghe xem cuối closed có đủ /z/ rồi /d/ không."),
    speak("hours", "Đọc dòng này của biển giờ mở cửa thành một câu.", "open_10_2", "It's open from ten to two.", tag="Sun   10 AM – 2 PM", focus="Nghe xem cuối open và cuối ten có âm /n/ không."),
    quick("door", ["Bây giờ bạn tập đáp ngay. Bạn và Minh đứng trước một cửa hàng lúc 9 giờ 30 sáng Chủ nhật. Biển ghi CLOSED, và giờ mở cửa của Chủ nhật là 10 AM – 2 PM. Minh hỏi theo thứ tự bất kỳ.",
                   "Có một câu bạn chưa học. Gặp câu không hiểu, bạn nói Sorry? Can you say that again?"], [
        ("q_time", "a_time", "It's nine thirty.", ["w4-l1/its-730"]),
        ("is_open", "d2", "No. It's closed.", ["w4-l5/its-closed"]),
        ("q_10_2", "yes_it_is", "Yes, it is.", ["w2-l1/yes-it-is"]),
        ("q_when", "m_again", "Sorry? Can you say that again?", ["w2-l6/say-again"], "Câu này nghĩa là \"Khi nào thì nó đóng cửa?\" Bạn chưa học câu này, nên hỏi lại là cách đáp đúng."),
    ]),
])

L.part("viet", "Viết", [
    dictation("its_closed", "It's closed.", review=["w4-l5/its-closed"]),
    dictation("is_open", "Is the store open now?", review=["w4-l5/is-open"]),
    {"type": "write", "mode": "dictation", "prompt": "Nghe một tên ngày rồi gõ ba chữ cái viết tắt của ngày ấy.", "audio": "friday", "answer": "Fri", "review": ["w4-l5/fri"]},
])

for full, abbr, vi, show in DAYS:
    L.card(abbr.lower(), full, f"{vi} (viết tắt: {abbr}) {show}", full.lower())
for id, en, vi, a in [
    ("is-open", "Is the store open now?", "Bây giờ cửa hàng có mở cửa không?", "is_open"), ("its-open", "It's open.", "Nó đang mở cửa.", "its_open"),
    ("its-closed", "It's closed.", "Nó đóng cửa rồi.", "its_closed"), ("mon-fri", "Monday to Friday", "từ thứ Hai tới thứ Sáu (Mon–Fri)", "mon_fri"),
    ("now", "now", "bây giờ", "now"),
]:
    L.card(id, en, vi, a)
L.save()
