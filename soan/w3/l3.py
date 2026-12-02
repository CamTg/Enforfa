import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import words, price

L = Lesson(
    "w3-l3", "Twelve fifty",
    "Hết bài này, bạn đếm được mọi số từ 21 đến 99 và nghe ra một giá tiền có cả đô lẫn xu.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ở quầy tính tiền nghe ba lượt, và tám số ghép làm mẫu",
    realTask="Hôm nay, bạn lấy một hóa đơn cũ hoặc đứng trước một kệ hàng, rồi đọc to năm giá tiền theo cách đọc gọn, như twelve fifty.",
    canDo=["Đếm các số từ 21 đến 99.", "Nghe ra giá tiền đọc gọn, như twelve fifty là $12.50.", "Hiểu cách đọc đủ: twelve dollars and fifty cents."],
)

dlg = L.dialogue("Hai mươi bốn đô chín mươi chín", [
    ("staff", "d1", "Your total is twenty-four ninety-nine.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("twenty-four ninety-nine.", "24 đô 99.")], "Tổng cộng của chị là 24 đô 99."),
    ("lan", "d2", "Sorry? Can you say that again?", [("Sorry?", "chị nói gì cơ?"), ("Can you", "chị có thể"), ("say that", "nói câu đó"), ("again?", "lần nữa không?")], "Chị nói gì cơ? Chị nói lại được không?"),
    ("staff", "d3", "Twenty-four ninety-nine. Twenty-four dollars and ninety-nine cents.", [("Twenty-four ninety-nine.", "24 đô 99."), ("Twenty-four dollars", "hai mươi bốn đô"), ("and", "và"), ("ninety-nine cents.", "chín mươi chín xu.")], "24 đô 99. Hai mươi bốn đô và chín mươi chín xu."),
    ("lan", "d4", "OK. Here you go.", [("OK.", "vâng."), ("Here you go.", "tiền đây ạ.")], "Vâng. Tiền đây ạ."),
])
L.audio["d2"]["contour"] = "rise"

SAMPLES = [21, 35, 42, 47, 58, 63, 76, 99]
for n in SAMPLES:
    L.say(f"n{n}", words(n), "af_bella")

# Giá tiền: người thu ngân đọc gọn.
def p(dollars, cents, who="staff"):
    id = f"p{dollars}{cents:02d}" if cents else f"p{dollars}"
    return L.say(id, price(dollars, cents), who)

for d, c in [(12, 50), (5, 99), (24, 99), (0, 75), (3, 5), (3, 50), (20, 0), (8, 75), (30, 15)]:
    p(d, c)
L.say("full1250", "twelve dollars and fifty cents", "staff")
L.word("cents")

L.part("nghe", "Nghe", [
    text("Giá có đô và xu", "Lần này tổng tiền của Lan có cả đô lẫn xu, và Lan nhờ người thu ngân nói lại. Bạn nghe đoạn hội thoại ba lượt, rồi nghe tám số ghép làm mẫu."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Tám số ghép", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": f"n{n}", "chunks": [{"en": words(n), "vi": str(n), "audio": f"n{n}"}]} for n in SAMPLES]},
])

L.part("hoc", "Học", [
    text("Số ghép",
         "Từ 21 đến 99, bạn nói số chục rồi số đơn vị: {{n21|21}}, {{n35|35}}, {{n99|99}}. Khi viết bằng chữ, giữa hai phần có gạch nối.",
         "Bạn đã biết tám số tròn chục và chín số đầu, nên bạn đếm được mọi số tới 99."),
    text("Giá tiền đọc gọn",
         "Ở quầy, giá tiền thường được đọc gọn thành hai số: số đầu là đô, số sau là xu. [[$12.50]] đọc là {{p1250|12 đô 50}}.",
         "[[$5.99]] đọc là {{p599}}. [[$24.99]] đọc là {{p2499}}."),
    text("Cách đọc đủ",
         "Cách đọc đủ có thêm dollars và cents: {{full1250|mười hai đô và năm mươi xu}}.",
         "Người thu ngân hay đọc đủ khi bạn hỏi lại, như trong đoạn hội thoại: {{d3}}"),
    text("cents",
         "{{cents|xu}} là đơn vị nhỏ của tiền Mỹ: 100 xu bằng 1 đô. Giá dưới 1 đô chỉ đọc số xu: [[$0.75]] là {{p075|bảy mươi lăm xu}}.",
         "cents kết thúc bằng ba phụ âm liền nhau: /n/, /t/ và /s/. Bạn đọc đủ tiếng xì ở cuối."),
    text("Số xu nhỏ hơn 10",
         "Khi số xu nhỏ hơn 10, người ta đọc số 0 là oh, như trong số điện thoại ở tuần 1: [[$3.05]] là {{p305}}.",
         "Bạn so với [[$3.50]], đọc là {{p350}}."),
    text("Giá chẵn",
         "Giá không có xu thì đọc số đô rồi thêm dollars: [[$20]] là {{p20|hai mươi đô}}."),
])

HEAR = "Nghe một số rồi chọn số bạn vừa nghe."
PRICE = "Nghe một giá tiền rồi chọn nhãn đúng."
L.part("luyen", "Luyện", [
    choose(HEAR, ["47", "74"], 0, audio="n47", row=True, explain="forty-seven: số chục forty đứng trước, rồi tới seven.", review=["w3-l2/40", "w3-l3/21"]),
    choose(HEAR, ["36", "63"], 1, audio="n63", row=True, explain="sixty-three: số chục sixty đứng trước, rồi tới three.", review=["w3-l2/60", "w3-l3/21"]),
    choose(HEAR, ["58", "85"], 0, audio="n58", row=True, explain="fifty-eight: số chục fifty đứng trước, rồi tới eight.", review=["w3-l2/50", "w3-l3/21"]),
    choose(PRICE, ["$12.50", "$12.15", "$20.50"], 0, at=1, audio="p1250", row=True, tags=True, explain="twelve fifty: 12 đô và 50 xu.", review=["w3-l3/twelve-fifty", "w3-l2/13-30"]),
    choose(PRICE, ["$5.99", "$9.59"], 0, at=1, audio="p599", row=True, tags=True, explain="five ninety-nine: 5 đô và 99 xu.", review=["w3-l3/99"]),
    choose(PRICE, ["$0.75", "$75"], 0, audio="p075", row=True, tags=True, explain="seventy-five cents: có chữ cents, nên đây là 75 xu.", review=["w3-l3/75-cents", "w3-l3/cents"]),
    choose(PRICE, ["$3.05", "$3.50"], 1, audio="p350", row=True, tags=True, explain="three fifty là $3.50. Còn $3.05 đọc là three oh five.", review=["w3-l3/oh-five"]),
    order("Bấm lần lượt các chữ để xếp thành cách đọc đủ của giá $12.50.", ["cents", "twelve", "and", "fifty", "dollars"], ["twelve", "dollars", "and", "fifty", "cents"], "full1250", "mười hai đô và năm mươi xu", review=["w3-l3/full"]),
    choose("Nhãn này đọc gọn thế nào?", ["eight twenty-five", "eighty-two five", "eight two five"], 0, at=2, tag="$8.25",
           explain="Số đô đọc trước, rồi tới số xu: eight twenty-five.", review=["w3-l3/twelve-fifty"]),
])

L.say("m1250", "twelve fifty", "lan")
L.say("m599", "five ninety-nine", "lan")
L.say("m2499", "twenty-four ninety-nine", "lan")
READ = "Đọc giá trên nhãn theo cách đọc gọn."
L.part("noi", "Nói", [
    text(None, "Bạn nhìn nhãn giá, nghe câu mẫu, rồi thu âm cách đọc gọn của mình. Sau đó bạn nghe lại và so với mẫu."),
    speak("p1", READ, "m1250", "twelve fifty", tag="$12.50", focus="Nghe xem số xu của bạn là fifty, đuôi ngắn, hay đã thành fifteen."),
    speak("p2", READ, "m599", "five ninety-nine", tag="$5.99", focus="Nghe xem bạn có đọc đủ âm /v/ cuối five và âm /n/ cuối nine không."),
    speak("p3", READ, "m2499", "twenty-four ninety-nine", tag="$24.99", focus="Nghe xem bạn có đọc thành hai số rõ ràng, twenty-four rồi ninety-nine, không."),
    speak("again", "Người thu ngân báo tổng tiền mà bạn nghe chưa kịp. Bạn nhờ nói lại.", "d2", "Sorry? Can you say that again?", ask="d1",
          focus="Nghe xem giọng bạn có lên ở cuối câu không."),
])

NUM = "Nghe một giá tiền rồi gõ lại bằng chữ số."
L.part("viet", "Viết", [
    number("p875", "8.75", prompt=NUM, note="Bạn gõ 8.75 hay $8.75 đều được.", review=["w3-l3/twelve-fifty"]),
    number("p1250", "12.50", prompt=NUM, review=["w3-l3/twelve-fifty"]),
    number("p3015", "30.15", prompt=NUM, review=["w3-l2/13-30"]),
    dictation("full1250", "twelve dollars and fifty cents", prompt="Nghe cách đọc đủ của một giá tiền rồi gõ lại bằng chữ.", review=["w3-l3/full", "w3-l3/cents"]),
])

for id, en, vi, a in [
    ("21", "twenty-one", "21", "n21"), ("35", "thirty-five", "35", "n35"), ("99", "ninety-nine", "99", "n99"),
    ("cents", "cents", "xu (100 xu bằng 1 đô)", "cents"),
    ("twelve-fifty", "twelve fifty", "$12.50 (cách đọc gọn)", "p1250"),
    ("full", "twelve dollars and fifty cents", "$12.50 (cách đọc đủ)", "full1250"),
    ("75-cents", "seventy-five cents", "$0.75", "p075"),
    ("oh-five", "three oh five", "$3.05", "p305"),
]:
    L.card(id, en, vi, a)
L.save()
