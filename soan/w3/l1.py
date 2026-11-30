import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import SHOW

L = Lesson(
    "w3-l1", "Tổng cộng bao nhiêu?",
    "Hết bài này, bạn đếm được từ 11 đến 20, nghe ra tổng tiền người thu ngân đọc, và đáp được lời chào của họ.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ở quầy tính tiền nghe ba lượt, và mười số từ 11 đến 20",
    realTask="Lần tới đứng ở quầy tính tiền, bạn nghe người thu ngân đọc tổng tiền trước rồi mới nhìn màn hình, và xem mình nghe ra được phần nào.",
    canDo=["Đếm từ 11 đến 20.", "Nghe ra tổng tiền khi người thu ngân nói Your total is…", "Đáp Thanks. You, too. khi được chúc Have a nice day!"],
)

dlg = L.dialogue("Ở quầy tính tiền", [
    ("staff", "d1", "Hi. Do you have a bag?", [("Hi.", "chào chị."), ("Do you have", "chị có"), ("a bag?", "túi không?")], "Chào chị. Chị có túi không?"),
    ("lan", "d2", "Yes, I do.", [("Yes,", "có,"), ("I do.", "tôi có.")], "Có."),
    ("staff", "d3", "Your total is twelve dollars.", [("Your total", "tổng cộng của chị"), ("is", "là"), ("twelve dollars.", "mười hai đô.")], "Tổng cộng của chị là mười hai đô."),
    ("lan", "d4", "Twelve dollars. Here you go.", [("Twelve dollars.", "mười hai đô."), ("Here you go.", "tiền đây ạ.")], "Mười hai đô. Tiền đây ạ."),
    ("staff", "d5", "Thank you. Have a nice day!", [("Thank you.", "cảm ơn chị."), ("Have", "chúc chị có"), ("a nice day!", "một ngày tốt lành!")], "Cảm ơn chị. Chúc chị một ngày tốt lành!"),
    ("lan", "d6", "Thanks. You, too.", [("Thanks.", "cảm ơn."), ("You, too.", "chị cũng vậy nhé.")], "Cảm ơn. Chị cũng vậy nhé."),
])
L.audio["d1"]["contour"] = "rise"

NUMS = ["eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]
for w in NUMS:
    L.word(w)

L.part("nghe", "Nghe", [
    text("Ở quầy tính tiền", "Lan mua hàng xong và ra quầy tính tiền. Bạn nghe đoạn hội thoại ba lượt như mọi bài: lượt đầu có nghĩa của từng cụm, lượt hai có bản dịch cả câu, lượt ba chỉ có tiếng.",
         "Sau đoạn hội thoại, bạn nghe mười số từ 11 đến 20."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Các số từ 11 đến 20", "layout": "grid",
     "lines": [{"speaker": "doc", "audio": w, "chunks": [{"en": w, "vi": f"{n} · {SHOW[w]}", "audio": w}]} for n, w in enumerate(NUMS, start=11)]},
])

L.say("your_total", "Your total is…", "staff", ipa="jʊɹ tˈoʊɾəl ɪz")
L.word("dollars")
L.say("twelve_dollars", "twelve dollars", "lan")
L.say("nice_day", "Have a nice day!", "staff")
L.say("you_too", "You, too.", "lan")
L.part("hoc", "Học", [
    text("Your total is…",
         "{{your_total|Tổng cộng của bạn là…}} là câu người thu ngân nói khi báo số tiền bạn phải trả. Sau cụm này là một con số: {{d3|Tổng cộng của chị là mười hai đô.}}",
         "total nghĩa là tổng cộng. Tuần này bạn học cả cụm Your total is, chưa cần tách từng chữ."),
    text("Các số từ 11 đến 20",
         "{{eleven}} và {{twelve}} có tên riêng. Từ {{thirteen}} đến {{nineteen}}, số nào cũng kết thúc bằng teen. {{twenty}} là hai mươi.",
         "Bạn bấm nghe lần lượt: {{eleven}}, {{twelve}}, {{thirteen}}, {{fourteen}}, {{fifteen}}, {{sixteen}}, {{seventeen}}, {{eighteen}}, {{nineteen}}, {{twenty}}."),
    text("Ba số viết khác đi",
         "Phần lớn các số có teen là số gốc thêm teen: four thành {{fourteen}}, six thành {{sixteen}}.",
         "Ba số viết khác số gốc một chút: three thành {{thirteen}}, five thành {{fifteen}}, và eight thành {{eighteen}}, chỉ có một chữ t."),
    text("Đuôi teen",
         "Đuôi teen đọc dài, có âm /iː/ như trong eat ở tuần 1, và kết thúc bằng âm /n/. Bạn đọc đủ âm /n/ ấy: {{fourteen}}, {{sixteen}}.",
         "Bài 2 sẽ cho thấy vì sao âm /n/ này quan trọng."),
    text("dollars",
         "{{dollars|đô la}} là đơn vị tiền của Mỹ. Một đô là one dollar. Từ hai đô trở lên, bạn thêm s, và s ấy đọc là /z/ như trong keys ở tuần 2: {{twelve_dollars|mười hai đô}}."),
    text("Nhắc lại số tiền",
         "Trước khi đưa tiền, Lan nhắc lại số tiền: {{d4|Mười hai đô. Tiền đây ạ.}}",
         "Nhắc lại như vậy thì bạn biết ngay mình nghe đúng chưa: nếu bạn nghe sai, người thu ngân sẽ sửa. Câu Here you go bạn đã học ở tuần 2."),
    text("Chào khi ra về",
         "Ở cửa hàng, người thu ngân thường chào {{nice_day|Chúc bạn một ngày tốt lành!}} Bạn đáp {{you_too|Bạn cũng vậy nhé.}}"),
])

L.say("t14", "Your total is fourteen dollars.", "staff")
L.say("t19", "Your total is nineteen dollars.", "staff")
HEAR = "Nghe một số rồi chọn số bạn vừa nghe."
L.part("luyen", "Luyện", [
    choose(HEAR, ["12", "20"], 0, audio="twelve", row=True, explain="twelve là 12, còn twenty là 20.", review=["w3-l1/12"]),
    choose(HEAR, ["12", "20"], 1, audio="twenty", row=True, explain="twenty là 20, còn twelve là 12.", review=["w3-l1/20"]),
    choose(HEAR, ["7", "11"], 1, audio="eleven", row=True, explain="eleven là 11, còn seven là 7.", review=["w3-l1/11"]),
    choose(HEAR, ["5", "15", "16"], 1, audio="fifteen", row=True, explain="fifteen là 15: five đổi thành fif rồi thêm teen.", review=["w3-l1/15"]),
    choose(HEAR, ["8", "18", "19"], 1, audio="eighteen", row=True, explain="eighteen là 18.", review=["w3-l1/18"]),
    choose("Nghe người thu ngân rồi chọn tổng tiền.", ["$4", "$14", "$15"], 1, audio="t14", row=True, tags=True, explain="Your total is fourteen dollars: 14 đô.", review=["w3-l1/14", "w3-l1/your-total"]),
    choose("Nghe người thu ngân rồi chọn tổng tiền.", ["$9", "$16", "$19"], 2, audio="t19", row=True, tags=True, explain="Your total is nineteen dollars: 19 đô.", review=["w3-l1/19", "w3-l1/your-total"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Tổng cộng của bạn là mười hai đô\".", ["total", "Your", "dollars", "twelve", "is"], ["Your", "total", "is", "twelve", "dollars"], "d3", "Tổng cộng của bạn là mười hai đô.", review=["w3-l1/your-total"]),
    choose("Người thu ngân chào bạn. Nghe rồi chọn câu đáp phù hợp.", ["Thanks. You, too.", "Yes, I do.", "Here you go."], 0, audio="nice_day",
           explain="Have a nice day! là lời chúc khi chia tay. Bạn cảm ơn rồi chúc lại: You, too.", review=["w3-l1/nice-day", "w3-l1/you-too"]),
])

L.audio["m_count"] = {"text": "eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty.", "voice": "af_bella",
                      "spell": [IPA[w] + "." for w in NUMS], "gap": 0.3}
L.part("noi", "Nói", [
    text(None, "Ở phần này, bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu. Mỗi câu có một điểm cần chú ý khi nghe lại bản thu."),
    speak("count", "Đếm từ 11 đến 20.", "m_count", "eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty",
          focus="Nghe xem các số có teen có âm /n/ ở cuối không.", check=False),
    speak("pay", "Người thu ngân báo tổng tiền. Bạn nhắc lại số tiền rồi đưa tiền.", "d4", "Twelve dollars. Here you go.", ask="d3",
          focus="Nghe xem cuối dollars có âm /z/ không."),
    speak("bye", "Người thu ngân chúc bạn một ngày tốt lành. Bạn đáp lại.", "d6", "Thanks. You, too.", ask="nice_day",
          focus="Nghe xem cuối Thanks có tiếng xì không."),
])

L.part("viet", "Viết", [
    number("t14", "14", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", note="Bạn gõ 14 hay $14 đều được.", review=["w3-l1/14"]),
    number("t19", "19", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", review=["w3-l1/19"]),
    dictation("d3", "Your total is twelve dollars.", review=["w3-l1/your-total", "w3-l1/dollars"]),
])

for n, w in enumerate(NUMS, start=11):
    L.card(str(n), w, f"{n} {SHOW[w]}", w)
for id, en, vi, a in [
    ("your-total", "Your total is…", "Tổng cộng của bạn là…", "your_total"), ("dollars", "dollars", "đô la", "dollars"),
    ("nice-day", "Have a nice day!", "Chúc bạn một ngày tốt lành!", "nice_day"), ("you-too", "You, too.", "Bạn cũng vậy nhé.", "you_too"),
]:
    L.card(id, en, vi, a)
L.save()
