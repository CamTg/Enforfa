import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import house

L = Lesson(
    "w6-l1", "Địa chỉ của bạn",
    "Hết bài này, bạn hiểu câu What's your address?, nói được số nhà, tên đường và số căn hộ của mình, và đọc được số nhà theo cách người Mỹ đọc.",
    ["lan", "staff"],
    realTask="Hôm nay, bạn viết số nhà, tên đường và số căn hộ của mình lên một mảnh giấy, rồi nói to câu I live at… năm lần. Bạn để ý cách đọc số nhà của chính mình.",
    canDo=["Hiểu câu What's your address?", "Nói số nhà, tên đường và số căn hộ: I live at…", "Đọc số nhà: twenty-five, one twenty-five, fourteen oh eight."],
)

dlg = L.dialogue("Số nhà và tên đường", [
    ("staff", "d1", "What's your address?", [("What's", "là gì"), ("your address?", "địa chỉ của chị?")], "Địa chỉ của chị là gì?"),
    ("lan", "d2", "I live at twenty-five Oak Street, Apartment three.", [("I live", "tôi sống"), ("at twenty-five Oak Street,", "ở số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Tôi sống ở số 25 đường Oak, căn hộ số 3."),
    ("staff", "d3", "Twenty-five Oak Street?", [("Twenty-five Oak Street?", "số 25 đường Oak ạ?")], "Số 25 đường Oak ạ?"),
    ("lan", "d4", "Yes. Apartment three.", [("Yes.", "vâng."), ("Apartment three.", "căn hộ số 3.")], "Vâng. Căn hộ số 3."),
    ("staff", "d5", "Thank you.", [("Thank you.", "cảm ơn chị.")], "Cảm ơn chị."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

L.say("q_address", "What's your address?", "staff", contour="fall")
L.say("q_address__2", "What's your address?", "boss", contour="fall")
L.say("q_address__3", "What's your address?", "minh", contour="fall")
L.say("i_live_at", "I live at twenty-five Oak Street.", "lan")
L.say("oak_street", "Oak Street", "lan")
L.say("apt3", "Apartment three", "lan")
L.say("apt3b", "Apartment three B", "lan")
L.say("my_address_is", "My address is twenty-five Oak Street.", "lan")
L.say("address", "address", "lan")
L.say("street", "street", "lan")
NUMS = [25, 125, 1408, 4500, 300, 105, 9]
for n in NUMS:
    L.say(f"n{n}", house(n), "lan")

L.part("nghe", "Nghe", [
    text("Lan nói địa chỉ", "Nhân viên hỏi địa chỉ của Lan để ghi vào hồ sơ. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("What's your address?",
         "{{address|địa chỉ}} là nơi bạn ở, viết ra để người khác tìm tới hoặc gửi thư tới. Câu hỏi là {{q_address|Địa chỉ của chị là gì?}}",
         "Bài này học phần đầu của địa chỉ: số nhà, tên đường và số căn hộ. Bài 3 học tiếp thành phố, bang và ZIP code."),
    text("I live at…",
         "Bạn trả lời bằng I live at rồi tới số nhà và tên đường: {{i_live_at|Tôi sống ở số 25 đường Oak.}}",
         "Ở tuần 1 bạn đã học I live in… với tên thành phố. Với một địa chỉ có số nhà, bạn dùng at.",
         "Bạn cũng có thể mở đầu bằng My address is: {{my_address_is|Địa chỉ của tôi là số 25 đường Oak.}}"),
    text("Số nhà đứng trước, không có chữ \"số\"",
         "Số nhà đứng ngay trước tên đường, và {{street|đường}} đứng sau tên: {{oak_street|đường Oak}}. Tiếng Anh không thêm từ nào nghĩa là \"số\" ở trước."),
    text("Cách đọc số nhà",
         "Số nhà có một hoặc hai chữ số đọc như số thường: {{n9}}, {{n25}}.",
         "Số nhà có ba chữ số tách làm hai phần, chữ số đầu rồi hai chữ số sau: 125 là {{n125}}. Khi hai chữ số sau nhỏ hơn 10, số 0 đọc là oh: 105 là {{n105}}.",
         "Số nhà có bốn chữ số chia đôi như khi đọc năm: 1408 là {{n1408}}. Số tròn trăm đọc với hundred: 300 là {{n300}}, 4500 là {{n4500}}."),
    text("Số căn hộ",
         "Nếu bạn ở chung cư, sau tên đường là apartment và số căn hộ: {{apt3|căn hộ số 3}}. Apartment bạn đã gặp ở tuần 1, nhấn ở âm tiết thứ hai.",
         "Số căn hộ có khi kèm một chữ cái: {{apt3b|căn hộ 3B}}."),
])

for id, n in [("a1", 1250), ("a2", 615), ("a3", 3009), ("a4", 818), ("a5", 2200)]:
    L.say(id, f"I live at {house(n)} Oak Street.", "lan" if id in ("a1", "a3", "a5") else "minh", teen=n in (615, 818))
HEAR = "Nghe một địa chỉ rồi chọn số nhà đúng."
L.part("luyen", "Luyện", [
    choose("Nghe câu hỏi của nhân viên rồi chọn câu đáp hợp với câu ấy.", ["I live at 25 Oak Street.", "I'm from Vietnam.", "It's May third."], 0, audio="q_address", vary=True,
           explain="What's your address? hỏi địa chỉ nơi bạn ở.", review=["w6-l1/q-address", "w6-l1/i-live-at"]),
    choose(HEAR, ["1250", "1215", "2050"], 0, audio="a1", row=True, tags=True, explain="twelve fifty: 1250.", review=["w6-l1/1408", "w3-l2/13-30"]),
    choose(HEAR, ["650", "615", "6015"], 1, audio="a2", row=True, tags=True, explain="six fifteen: 615. fifteen có âm /n/ ở cuối.", review=["w6-l1/125", "w3-l2/13-30"]),
    choose(HEAR, ["3009", "309", "3900"], 0, audio="a3", row=True, tags=True, explain="thirty oh nine: 30 rồi 09, tức là 3009.", review=["w6-l1/1408"]),
    choose(HEAR, ["880", "818", "8018"], 1, audio="a4", row=True, tags=True, explain="eight eighteen: 818. eighteen có âm /n/ ở cuối.", review=["w6-l1/125", "w3-l2/13-30"]),
    choose(HEAR, ["2200", "2020", "220"], 0, at=1, audio="a5", row=True, tags=True, explain="twenty-two hundred: 2200.", review=["w6-l1/4500"]),
    choose("Số nhà này đọc thế nào?", ["seven forty-two", "seven four two", "seventy-four two"], 0, tag="742", explain="Ba chữ số: chữ số đầu, rồi hai chữ số sau. seven forty-two.", review=["w6-l1/125"]),
    choose("Số nhà này đọc thế nào?", ["one thousand six hundred five", "sixteen oh five", "sixteen five"], 1, tag="1605", explain="Bốn chữ số chia đôi: 16 rồi 05. sixteen oh five.", review=["w6-l1/1408"]),
    choose("Chọn in hay at: I live ___ 25 Oak Street.", ["in", "at"], 1, row=True, explain="Với một địa chỉ có số nhà thì dùng at.", review=["w6-l1/i-live-at"]),
    choose("Chọn in hay at: I live ___ Houston.", ["in", "at"], 0, row=True, explain="Với tên thành phố thì dùng in.", review=["w1-l4/i-live-in"]),
    order("Bấm lần lượt các phần để xếp thành câu \"Tôi sống ở số 25 đường Oak, căn hộ số 3.\"", ["Oak Street,", "I live at", "Apartment three", "twenty-five"], ["I live at", "twenty-five", "Oak Street,", "Apartment three"],
          "d2", "Tôi sống ở số 25 đường Oak, căn hộ số 3.", review=["w6-l1/i-live-at", "w6-l1/apartment"]),
])

L.say("m_125", "one twenty-five", "lan")
L.say("m_1408", "fourteen oh eight", "lan")
READ = "Bạn nhìn số nhà rồi đọc thành tiếng."
L.part("noi", "Nói", [
    text(None, "Hai câu đầu luyện đọc số nhà. Ở hai câu sau, bạn nói địa chỉ thật của mình; câu mẫu là địa chỉ của Lan."),
    speak("n1", READ, "m_125", "one twenty-five", tag="125", focus="Nghe xem bạn có tách thành hai phần, one rồi twenty-five, không.", check=False),
    speak("n2", READ, "m_1408", "fourteen oh eight", tag="1408", focus="Nghe xem fourteen của bạn có âm /n/ ở cuối không.", check=False),
    speak("mine", "Nhân viên hỏi địa chỉ. Bạn nói số nhà và tên đường của mình.", "i_live_at", "I live at [số nhà] [tên đường].", ask="q_address",
          focus="Nghe xem bạn có đọc số nhà theo cách vừa học không, và cuối live có âm /v/ không.", check=False),
    speak("apt", "Nếu bạn ở chung cư, nói thêm số căn hộ. Nếu không, bạn đọc theo mẫu.", "apt3", "Apartment [số căn hộ]", focus="Nghe xem apartment có nhấn ở âm tiết thứ hai không.", check=False),
])

L.part("viet", "Viết", [
    number("a2", "615", prompt="Nghe một địa chỉ rồi gõ số nhà bằng chữ số.", review=["w6-l1/125"]),
    number("a3", "3009", prompt="Nghe một địa chỉ rồi gõ số nhà bằng chữ số.", review=["w6-l1/1408"]),
    dictation("q_address", "What's your address?", review=["w6-l1/q-address"]),
    {"type": "write", "mode": "intro", "prompt": "Gõ câu nói số nhà và tên đường của bạn, theo mẫu I live at…", "example": "I live at 25 Oak Street.",
     "pattern": "\\bi live at [0-9]+[a-z]? [a-z0-9]", "patternOk": "Đúng rồi. Câu của bạn đúng mẫu. App không lưu địa chỉ của bạn.",
     "patternHelp": "Câu này cần bắt đầu bằng I live at, rồi đến số nhà bằng chữ số và tên đường. Ví dụ:"},
])

for id, en, vi, a in [
    ("q-address", "What's your address?", "Địa chỉ của bạn là gì?", "q_address"), ("i-live-at", "I live at twenty-five Oak Street.", "Tôi sống ở số 25 đường Oak.", "i_live_at"),
    ("address", "address", "địa chỉ", "address"), ("street", "street", "đường, phố", "street"), ("apartment", "Apartment three", "căn hộ số 3", "apt3"),
    ("125", "one twenty-five", "số nhà 125", "n125"), ("1408", "fourteen oh eight", "số nhà 1408", "n1408"), ("4500", "forty-five hundred", "số nhà 4500", "n4500"),
    ("my-address-is", "My address is…", "Địa chỉ của tôi là…", "my_address_is"),
]:
    L.card(id, en, vi, a)
L.save()
