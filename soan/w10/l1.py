import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l1", "How much is this?",
    "Hết bài này, bạn hỏi được giá một món đồ với How much is this? và How much is that jacket?, hiểu câu đáp It's twenty dollars., và nói được mình lấy món ấy hay không.",
    ["lan", "staff"],
    realTask="Hôm nay, ở một cửa hàng hay chợ, bạn cầm một món đồ không thấy nhãn giá và hỏi người bán: Excuse me. How much is this? Bạn nghe giá, nhắc lại con số, rồi nói I'll take it. hoặc No, thank you.",
    canDo=["Hỏi How much is this? và How much is that?", "Dùng this cho vật ở gần, that cho vật ở xa.", "Nói I'll take it. hoặc No, thank you."],
)

dlg = L.dialogue("Ở cửa hàng quần áo", [
    ("lan", "d1", "Excuse me. How much is this jacket?", [("Excuse me.", "xin lỗi chị."), ("How much", "bao nhiêu tiền"), ("is this jacket?", "cái áo khoác này?")], "Xin lỗi chị. Cái áo khoác này bao nhiêu tiền?"),
    ("staff", "d2", "It's forty dollars.", [("It's", "nó giá"), ("forty dollars.", "bốn mươi đô.")], "Bốn mươi đô."),
    ("lan", "d3", "Forty. And how much is that hat?", [("Forty.", "bốn mươi."), ("And how much", "còn bao nhiêu tiền"), ("is that hat?", "cái mũ kia?")], "Bốn mươi. Còn cái mũ kia bao nhiêu tiền?"),
    ("staff", "d4", "That hat is twelve fifty.", [("That hat", "cái mũ kia"), ("is twelve fifty.", "giá 12 đô 50.")], "Cái mũ kia 12 đô 50."),
    ("lan", "d5", "OK. I'll take the hat.", [("OK.", "được."), ("I'll take", "tôi lấy"), ("the hat.", "cái mũ.")], "Được. Tôi lấy cái mũ."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "fall"

for w in ("jacket", "hat", "shirt", "bag", "this", "that"):
    L.word(w)
L.say("umbrella", "umbrella", "lan")
L.say("how_much_this", "How much is this?", "lan", contour="fall")
L.say("how_much_that", "How much is that?", "lan", contour="fall")
L.say("how_much_shirt", "How much is this shirt?", "lan", contour="fall")
L.say("its_20", "It's twenty dollars.", "staff")
L.say("ill_take_it", "I'll take it.", "lan")
L.say("no_thanks", "No, thank you.", "lan")
L.say("this_jacket", "this jacket", "lan")
L.say("that_hat", "that hat", "lan")

L.part("nghe", "Nghe", [
    text("Lan đi mua áo", "Trời trở lạnh nên Lan vào một cửa hàng quần áo. Hai món Lan thích đều không có nhãn giá. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("How much is…?",
         "Ở tuần 3 bạn đã nghe người thu ngân báo số tiền. Bài này bạn là người hỏi: {{how_much_this|Cái này bao nhiêu tiền?}}",
         "How much hỏi về số tiền. Sau is là món bạn muốn biết giá. Câu hỏi mở bằng How nên giọng đi xuống ở cuối."),
    text("this và that",
         "{{this|này}} chỉ vật ở gần bạn, trong tay hoặc trong tầm với. {{that|kia, đó}} chỉ vật ở xa hơn, bạn phải chỉ tay tới.",
         "Hai từ này đứng một mình được: {{how_much_this}} {{how_much_that}}",
         "Chúng cũng đứng trước tên món đồ: {{this_jacket|cái áo khoác này}}, {{that_hat|cái mũ kia}}. Tiếng Việt đặt \"này\" và \"kia\" sau danh từ, tiếng Anh đặt this và that lên trước."),
    text("Tên vài món đồ",
         "{{jacket|áo khoác}}, {{shirt|áo sơ mi, áo thun}}, {{hat|mũ}}, và hai từ bạn đã biết: {{bag}}, {{umbrella}}.",
         "Khi chưa biết tên món đồ, bạn chỉ cần cầm nó lên hoặc chỉ vào và hỏi How much is this?"),
    text("Câu đáp",
         "Người bán đáp bằng It's rồi tới giá: {{its_20|Nó giá hai mươi đô.}} Cách đọc giá bạn đã học ở tuần 3: twelve fifty là 12 đô 50.",
         "Lan nhắc lại con số để chắc mình nghe đúng: Forty."),
    text("Lấy hay không lấy",
         "Khi quyết định mua, bạn nói {{ill_take_it|Tôi lấy cái này.}} I'll là dạng gọn của I will.",
         "Khi không mua, bạn nói {{no_thanks|Không, cảm ơn.}} Ở Mỹ, hỏi giá rồi không mua là chuyện bình thường, bạn không cần giải thích.",
         "Ở cửa hàng tại Mỹ, giá ghi sẵn và hầu như không ai mặc cả. Chợ trời và bán đồ cũ ở sân nhà, gọi là yard sale, là nơi người ta có trả giá."),
])

L.say("a1", "It's fifteen dollars.", "staff", teen=True)
L.say("a2", "It's nine ninety-nine.", "minh")
L.say("a3", "That bag is thirty dollars.", "staff")
L.say("q_take", "It's eighteen dollars. Do you want it?", "minh", teen=True)
L.part("luyen", "Luyện", [
    choose("Bạn đang cầm một cái áo trên tay. Bạn hỏi giá bằng câu nào?", ["How much is this?", "How much is that?"], 0, row=True, explain="Vật ở trong tay thì dùng this.", review=["w10-l1/this-that"]),
    choose("Cái túi treo ở trên cao, sau quầy. Bạn hỏi giá bằng câu nào?", ["How much is this?", "How much is that?"], 1, row=True, explain="Vật ở xa, phải chỉ tay tới thì dùng that.", review=["w10-l1/this-that"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["mũ", "áo khoác", "áo sơ mi"], 1, audio="jacket", row=True, explain="jacket là áo khoác.", review=["w10-l1/jacket"]),
    choose("Nghe một từ rồi chọn nghĩa của từ ấy.", ["áo sơ mi, áo thun", "mũ", "cái túi"], 0, audio="shirt", row=True, explain="shirt là áo sơ mi hoặc áo thun.", review=["w10-l1/shirt"]),
    choose("Nghe câu báo giá rồi chọn nhãn đúng.", ["$15", "$50"], 0, audio="a1", row=True, tags=True, explain="fifteen: 15. Có /n/ ở cuối và đuôi dài.", review=["w3-l2/13-30"]),
    choose("Nghe câu báo giá rồi chọn nhãn đúng.", ["$9.99", "$99.00", "$9.90"], 0, at=2, audio="a2", row=True, tags=True, explain="nine ninety-nine: 9 đô 99.", review=["w3-l3/twelve-fifty"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cái túi này 30 đô.", "Cái túi kia 30 đô.", "Cái túi kia 13 đô."], 1, audio="a3", explain="That bag is thirty dollars.", review=["w10-l1/this-that"]),
    choose("Bạn quyết định mua. Bạn nói câu nào?", ["I'll take it.", "No, thank you.", "How much is this?"], 0, at=1, row=True, explain="I'll take it: tôi lấy cái này.", review=["w10-l1/ill-take-it"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's a jacket.", "It's forty dollars.", "It's over there."], 1, audio="how_much_this", explain="How much is this? hỏi giá.", review=["w10-l1/how-much"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Cái áo khoác này bao nhiêu tiền?\"", ["this", "much", "jacket", "How", "is"], ["How", "much", "is", "this", "jacket"], "d1x", "Cái áo khoác này bao nhiêu tiền?", review=["w10-l1/how-much"]),
])
L.say("d1x", "How much is this jacket?", "lan", contour="fall")

L.say("m_ask", "Excuse me. How much is this?", "lan", contour="fall")
L.say("m_forty", "Forty. I'll take it.", "lan")
L.say("m_no", "Eighty. No, thank you.", "lan")
L.say("p80", "It's eighty dollars.", "staff")
L.say("p1250", "It's twelve fifty.", "staff")
L.say("m_1250", "Twelve fifty. I'll take it.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Bạn cầm một món đồ không có nhãn giá. Hỏi người bán.", "m_ask", "Excuse me. How much is this?", focus="Nghe xem cuối much có âm /tʃ/, và giọng bạn có đi xuống ở cuối câu không."),
    speak("that", "Hỏi giá cái áo sơ mi treo ở xa.", "how_much_shirt_that", "How much is that shirt?", focus="Nghe xem đầu that có âm /ð/, và đầu shirt là /ʃ/ không."),
    quick("decide", ["Bây giờ bạn tập nhắc lại giá rồi quyết định. Bạn có 50 đô. Món nào vừa tiền thì bạn nói I'll take it. Món nào quá tiền thì bạn nói No, thank you."], [
        ("d2", "m_forty", "Forty. I'll take it.", ["w10-l1/ill-take-it"]),
        ("p80", "m_no", "Eighty. No, thank you.", ["w10-l1/no-thanks"]),
        ("p1250", "m_1250", "Twelve fifty. I'll take it.", ["w10-l1/ill-take-it"]),
    ]),
])
L.say("how_much_shirt_that", "How much is that shirt?", "lan", contour="fall")

L.part("viet", "Viết", [
    dictation("how_much_this", "How much is this?", review=["w10-l1/how-much"]),
    dictation("d1x", "How much is this jacket?", review=["w10-l1/jacket"]),
    dictation("ill_take_it", "I'll take it.", review=["w10-l1/ill-take-it"]),
    number("p1250", "12.50", prompt="Nghe câu báo giá rồi gõ lại bằng chữ số.", review=["w3-l3/twelve-fifty"]),
])

L.seq("c_tt", ["this", "that"])
for id, en, vi, a in [
    ("how-much", "How much is this?", "Cái này bao nhiêu tiền?", "how_much_this"), ("this-that", "this · that", "này (ở gần) · kia, đó (ở xa)", "c_tt"),
    ("jacket", "jacket", "áo khoác", "jacket"), ("shirt", "shirt", "áo sơ mi, áo thun", "shirt"), ("hat", "hat", "mũ", "hat"),
    ("its-20", "It's twenty dollars.", "Nó giá hai mươi đô.", "its_20"), ("ill-take-it", "I'll take it.", "Tôi lấy cái này.", "ill_take_it"), ("no-thanks", "No, thank you.", "Không, cảm ơn.", "no_thanks"),
]:
    L.card(id, en, vi, a)
L.save()
