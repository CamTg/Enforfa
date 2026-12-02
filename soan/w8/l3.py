import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l3", "Next to, across from, on the second floor",
    "Hết bài này, bạn hiểu và nói được một nơi nằm ở tầng mấy, cạnh cái gì, đối diện cái gì: on the second floor, next to the elevator, across from the office.",
    ["lan", "boss"],
    realTask="Hôm nay, bạn tả vị trí của ba nơi trong một toà nhà bạn hay tới, bằng tiếng Anh, thành tiếng. Ví dụ: The pharmacy is on the first floor. The restroom is next to the elevator.",
    canDo=["Hiểu và nói on the first floor, on the second floor.", "Hiểu và nói next to… và across from…", "Hỏi và hiểu đường tới một nơi ở tầng khác."],
)

dlg = L.dialogue("Tìm nhà thuốc", [
    ("lan", "d1", "Excuse me. Where is the pharmacy?", [("Excuse me.", "xin lỗi anh."), ("Where is", "ở đâu"), ("the pharmacy?", "nhà thuốc?")], "Xin lỗi anh. Nhà thuốc ở đâu ạ?"),
    ("boss", "d2", "It's on the second floor.", [("It's", "nó ở"), ("on the second floor.", "tầng hai.")], "Ở tầng hai."),
    ("lan", "d3", "The second floor. Where is the elevator?", [("The second floor.", "tầng hai."), ("Where is", "ở đâu"), ("the elevator?", "thang máy?")], "Tầng hai. Thang máy ở đâu ạ?"),
    ("boss", "d4", "It's over there, next to the stairs.", [("It's", "nó ở"), ("over there,", "đằng kia,"), ("next to", "cạnh"), ("the stairs.", "cầu thang bộ.")], "Ở đằng kia, cạnh cầu thang bộ."),
    ("lan", "d5", "And the pharmacy is next to the elevator?", [("And the pharmacy", "còn nhà thuốc"), ("is next to", "ở cạnh"), ("the elevator?", "thang máy ạ?")], "Rồi nhà thuốc ở cạnh thang máy ạ?"),
    ("boss", "d6", "No. It's across from the elevator.", [("No.", "không."), ("It's", "nó ở"), ("across from", "đối diện"), ("the elevator.", "thang máy.")], "Không. Nó ở đối diện thang máy."),
    ("lan", "d7", "Across from the elevator. Thank you.", [("Across from", "đối diện"), ("the elevator.", "thang máy."), ("Thank you.", "cảm ơn anh.")], "Đối diện thang máy. Cảm ơn anh."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d5"]["contour"] = "rise"

for w in ("pharmacy", "office", "floor"):
    L.word(w)
L.say("front_desk", "front desk", "lan")
L.say("first_floor", "on the first floor", "boss")
L.say("second_floor", "on the second floor", "boss")
L.say("third_floor", "on the third floor", "boss")
L.say("next_to", "next to", "lan")
L.say("across_from", "across from", "lan")
L.say("s_next", "The restroom is next to the elevator.", "lan")
L.say("s_across", "The pharmacy is across from the office.", "lan")
L.say("s_second", "The office is on the second floor.", "boss")
L.say("what_floor", "What floor?", "lan", contour="fall")
L.say("w_pharmacy", "Where is the pharmacy?", "lan", contour="fall")

L.part("nghe", "Nghe", [
    text("Một toà nhà nhiều tầng", "Lan cần mua thuốc và hỏi người quản lý ở sảnh một toà nhà y tế. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Tầng mấy",
         "Để nói tầng, bạn dùng số thứ tự đã học ở tuần 5: {{first_floor|ở tầng một}}, {{second_floor|ở tầng hai}}, {{third_floor|ở tầng ba}}.",
         "Ở Mỹ, tầng sát mặt đất là first floor. Nếu bạn quen cách gọi miền Nam, \"lầu một\" là second floor.",
         "Khi chưa nghe rõ, bạn hỏi lại: {{what_floor|Tầng mấy?}}"),
    text("next to và across from",
         "{{next_to|cạnh, sát bên}} nói hai nơi nằm liền nhau: {{s_next|Nhà vệ sinh ở cạnh thang máy.}}",
         "{{across_from|đối diện}} nói hai nơi nhìn sang nhau, cách một lối đi: {{s_across|Nhà thuốc ở đối diện văn phòng.}}",
         "Sau hai cụm này là the cộng với tên nơi làm mốc."),
    text("Ba nơi nữa",
         "{{pharmacy|nhà thuốc}}, {{office|văn phòng}}, {{front_desk|quầy tiếp đón}}.",
         "Front desk là nơi bạn tới đầu tiên ở phòng khám, khách sạn hay văn phòng. Đó cũng là nơi tốt nhất để hỏi đường."),
    text("Ghép hai ý trong một câu",
         "Người chỉ đường thường nói tầng trước, rồi tới mốc: It's on the second floor, next to the elevator.",
         "Bạn không cần nhớ hết ngay. Bạn nhắc lại phần đầu, đi tới tầng đó, rồi hỏi tiếp."),
    text("Hỏi lại để chắc",
         "Lan đoán sai rằng nhà thuốc ở cạnh thang máy, và người quản lý sửa lại: across from. Nói ra điều mình hiểu, với giọng đi lên ở cuối, là một cách hỏi lại rất tự nhiên.",
         "Sau khi được sửa, Lan nhắc lại câu đúng một lần nữa rồi mới cảm ơn."),
])

L.say("a1", "It's on the third floor.", "boss")
L.say("a2", "It's on the first floor, next to the front desk.", "minh")
L.say("a3", "It's across from the restroom.", "lan")
L.say("a4", "The front desk is on the first floor.", "boss")
MAP = "OAK MEDICAL BUILDING|2nd floor: Pharmacy · Elevator · Office|1st floor: Front desk · Elevator · Restroom"
L.part("luyen", "Luyện", [
    choose("Nghe một câu rồi chọn tầng đúng.", ["Tầng một", "Tầng hai", "Tầng ba"], 2, audio="a1", row=True, explain="on the third floor: tầng ba.", review=["w8-l3/second-floor", "w5-l2/3rd"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Tầng một, cạnh quầy tiếp đón", "Tầng một, đối diện quầy tiếp đón", "Tầng hai, cạnh quầy tiếp đón"], 0, audio="a2",
           explain="It's on the first floor, next to the front desk.", review=["w8-l3/next-to", "w8-l3/front-desk"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Cạnh nhà vệ sinh", "Đối diện nhà vệ sinh", "Trong nhà vệ sinh"], 1, audio="a3", explain="across from: đối diện.", review=["w8-l3/across-from"]),
    choose("Hai nơi nằm sát bên nhau. Bạn dùng cụm nào?", ["next to", "across from"], 0, row=True, explain="next to: cạnh, sát bên.", review=["w8-l3/next-to"]),
    choose("Người miền Nam nói \"lầu một\". Ở Mỹ, tầng ấy gọi là gì?", ["first floor", "second floor"], 1, row=True, explain="Ở Mỹ, tầng sát mặt đất là first floor, nên lầu một là second floor.", review=["w8-l3/second-floor"]),
    choose("Bạn nhìn sơ đồ rồi trả lời. Nhà thuốc ở tầng mấy?", ["On the first floor", "On the second floor"], 1, tag=MAP, explain="Pharmacy nằm ở dòng 2nd floor.", review=["w8-l3/pharmacy", "w8-l3/second-floor"]),
    choose("Bạn nhìn sơ đồ rồi trả lời. Ở tầng một, cái gì nằm cạnh thang máy?", ["The pharmacy", "The office", "The restroom"], 2, tag=MAP, explain="Ở dòng 1st floor, Restroom nằm sát Elevator. Front desk cũng vậy.", review=["w8-l3/next-to"]),
    choose("Nghe câu hỏi rồi chọn câu đáp hợp với câu ấy.", ["It's ten dollars.", "It's on the second floor.", "It's ten o'clock."], 1, audio="w_pharmacy", explain="Where is…? hỏi vị trí.", review=["w8-l1/where-is"]),
    choose("Bạn nghe không rõ số tầng. Bạn hỏi lại thế nào?", ["What floor?", "What time?", "How much?"], 0, at=2, row=True, explain="What floor? hỏi tầng mấy.", review=["w8-l3/what-floor"]),
    order("Bấm lần lượt các chữ để xếp thành câu \"Nó ở đối diện thang máy.\"", ["the", "from", "It's", "elevator", "across"], ["It's", "across", "from", "the", "elevator"], "d6x", "Nó ở đối diện thang máy.", review=["w8-l3/across-from"]),
])
L.say("d6x", "It's across from the elevator.", "boss")

L.say("m_second", "The second floor. Thank you.", "lan")
L.say("m_across", "Across from the elevator. Thank you.", "lan")
L.say("m_next", "Next to the front desk. Thank you.", "lan")
L.say("a_fd", "It's next to the front desk.", "boss")
L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("ask", "Hỏi xem nhà thuốc ở đâu.", "d1", "Excuse me. Where is the pharmacy?", focus="Nghe xem pharmacy có nhấn ở âm tiết đầu không."),
    speak("say1", "Nói rằng văn phòng ở tầng hai.", "s_second", "The office is on the second floor.", focus="Nghe xem cuối second có âm /d/ nhẹ, và floor có đủ /fl/ ở đầu không."),
    speak("say2", "Nói rằng nhà vệ sinh ở cạnh thang máy.", "s_next", "The restroom is next to the elevator.", focus="Nghe xem next to có đọc liền thành một cụm không."),
    quick("repeat", ["Bây giờ bạn tập nhắc lại câu chỉ đường rồi cảm ơn. Bạn nghe người quản lý chỉ, rồi nói lại phần chính và thêm Thank you."], [
        ("d2", "m_second", "The second floor. Thank you.", ["w8-l3/second-floor"]),
        ("d6x", "m_across", "Across from the elevator. Thank you.", ["w8-l3/across-from"]),
        ("a_fd", "m_next", "Next to the front desk. Thank you.", ["w8-l3/next-to", "w8-l3/front-desk"]),
    ]),
])

L.part("viet", "Viết", [
    dictation("d2", "It's on the second floor.", review=["w8-l3/second-floor"]),
    dictation("d6x", "It's across from the elevator.", review=["w8-l3/across-from"]),
    dictation("s_next", "The restroom is next to the elevator.", review=["w8-l3/next-to"]),
])

for id, en, vi, a in [
    ("second-floor", "It's on the second floor.", "Nó ở tầng hai.", "d2"), ("next-to", "next to", "cạnh, sát bên", "next_to"), ("across-from", "across from", "đối diện", "across_from"),
    ("pharmacy", "pharmacy", "nhà thuốc", "pharmacy"), ("front-desk", "front desk", "quầy tiếp đón", "front_desk"), ("floor", "floor", "tầng; sàn nhà", "floor"),
    ("what-floor", "What floor?", "Tầng mấy?", "what_floor"), ("s-next", "The restroom is next to the elevator.", "Nhà vệ sinh ở cạnh thang máy.", "s_next"),
]:
    L.card(id, en, vi, a)
L.save()
