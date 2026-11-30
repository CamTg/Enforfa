import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import MONTHS, MONTH_SHOW

L = Lesson(
    "w5-l1", "Mười hai tháng",
    "Hết bài này, bạn nói được tên mười hai tháng, hỏi được When is your birthday? và trả lời với tháng sinh của mình.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và tên mười hai tháng",
    realTask="Hôm nay, bạn xem một tờ lịch hoặc lịch trên điện thoại bằng tiếng Anh và đọc to tên tháng này, tháng trước và tháng sau. Bạn hỏi một người When is your birthday? rồi nhắc lại tháng họ nói.",
    canDo=["Nói tên mười hai tháng.", "Hỏi When is your birthday? và đáp It's in… với tháng sinh.", "Nhận ra tên tháng viết tắt như Jan, Feb."],
)

dlg = L.dialogue("Sinh nhật", [
    ("minh", "d1", "When is your birthday?", [("When", "khi nào"), ("is your birthday?", "là sinh nhật của bạn?")], "Sinh nhật của bạn là khi nào?"),
    ("lan", "d2", "It's in May. And you?", [("It's", "nó"), ("in May.", "vào tháng Năm."), ("And you?", "còn bạn?")], "Vào tháng Năm. Còn bạn?"),
    ("minh", "d3", "It's in October.", [("It's", "nó"), ("in October.", "vào tháng Mười.")], "Vào tháng Mười."),
    ("lan", "d4", "October? It's October now!", [("October?", "tháng Mười à?"), ("It's October", "đang là tháng Mười"), ("now!", "bây giờ mà!")], "Tháng Mười à? Bây giờ đang là tháng Mười mà!"),
    ("minh", "d5", "Yes. My birthday is today.", [("Yes.", "ừ."), ("My birthday", "sinh nhật của tôi"), ("is today.", "là hôm nay.")], "Ừ. Sinh nhật tôi là hôm nay."),
    ("lan", "d6", "Happy birthday!", [("Happy birthday!", "chúc mừng sinh nhật!")], "Chúc mừng sinh nhật!"),
])
L.audio["d1"]["contour"] = "fall"

for m in MONTHS:
    L.word(m.lower(), m, vary=True)
VI = ["tháng Một", "tháng Hai", "tháng Ba", "tháng Tư", "tháng Năm", "tháng Sáu", "tháng Bảy", "tháng Tám", "tháng Chín", "tháng Mười", "tháng Mười một", "tháng Mười hai"]
ABBR = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
L.say("when_birthday", "When is your birthday?", "minh", contour="fall")
L.say("in_may", "It's in May.", "lan")
L.say("my_birthday", "My birthday is in May.", "lan")
L.say("happy_birthday", "Happy birthday!", "lan")
L.word("month"); L.word("birthday")

L.part("nghe", "Nghe", [
    text("Sinh nhật của Minh", "Minh và Lan hỏi nhau về sinh nhật. Bạn nghe đoạn hội thoại ba lượt, rồi nghe tên mười hai tháng."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Mười hai tháng", "layout": "list",
     "lines": [{"speaker": "doc", "audio": m.lower(), "chunks": [{"en": m, "vi": f"{vi} · {show}", "audio": m.lower()}]} for m, vi, show in zip(MONTHS, VI, MONTH_SHOW)]},
])

L.part("hoc", "Học", [
    text("Tháng có tên riêng",
         "Tiếng Việt gọi tháng bằng số. Trong tiếng Anh, mỗi {{month|tháng}} có một tên riêng, và tên ấy luôn viết hoa chữ đầu.",
         "Sáu tháng đầu năm: {{january}}, {{february}}, {{march}}, {{april}}, {{may}}, {{june}}.",
         "Sáu tháng cuối năm: {{july}}, {{august}}, {{september}}, {{october}}, {{november}}, {{december}}."),
    text("Chỗ nhấn",
         "Sáu tên tháng nhấn ở âm tiết đầu: JAN-u-ar-y, FEB-ru-ar-y, A-pril, AU-gust, cùng March, May và June chỉ có một âm tiết.",
         "Năm tên tháng nhấn ở âm tiết thứ hai: Ju-LY, Sep-TEM-ber, Oc-TO-ber, No-VEM-ber, De-CEM-ber. Bạn nghe lại: {{july}}, {{september}}, {{october}}."),
    text("Tên tháng viết tắt",
         "Trên lịch và mẫu đơn, tên tháng thường chỉ còn ba chữ cái đầu: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec.",
         "Có nơi viết Sept cho tháng Chín."),
    text("When is your birthday?",
         "{{birthday}} là sinh nhật. Bạn hỏi {{when_birthday|Sinh nhật của bạn là khi nào?}}",
         "When nghĩa là khi nào. Câu hỏi này xuống giọng ở cuối, như các câu hỏi với What và Where."),
    text("in và tháng",
         "Trước tên tháng, bạn dùng in: {{in_may|Vào tháng Năm.}} Câu đầy đủ là {{my_birthday|Sinh nhật tôi vào tháng Năm.}}",
         "Tuần này bạn học in cùng với tháng như một cụm: in May, in October. Ở tuần 4, at đi với giờ: at nine."),
    text("Happy birthday!",
         "Khi biết hôm nay là sinh nhật của ai, bạn nói {{happy_birthday|Chúc mừng sinh nhật!}}"),
])

HEAR = "Nghe tên một tháng. Đó là tháng mấy?"
def hear(m, options, **kw):
    right = options.index(m)
    return choose(HEAR, [str(o) for o in options], right, audio=MONTHS[m - 1].lower(), row=True, vary=True,
                  explain=f"{MONTHS[m - 1]} là {VI[m - 1]}.", review=[f"w5-l1/{m}"], **kw)
L.part("luyen", "Luyện", [
    hear(3, [3, 5, 8]),
    hear(6, [7, 6, 1]),
    hear(7, [6, 1, 7]),
    hear(9, [9, 11, 12]),
    hear(2, [1, 2, 10]),
    hear(8, [4, 10, 8]),
    choose("Tháng nào đứng ngay sau March?", ["April", "May", "February"], 0, at=1, row=True, explain="March là tháng Ba, April là tháng Tư.", review=["w5-l1/4"]),
    choose("Tháng nào đứng ngay trước December?", ["October", "January", "November"], 2, row=True, explain="November là tháng Mười một, December là tháng Mười hai.", review=["w5-l1/11"]),
    choose("Aug trên lịch là tháng nào?", ["April", "August", "October"], 1, row=True, explain="Aug là August, tháng Tám. April viết tắt là Apr.", review=["w5-l1/8", "w5-l1/4"]),
    choose("Tên tháng nào nhấn ở âm tiết thứ hai?", ["January", "August", "October"], 2, row=True, explain="Oc-TO-ber nhấn ở âm tiết thứ hai. JAN-u-ar-y và AU-gust nhấn ở âm tiết đầu.", review=["w5-l1/10"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's in May.", "It's at nine.", "I'm from Vietnam."], 0, at=1, audio="when_birthday",
           explain="When is your birthday? hỏi về sinh nhật, và câu đáp có in với tên tháng.", review=["w5-l1/when-birthday", "w5-l1/in-may"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Sinh nhật của bạn là khi nào?\"", ["your", "When", "birthday", "is"], ["When", "is", "your", "birthday"],
          "when_birthday", "Sinh nhật của bạn là khi nào?", review=["w5-l1/when-birthday"]),
])

L.say("m_1", "January, February, March, April, May, June.", "lan")
L.say("m_2", "July, August, September, October, November, December.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("first", "Đọc tên sáu tháng đầu năm.", "m_1", "January, February, March, April, May, June", focus="Nghe xem January và February của bạn có nhấn ở âm tiết đầu không.", check=False),
    speak("second", "Đọc tên sáu tháng cuối năm.", "m_2", "July, August, September, October, November, December", focus="Nghe xem July, September, October, November, December có nhấn ở âm tiết thứ hai không.", check=False),
    speak("ask", "Hỏi sinh nhật của một người.", "when_birthday", "When is your birthday?", focus="Nghe xem giữa birthday có âm /θ/ không, và giọng bạn có xuống ở cuối câu không."),
    speak("mine", "Nói tháng sinh của bạn.", "my_birthday", "My birthday is in [tháng sinh của bạn].", ask="when_birthday", focus="Nghe xem bạn có nhấn đúng âm tiết của tên tháng không.", check=False),
])

W = "Nghe tên một tháng rồi gõ lại. Bạn nhớ viết hoa chữ đầu."
L.part("viet", "Viết", [
    dictation("march", "March", prompt=W, review=["w5-l1/3"]),
    dictation("august", "August", prompt=W, review=["w5-l1/8"]),
    dictation("february", "February", prompt=W, review=["w5-l1/2"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ câu nói tháng sinh của bạn, theo mẫu My birthday is in…", "example": "My birthday is in May.",
     "pattern": "\\bmy birthday is in (january|february|march|april|may|june|july|august|september|october|november|december)\\b",
     "patternOk": "Đúng rồi. Câu của bạn đúng mẫu và có một tên tháng viết đúng.",
     "patternHelp": "Câu này cần bắt đầu bằng My birthday is in, rồi đến tên tháng viết đủ. Ví dụ:"},
])

for n, (m, vi, ab, show) in enumerate(zip(MONTHS, VI, ABBR, MONTH_SHOW), start=1):
    L.card(str(n), m, f"{vi} (viết tắt: {ab}) {show}", m.lower())
for id, en, vi, a in [
    ("when-birthday", "When is your birthday?", "Sinh nhật của bạn là khi nào?", "when_birthday"), ("in-may", "It's in May.", "Vào tháng Năm.", "in_may"),
    ("happy-birthday", "Happy birthday!", "Chúc mừng sinh nhật!", "happy_birthday"), ("month", "month", "tháng /mʌnθ/", "month"), ("birthday", "birthday", "sinh nhật /ˈbɜːrθdeɪ/", "birthday"),
]:
    L.card(id, en, vi, a)
L.save()
