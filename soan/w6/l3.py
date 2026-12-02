import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import digits

L = Lesson(
    "w6-l3", "Thành phố, bang và ZIP code",
    "Hết bài này, bạn nói được thành phố, bang và ZIP code của mình, và đọc được trọn một địa chỉ từ số nhà tới ZIP code.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn tìm ZIP code của nhà mình trên một lá thư hoặc hóa đơn, rồi đọc to từng chữ số. Sau đó bạn nói trọn địa chỉ của mình một lần, từ số nhà tới ZIP code.",
    canDo=["Nói thành phố và bang mình đang sống.", "Đọc ZIP code từng chữ số một.", "Nói trọn một địa chỉ theo đúng thứ tự."],
)

dlg = L.dialogue("Phần còn lại của địa chỉ", [
    ("staff", "d1", "What city?", [("What city?", "thành phố nào ạ?")], "Thành phố nào ạ?"),
    ("lan", "d2", "Houston.", [("Houston.", "Houston.")], "Houston."),
    ("staff", "d3", "And the state?", [("And the state?", "còn bang?")], "Còn bang ạ?"),
    ("lan", "d4", "Texas.", [("Texas.", "Texas.")], "Texas."),
    ("staff", "d5", "What's your ZIP code?", [("What's", "là gì"), ("your ZIP code?", "ZIP code của chị?")], "ZIP code của chị là gì?"),
    ("lan", "d6", "Seven seven oh three six.", [("Seven seven oh three six.", "bảy, bảy, không, ba, sáu.")], "Bảy, bảy, không, ba, sáu."),
    ("staff", "d7", "Seven seven oh three six. Thank you.", [("Seven seven oh three six.", "bảy, bảy, không, ba, sáu."), ("Thank you.", "cảm ơn chị.")], "Bảy, bảy, không, ba, sáu. Cảm ơn chị."),
])
L.audio["d3"]["contour"] = "rise"
L.audio["d5"]["contour"] = "fall"

L.word("city"); L.word("state")
L.say("zip_code", "ZIP code", "lan")
L.say("q_city", "What city?", "staff")
L.say("q_state", "And the state?", "staff", contour="rise")
L.say("q_zip", "What's your ZIP code?", "staff", contour="fall")
L.say("houston_texas", "Houston, Texas", "lan")
L.say("i_live_in", "I live in Houston, Texas.", "lan")
L.say("zip", "seven seven oh three six", "lan")
L.say("full", "Twenty-five Oak Street, Apartment three, Houston, Texas, seven seven oh three six.", "lan")
ADDRESS = "25 Oak Street, Apt 3|Houston, TX 77036"

L.part("nghe", "Nghe", [
    text("Thành phố, bang, ZIP code", "Sau số nhà và tên đường, nhân viên hỏi Lan phần còn lại của địa chỉ. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Một địa chỉ ở Mỹ có gì",
         "Một địa chỉ đầy đủ viết thành hai dòng: [[" + ADDRESS + "]]",
         "Dòng đầu là số nhà, tên đường và số căn hộ, như bạn học ở bài 1. Dòng sau là {{city|thành phố}}, {{state|bang}} và {{zip_code}}.",
         "Thứ tự đi từ nhỏ tới lớn, giống cách viết địa chỉ ở Việt Nam."),
    text("Thành phố và bang",
         "Tên thành phố đứng trước tên bang: {{houston_texas}}. Câu bạn học ở tuần 1 nay có thêm tên bang: {{i_live_in|Tôi sống ở Houston, bang Texas.}}",
         "Nước Mỹ có 50 bang. Khi viết địa chỉ, tên bang rút thành hai chữ cái in hoa: Texas là TX, California là CA. Khi nói, bạn đọc tên đầy đủ."),
    text("ZIP code",
         "{{zip_code}} là mã bưu chính, gồm năm chữ số, đứng cuối địa chỉ. Bạn đọc từng chữ số một, và số 0 thường đọc là oh: {{zip|bảy, bảy, không, ba, sáu}}.",
         "Đây là cách đọc bạn đã dùng cho số điện thoại ở tuần 1."),
    text("Ba câu hỏi ngắn",
         "Nhân viên thường hỏi từng phần bằng câu rất ngắn: {{q_city|Thành phố nào ạ?}} {{q_state|Còn bang ạ?}} {{q_zip|ZIP code của chị là gì?}}",
         "Bạn trả lời cũng ngắn như vậy, chỉ cần tên thành phố, tên bang, hay năm chữ số."),
    text("Trọn một địa chỉ",
         "Khi nói liền cả địa chỉ, bạn ngừng một chút sau mỗi phần: {{full}}",
         "Bài 4 sẽ luyện kỹ chỗ ngừng này."),
])

for id, z, who in [("z1", "77036", "staff"), ("z2", "77063", "minh"), ("z3", "95112", "boss"), ("z4", "30340", "staff"), ("z5", "92683", "minh")]:
    L.say(id, digits(z) + ".", who)
L.say("c1", "I live in San Jose, California.", "minh")
L.say("c2", "I live in Atlanta, Georgia.", "boss")
HEAR = "Nghe một ZIP code rồi chọn số đúng."
L.part("luyen", "Luyện", [
    choose(HEAR, ["77036", "77063", "77306"], 0, at=1, audio="z1", row=True, tags=True, explain="seven seven oh three six.", review=["w6-l3/zip"]),
    choose(HEAR, ["77036", "77063", "70763"], 1, audio="z2", row=True, tags=True, explain="seven seven oh six three.", review=["w6-l3/zip"]),
    choose(HEAR, ["95112", "95122", "59112"], 0, audio="z3", row=True, tags=True, explain="nine five one one two.", review=["w6-l3/zip"]),
    choose(HEAR, ["30430", "30340", "33040"], 1, audio="z4", row=True, tags=True, explain="three oh three four oh.", review=["w6-l3/zip", "w1-l6/oh"]),
    choose("Nghe một câu. Người nói sống ở bang nào?", ["California", "San Jose", "Texas"], 0, audio="c1", row=True, explain="Tên thành phố đứng trước, tên bang đứng sau: San Jose là thành phố, California là bang.", review=["w6-l3/city", "w6-l2/state"]),
    choose("Nghe một câu. Người nói sống ở thành phố nào?", ["Georgia", "Atlanta", "Houston"], 1, audio="c2", row=True, explain="Atlanta là thành phố, Georgia là bang.", review=["w6-l3/city"]),
    choose("Trong địa chỉ này, phần nào là bang?", ["TX", "Houston", "77036"], 0, at=1, tag=ADDRESS, row=True, explain="TX là chữ viết tắt của Texas.", review=["w6-l2/state"]),
    choose("Trong địa chỉ này, phần nào là ZIP code?", ["25", "Apt 3", "77036"], 2, tag=ADDRESS, row=True, explain="ZIP code là năm chữ số đứng cuối địa chỉ.", review=["w6-l3/zip-code"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["Houston.", "Seven seven oh three six.", "Texas."], 1, audio="q_zip", explain="What's your ZIP code? hỏi năm chữ số cuối địa chỉ.", review=["w6-l3/q-zip"]),
    order("Bấm lần lượt các phần để xếp thành một địa chỉ đúng thứ tự.", ["Houston,", "77036", "25 Oak Street,", "Texas", "Apt 3,"], ["25 Oak Street,", "Apt 3,", "Houston,", "Texas", "77036"],
          "full", "Số 25 đường Oak, căn hộ số 3, Houston, Texas, 77036", review=["w6-l3/full"]),
])

L.part("noi", "Nói", [
    text(None, "Ở ba câu đầu, bạn nói thành phố, bang và ZIP code thật của mình; câu mẫu là của Lan. Câu cuối bạn đọc theo mẫu."),
    speak("city", "Nói thành phố và bang bạn đang sống.", "i_live_in", "I live in [thành phố], [bang].", ask="q_city", focus="Nghe xem cuối live có âm /v/ không, và bạn có ngừng nhẹ giữa thành phố và bang không.", check=False),
    speak("zip", "Nhân viên hỏi ZIP code. Bạn đọc từng chữ số của ZIP code nhà mình.", "zip", "[năm chữ số ZIP code của bạn]", ask="q_zip", focus="Nghe xem năm chữ số có tách bạch và đều nhau không.", check=False),
    speak("full", "Đọc trọn địa chỉ của Lan, ngừng một chút sau mỗi phần.", "full", "Twenty-five Oak Street, Apartment three, Houston, Texas, seven seven oh three six.", tag=ADDRESS,
          focus="Nghe xem bạn có ngừng sau Street, sau three và sau Texas không."),
])

L.part("viet", "Viết", [
    number("z3", "95112", prompt="Nghe một ZIP code rồi gõ lại bằng chữ số.", review=["w6-l3/zip"]),
    number("z5", "92683", prompt="Nghe một ZIP code rồi gõ lại bằng chữ số.", review=["w6-l3/zip"]),
    dictation("q_zip", "What's your ZIP code?", review=["w6-l3/q-zip"]),
    dictation("i_live_in", "I live in Houston, Texas.", review=["w6-l3/i-live-in"]),
])

for id, en, vi, a in [
    ("city", "city", "thành phố", "city"), ("zip-code", "ZIP code", "mã bưu chính, năm chữ số cuối địa chỉ", "zip_code"),
    ("q-city", "What city?", "Thành phố nào?", "q_city"), ("q-zip", "What's your ZIP code?", "ZIP code của bạn là gì?", "q_zip"),
    ("zip", "seven seven oh three six", "77036, đọc từng chữ số", "zip"), ("i-live-in", "I live in Houston, Texas.", "Tôi sống ở Houston, bang Texas.", "i_live_in"),
    ("full", "Twenty-five Oak Street, Apartment three, Houston, Texas, seven seven oh three six.", "25 Oak Street, Apt 3, Houston, TX 77036", "full"),
]:
    L.card(id, en, vi, a)
L.save()
