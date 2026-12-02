import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l3", "How much are these?",
    "Hết bài này, bạn hỏi được giá của nhiều món cùng lúc với How much are these? và How much are those shoes?, hiểu câu đáp They're thirty dollars., và hỏi được cỡ lớn hơn hay nhỏ hơn.",
    ["lan", "staff"],
    realTask="Hôm nay, ở một cửa hàng, bạn hỏi giá một thứ đi theo đôi hoặc theo bộ, như giày, tất, kính: Excuse me. How much are these? Nếu ở nhà, bạn cầm lần lượt một món rồi hai món và hỏi to: How much is this? How much are these?",
    canDo=["Dùng these cho nhiều vật ở gần, those cho nhiều vật ở xa.", "Hỏi How much are these? và hiểu They're…", "Chọn đúng is hay are."],
)

dlg = L.dialogue("Mua giày", [
    ("lan", "d1", "Excuse me. How much are these shoes?", [("Excuse me.", "xin lỗi chị."), ("How much", "bao nhiêu tiền"), ("are these shoes?", "đôi giày này?")], "Xin lỗi chị. Đôi giày này bao nhiêu tiền?"),
    ("staff", "d2", "They're thirty dollars.", [("They're", "chúng giá"), ("thirty dollars.", "ba mươi đô.")], "Ba mươi đô."),
    ("lan", "d3", "And those? The black shoes.", [("And those?", "còn đôi kia?"), ("The black shoes.", "đôi giày đen.")], "Còn đôi kia? Đôi giày đen ấy."),
    ("staff", "d4", "Those are on sale. They're twenty-five.", [("Those", "đôi kia"), ("are on sale.", "đang giảm giá."), ("They're", "chúng giá"), ("twenty-five.", "hai mươi lăm đô.")], "Đôi kia đang giảm giá. Hai mươi lăm đô."),
    ("lan", "d5", "Do you have a size seven?", [("Do you have", "chị có"), ("a size seven?", "cỡ số bảy không?")], "Chị có cỡ số bảy không?"),
    ("staff", "d6", "Yes, we do. Here you go.", [("Yes, we do.", "có ạ."), ("Here you go.", "của chị đây.")], "Có ạ. Của chị đây."),
    ("lan", "d7", "Thank you. I'll take them.", [("Thank you.", "cảm ơn chị."), ("I'll take", "tôi lấy"), ("them.", "chúng.")], "Cảm ơn chị. Tôi lấy đôi này."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"
L.audio["d5"]["contour"] = "rise"

for w in ("these", "those", "this", "that", "shoes", "socks", "glasses", "size", "small", "medium", "large"):
    L.word(w)
L.say("how_much_these", "How much are these?", "lan", contour="fall")
L.say("how_much_those", "How much are those?", "lan", contour="fall")
L.say("theyre_30", "They're thirty dollars.", "staff")
L.say("its_30", "It's thirty dollars.", "staff")
L.say("ill_take_them", "I'll take them.", "lan")
L.say("ill_take_it", "I'll take it.", "lan")
L.say("size_q", "Do you have a size seven?", "lan", contour="rise")
L.say("large_q", "Do you have a large?", "lan", contour="rise")
L.say("these_shoes", "these shoes", "lan")
L.say("those_shoes", "those shoes", "lan")
L.say("on_sale", "on sale", "staff")

L.part("nghe", "Nghe", [
    text("Lan mua giày", "Lan sang quầy giày của cùng cửa hàng ấy. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("these và those",
         "This và that dùng cho một vật. Khi có từ hai vật trở lên, this đổi thành {{these|những cái này}}, còn that đổi thành {{those|những cái kia}}.",
         "{{these_shoes|đôi giày này}} ở gần bạn. {{those_shoes|đôi giày kia}} ở xa hơn.",
         "This và these khác nhau ở cả hai âm: this có /ɪ/ ngắn và /s/ ở cuối, these có /iː/ dài và /z/ ở cuối. Đây là cặp leave và live của tuần 1 gặp cặp /s/ và /z/ của tuần 7."),
    text("is đổi thành are",
         "Với một món: How much is this? Với nhiều món: {{how_much_these|Những cái này bao nhiêu tiền?}} {{how_much_those|Những cái kia bao nhiêu tiền?}}",
         "Câu đáp cũng đổi theo. Một món: {{its_30|Nó giá ba mươi đô.}} Nhiều món: {{theyre_30|Chúng giá ba mươi đô.}}",
         "They're là they are mà bạn đã học ở tuần 7, khi nói về người. Với đồ vật, số nhiều cũng dùng they."),
    text("Những thứ luôn ở số nhiều",
         "Một số món trong tiếng Anh luôn là số nhiều vì chúng có hai phần: {{shoes|giày}}, {{socks|tất}}, {{glasses|kính mắt}}. Từ pants, tức quần dài, cũng vậy.",
         "Tiếng Việt nói \"một đôi giày\" và coi đó là một món. Tiếng Anh vẫn hỏi How much are these shoes?"),
    text("it và them",
         "Mua một món: {{ill_take_it|Tôi lấy cái này.}} Mua nhiều món, hoặc một đôi: {{ill_take_them|Tôi lấy chúng.}}"),
    text("Hỏi cỡ",
         "{{size|cỡ}} của giày là một con số: {{size_q|Chị có cỡ số bảy không?}} Cỡ giày ở Mỹ khác cỡ ở Việt Nam, nên lần đầu bạn nên thử.",
         "Quần áo có ba cỡ chính, viết tắt trên nhãn là S, M, L: {{small|nhỏ}}, {{medium|vừa}}, {{large|lớn}}. Bạn hỏi {{large_q|Chị có cỡ lớn không?}}",
         "{{on_sale|đang giảm giá}} là cụm bạn đã gặp trên nhãn SALE ở tuần 3."),
])

L.say("a1", "They're fifteen dollars.", "staff", teen=True)
L.say("a2", "It's fifty dollars.", "minh")
L.say("a3", "Those are forty dollars.", "staff")
L.say("q1", "How much is this?", "lan", contour="fall")
L.part("luyen", "Luyện", [
    choose("Bạn cầm một đôi tất trên tay. Bạn hỏi giá bằng câu nào?", ["How much is this?", "How much are these?", "How much are those?"], 1, explain="Tất là số nhiều và đang ở gần: these.", review=["w10-l3/these-those"]),
    choose("Mấy cái kính treo ở trên tường, phía xa. Bạn hỏi giá bằng câu nào?", ["How much is that?", "How much are these?", "How much are those?"], 2, explain="Nhiều vật ở xa: those.", review=["w10-l3/these-those"]),
    choose("Chọn is hay are: How much ___ this hat?", ["is", "are"], 0, row=True, explain="Một cái mũ: is.", review=["w10-l1/how-much"]),
    choose("Chọn is hay are: How much ___ these shoes?", ["is", "are"], 1, row=True, explain="Giày là số nhiều: are.", review=["w10-l3/how-much-are"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["this", "these"], 1, audio="these", row=True, explain="these có /iː/ dài và /z/ ở cuối.", review=["w10-l3/these-those"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["this", "these"], 0, audio="this", row=True, explain="this có /ɪ/ ngắn và /s/ ở cuối.", review=["w10-l3/these-those"]),
    choose("Nghe câu báo giá. Người bán nói về một món hay nhiều món?", ["Một món", "Nhiều món"], 1, audio="a1", row=True, explain="They're fifteen dollars. They're dùng cho nhiều món.", review=["w10-l3/theyre"]),
    choose("Nghe câu báo giá. Người bán nói về một món hay nhiều món?", ["Một món", "Nhiều món"], 0, audio="a2", row=True, explain="It's fifty dollars. It's dùng cho một món.", review=["w10-l1/its-20"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["They're ten dollars.", "It's ten dollars."], 1, audio="q1", row=True, explain="Câu hỏi dùng is this, nên câu đáp dùng It's.", review=["w10-l1/how-much"]),
    choose("Áo này hơi chật. Bạn hỏi câu nào?", ["Do you have a small?", "Do you have a large?", "How much is this?"], 1, explain="Bạn cần cỡ lớn hơn: a large.", review=["w10-l3/size"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Đôi giày này bao nhiêu tiền?\"", ["these", "How", "shoes", "are", "much"], ["How", "much", "are", "these", "shoes"], "d1x", "Đôi giày này bao nhiêu tiền?", review=["w10-l3/how-much-are"]),
])
L.say("d1x", "How much are these shoes?", "lan", contour="fall")

L.say("m_ask", "Excuse me. How much are these?", "lan", contour="fall")
L.say("m_30", "Thirty. I'll take them.", "lan")
L.say("m_20", "Twenty. I'll take it.", "lan")
L.say("p20", "It's twenty dollars.", "staff")
L.say("p15", "They're fifteen dollars.", "staff", teen=True)
L.say("m_15", "Fifteen. I'll take them.", "lan", teen=True)
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Bạn cầm một đôi giày. Hỏi giá.", "m_ask", "Excuse me. How much are these?", focus="Nghe xem these có /iː/ dài và /z/ ở cuối không."),
    speak("size", "Hỏi xem cửa hàng có cỡ của bạn không. Bạn nói cỡ giày hoặc cỡ áo thật của mình.", "size_q", "Do you have a size [số]? hoặc Do you have a [small / medium / large]?",
          focus="Nghe xem giọng bạn có đi lên ở cuối câu không.", check=False),
    quick("it_them", ["Bây giờ bạn tập nhắc lại giá rồi nói mình lấy. Nếu người bán nói It's, bạn đáp I'll take it. Nếu người bán nói They're, bạn đáp I'll take them."], [
        ("theyre_30", "m_30", "Thirty. I'll take them.", ["w10-l3/take-them"]),
        ("p20", "m_20", "Twenty. I'll take it.", ["w10-l1/ill-take-it"]),
        ("p15", "m_15", "Fifteen. I'll take them.", ["w10-l3/take-them"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("how_much_these", "How much are these?", review=["w10-l3/how-much-are"]),
    dictation("theyre_30", "They're thirty dollars.", review=["w10-l3/theyre"]),
    dictation("ill_take_them", "I'll take them.", review=["w10-l3/take-them"]),
    dictation("size_q", "Do you have a size seven?", review=["w10-l3/size"]),
])

L.seq("c_tt", ["these", "those"])
L.say("c_sml", "small, medium, large.", "lan")
L.say("c_pairs", "shoes, socks, glasses.", "lan")
for id, en, vi, a in [
    ("these-those", "these · those", "những cái này (ở gần) · những cái kia (ở xa)", "c_tt"),
    ("how-much-are", "How much are these?", "Những cái này bao nhiêu tiền?", "how_much_these"),
    ("theyre", "They're thirty dollars.", "Chúng giá ba mươi đô.", "theyre_30"), ("take-them", "I'll take them.", "Tôi lấy chúng.", "ill_take_them"),
    ("size", "Do you have a size seven?", "Bạn có cỡ số bảy không?", "size_q"), ("sml", "small · medium · large", "nhỏ · vừa · lớn (S, M, L)", "c_sml"),
    ("shoes", "shoes · socks · glasses", "giày · tất · kính mắt (luôn ở số nhiều)", "c_pairs"),
]:
    L.card(id, en, vi, a)
L.save()
