import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import year

L = Lesson(
    "w5-l4", "Cách đọc năm",
    "Hết bài này, bạn đọc được một năm bất kỳ, như nineteen ninety hay two thousand five, và nghe ra nineteen ninety với nineteen nineteen.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và mười năm làm mẫu",
    realTask="Hôm nay, bạn nói to năm sinh của mình và của ba người thân bằng tiếng Anh. Bạn tập cho tới khi nói năm sinh của mình mà không phải dừng lại nghĩ.",
    canDo=["Đọc năm theo hai nửa: nineteen ninety.", "Đọc các năm từ 2000: two thousand five, twenty fifteen.", "Nghe ra nineteen ninety với nineteen nineteen."],
)

dlg = L.dialogue("Năm nào", [
    ("staff", "d1", "What year?", [("What year?", "năm nào ạ?")], "Năm nào ạ?"),
    ("lan", "d2", "Nineteen ninety.", [("Nineteen ninety.", "một chín chín mươi.")], "Một chín chín mươi."),
    ("staff", "d3", "Nineteen ninety or nineteen nineteen?", [("Nineteen ninety", "một chín chín mươi"), ("or", "hay"), ("nineteen nineteen?", "một chín mười chín?")], "1990 hay 1919 ạ?"),
    ("lan", "d4", "Nineteen ninety. One, nine, nine, zero.", [("Nineteen ninety.", "một chín chín mươi."), ("One, nine, nine, zero.", "một, chín, chín, không.")], "1990. Một, chín, chín, không."),
    ("staff", "d5", "Thank you.", [("Thank you.", "cảm ơn chị.")], "Cảm ơn chị."),
])
# Không có dấu hỏi cuối: giọng af_jessica thêm âm "s" sau âm mũi đứng trước dấu câu.
L.audio["d3"]["ipa"] = "nˈaɪntiːn nˈaɪnti ɔːɹ nˈaɪntiːn nˌaɪntˈiːn"
L.audio["d4"]["ipa"] = "nˈaɪntiːn nˈaɪnti. wˈʌn, nˈaɪn, nˈaɪn, zˈɪɹoʊ."

YEARS = [1975, 1985, 1990, 1999, 2000, 2005, 2010, 2015, 2024, 1908]
def y(n, who="af_bella", **kw):
    return L.say(f"y{n}", year(n), who, **kw)
for n in YEARS:
    y(n)
y(1919, ipa="nˈaɪntiːn nˌaɪntˈiːn.")
y(1980); y(1918, ipa="nˈaɪntiːn ˌeɪtˈiːn."); y(2013, ipa="twˈɛnti θˌɜːtˈiːn."); y(2030); y(1960); y(1916, ipa="nˈaɪntiːn sˌɪkstˈiːn.")
for n in (1990, 1919, 1980, 1918, 2013, 2030):
    L.audio[f"y{n}__2"] = {**L.audio[f"y{n}"], "voice": "am_michael"}
    L.audio[f"y{n}__3"] = {**L.audio[f"y{n}"], "voice": "am_adam"}
L.audio["y1980__2"]["voice"] = "af_sarah"   # giọng am_michael đọc eighty ở đây không rõ
L.word("year")
L.say("what_year", "What year?", "staff")

L.part("nghe", "Nghe", [
    text("1990 hay 1919", "Nhân viên hỏi năm sinh của Lan và nghe chưa rõ. Bạn nghe đoạn hội thoại ba lượt, rồi nghe mười năm làm mẫu."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Mười năm làm mẫu", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": f"y{n}", "chunks": [{"en": year(n), "vi": str(n), "audio": f"y{n}"}]} for n in YEARS]},
])

L.part("hoc", "Học", [
    text("Chia năm làm hai nửa",
         "Tiếng Anh đọc {{year|năm}} thành hai số có hai chữ số. 1990 là 19 và 90: {{y1990}}. 1985 là 19 và 85: {{y1985}}.",
         "Cách đọc này giống cách đọc giá tiền và giờ bạn đã học: twelve fifty, seven thirty."),
    text("Khi nửa sau nhỏ hơn 10",
         "Khi nửa sau nhỏ hơn 10, số 0 đọc là oh: 1908 là {{y1908}}."),
    text("Từ năm 2000 tới 2009",
         "Năm 2000 là {{y2000}}. Chín năm tiếp theo đọc là two thousand rồi tới số lẻ: 2005 là {{y2005}}."),
    text("Từ năm 2010 trở đi",
         "Từ 2010, người ta lại chia hai nửa: 2010 là {{y2010}}, 2015 là {{y2015}}, 2024 là {{y2024}}.",
         "Bạn cũng sẽ nghe two thousand fifteen. Cả hai cách đều đúng."),
    text("teen và ty trong năm",
         "Cặp teen và ty lại có mặt: {{y1990}} là 1990, còn {{y1919}} là 1919. Với năm sinh, nhầm cặp này là lệch mấy chục tuổi.",
         "Khi người nghe chưa chắc, bạn đọc từng chữ số, như Lan: {{d4}}"),
])

for w in ("four", "fourth", "late", "let", "ten", "tenth"):
    L.word(w, vary=True)
L.say("t715", "seven fifteen", "af_bella", teen=True)
L.say("t715__2", "seven fifteen", "minh", teen=True)
HEAR = "Nghe một năm rồi chọn năm đúng."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới các năm", "Bốn câu đầu ôn lại các cặp của bài 2 và của tuần 4. Sau đó bạn nghe năm.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain="fourth có âm /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["ten", "tenth"], 0, audio="ten", row=True, vary=True, explain="ten không có /θ/ ở cuối.", review=["w5-l2/10th"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["late", "let"], 1, audio="let", row=True, vary=True, explain="let có âm /ɛ/ ngắn.", review=["w4-l2/let"]),
    choose("Nghe một giờ rồi chọn đồng hồ đúng.", ["7:15", "7:50"], 0, audio="t715", row=True, tags=True, vary=True, explain="seven fifteen: fifteen có âm /n/ ở cuối.", review=["w4-l4/715-750"]),
    choose(HEAR, ["1990", "1919"], 0, audio="y1990", row=True, vary=True, explain="nineteen ninety: ninety có đuôi ngắn, không có /n/ ở cuối.", review=["w5-l4/1990"]),
    choose(HEAR, ["1990", "1919"], 1, audio="y1919", row=True, vary=True, explain="nineteen nineteen: nửa sau có /n/ ở cuối và đuôi dài.", review=["w5-l4/1990"]),
    choose(HEAR, ["1980", "1918"], 0, audio="y1980", row=True, vary=True, explain="nineteen eighty: eighty có đuôi ngắn.", review=["w5-l4/1990", "w3-l2/80"]),
    choose(HEAR, ["2013", "2030"], 0, audio="y2013", row=True, vary=True, explain="twenty thirteen: thirteen có /n/ ở cuối.", review=["w5-l4/2015", "w3-l2/13-30"]),
    choose(HEAR, ["2013", "2030"], 1, audio="y2030", row=True, vary=True, explain="twenty thirty: thirty có đuôi ngắn.", review=["w5-l4/2015", "w3-l2/13-30"]),
    choose(HEAR, ["2005", "2015", "2050"], 0, at=1, audio="y2005", row=True, explain="two thousand five: 2005.", review=["w5-l4/2005"]),
    choose(HEAR, ["1960", "1916", "1966"], 0, audio="y1960", row=True, explain="nineteen sixty: 1960.", review=["w5-l4/1990", "w3-l2/60"]),
    choose("Năm này đọc thế nào?", ["nineteen seventy-five", "one nine seven five", "nineteen hundred seventy-five"], 0, tag="1975",
           explain="Chia làm hai nửa, 19 và 75: nineteen seventy-five.", review=["w5-l4/1990"]),
    choose("Năm này đọc thế nào?", ["twenty oh eight", "two thousand eight", "twenty eight"], 1, tag="2008",
           explain="Từ 2001 tới 2009 đọc là two thousand rồi tới số lẻ.", review=["w5-l4/2005"]),
])

L.say("m1990", "nineteen ninety", "lan")
L.say("m2005", "two thousand five", "lan")
L.say("m2015", "twenty fifteen", "lan", teen=True)
READ = "Bạn nhìn năm trên nhãn rồi đọc thành tiếng."
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("y1", READ, "m1990", "nineteen ninety", tag="1990", focus="Nghe xem ninety của bạn có đuôi ngắn, không có /n/ ở cuối không.", check=False),
    speak("y2", READ, "m2005", "two thousand five", tag="2005", focus="Nghe xem đầu thousand có âm /θ/, và cuối five có /v/ không."),
    speak("y3", READ, "m2015", "twenty fifteen", tag="2015", focus="Nghe xem fifteen của bạn có âm /n/ ở cuối và đuôi dài không.", check=False),
    speak("mine", "Nói năm sinh của bạn.", "m1990", "[năm sinh của bạn]", ask="what_year", focus="Nghe xem bạn có đọc năm thành hai nửa rõ ràng không.", check=False),
])

NUM = "Nghe một năm rồi gõ lại bằng chữ số."
L.part("viet", "Viết", [
    number("y1985", "1985", prompt=NUM, review=["w5-l4/1990"]),
    number("y2005", "2005", prompt=NUM, review=["w5-l4/2005"]),
    number("y1919", "1919", prompt=NUM, vary=True, review=["w5-l4/1990"]),
    number("y2024", "2024", prompt=NUM, review=["w5-l4/2015"]),
])

for id, en, vi, a in [
    ("1990", "nineteen ninety", "1990", "y1990"), ("1908", "nineteen oh eight", "1908", "y1908"), ("2000", "two thousand", "2000", "y2000"),
    ("2005", "two thousand five", "2005", "y2005"), ("2015", "twenty fifteen", "2015", "y2015"),
    ("year", "year", "năm /jɪr/", "year"), ("what-year", "What year?", "Năm nào?", "what_year"),
]:
    L.card(id, en, vi, a)
L.save()
