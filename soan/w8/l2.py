import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l2", "Âm /ð/ trong the và there",
    "Hết bài này, bạn đọc được the thật nhẹ trước một danh từ, biết khi nào the đọc là /ði/, và đọc được there, over there với âm /ð/.",
    ["doc", "lan", "minh"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, sáu cụm từ có the, và ba cặp từ",
    realTask="Hôm nay, bạn đọc to sáu cụm the restroom, the stairs, the door, the exit, the elevator, the office, mỗi cụm năm lần. Bạn đọc the thật nhẹ và nhanh, rồi nhấn vào danh từ đứng sau.",
    canDo=["Đọc the nhẹ và nhanh trước danh từ.", "Đọc the là /ði/ trước exit, elevator, office.", "Đọc there và over there với âm /ð/."],
)

dlg = L.dialogue("Tìm lối ra", [
    ("minh", "d1", "Where's the exit?", [("Where's", "ở đâu"), ("the exit?", "lối ra?")], "Lối ra ở đâu?"),
    ("lan", "d2", "It's over there, next to the stairs.", [("It's", "nó ở"), ("over there,", "đằng kia,"), ("next to", "cạnh"), ("the stairs.", "cầu thang bộ.")], "Ở đằng kia, cạnh cầu thang bộ."),
    ("minh", "d3", "And the elevator?", [("And", "còn"), ("the elevator?", "thang máy?")], "Còn thang máy?"),
    ("lan", "d4", "The elevator is there, on the left.", [("The elevator", "thang máy"), ("is there,", "ở đó,"), ("on the left.", "bên trái.")], "Thang máy ở đó, bên trái."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"

A = [("the_restroom", "the restroom", "/ðə/ · nhà vệ sinh"), ("the_stairs", "the stairs", "/ðə/ · cầu thang bộ"), ("the_door", "the door", "/ðə/ · cái cửa")]
B = [("the_exit", "the exit", "/ði/ · lối ra"), ("the_elevator", "the elevator", "/ði/ · thang máy"), ("the_office", "the office", "/ði/ · văn phòng")]
for id, t, _ in A + B:
    L.say(id, t, "lan")
PAIRS = [("day", "they"), ("dare", "there"), ("den", "then")]
for a, b in PAIRS:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b)
for w in ("there", "door", "office"):
    L.word(w)
L.say("over_there", "over there", "lan")
L.say("its_over_there", "It's over there.", "lan")
L.say("wheres_the", "Where's the restroom?", "lan", contour="fall")
L.say("on_the_left", "on the left", "lan")
L.say("next_to_the", "next to the stairs", "lan")

L.part("nghe", "Nghe", [
    text("Một từ nhỏ có mặt ở khắp nơi", "The là từ được dùng nhiều nhất trong tiếng Anh, và nó bắt đầu bằng âm /ð/. Bạn nghe đoạn hội thoại ba lượt, rồi nghe sáu cụm từ có the và ba cặp từ.",
         "Ở phần các cặp từ, bạn bấm Nghe cả đoạn để nghe từng cặp đọc theo thứ tự A, B, A, B."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Sáu cụm từ có the", "layout": "list",
     "lines": [{"speaker": "doc", "audio": id, "chunks": [{"en": t, "vi": vi, "audio": id}]} for id, t, vi in A + B]},
    {"type": "listen", "pass": 1, "title": "Ba cặp /d/ và /ð/", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "/d/", "audio": a}, {"en": b, "vi": "/ð/", "audio": b}]} for a, b in PAIRS]},
])

L.part("hoc", "Học", [
    text("The đọc rất nhẹ",
         "Trong câu, the không bao giờ được nhấn. Nó đọc là /ðə/, với nguyên âm /ə/ ngắn và mờ như chữ \"ơ\" đọc lướt: {{the_restroom}}, {{the_stairs}}, {{the_door}}.",
         "Sức nặng của cụm từ nằm ở danh từ đứng sau. Bạn đọc the nhanh tới mức nó gần như dính vào danh từ: the-RESTroom."),
    text("The trước một nguyên âm",
         "Khi từ đứng sau bắt đầu bằng một nguyên âm, the đọc là /ði/, gần như chữ \"đi\" đọc nhẹ: {{the_exit}}, {{the_elevator}}, {{the_office}}.",
         "Lý do cũng giống a và an ở tuần 2: hai nguyên âm đứng liền nhau thì khó đọc, nên tiếng Anh đổi âm để nối cho trơn.",
         "Nếu bạn đọc /ðə/ ở cả hai trường hợp, người nghe vẫn hiểu. Biết quy tắc này giúp bạn nghe ra the khi người khác nói nhanh."),
    text("Đầu lưỡi ở đâu",
         "Với /ð/, đầu lưỡi chạm nhẹ vào mép răng trên, hơi đi qua liên tục và cổ họng rung. Vì the rất ngắn nên lưỡi chỉ chạm thoáng qua.",
         "Bạn so từng cặp, từ đầu bắt đầu bằng /d/, từ sau bằng /ð/: {{p_day}} {{p_dare}} {{p_den}}"),
    text("there và over there",
         "{{there|đó, kia}} cũng bắt đầu bằng /ð/. Khác với the, từ này được nhấn rõ: {{over_there|đằng kia}}, {{its_over_there|Nó ở đằng kia.}}",
         "Trong over there, âm /r/ cuối của over nối sang there, và giọng nhấn vào there."),
    text("The trong các cụm chỉ đường",
         "Các cụm chỉ đường của tuần này đều có the ở giữa, đọc lướt: {{on_the_left|bên trái}}, {{next_to_the|cạnh cầu thang bộ}}, {{wheres_the|Nhà vệ sinh ở đâu?}}"),
])

for w in ("light", "night", "ice", "eyes", "stop", "top"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới /ð/", "Ba câu đầu ôn lại các cặp của những tuần trước. Sau đó là các cặp và quy tắc của bài này.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["light", "night"], 1, audio="night", row=True, vary=True, explain="night bắt đầu bằng /n/.", review=["w7-l4/light"]),
    choose(WORD, ["ice", "eyes"], 1, audio="eyes", row=True, vary=True, explain="eyes kết thúc bằng /z/.", review=["w7-l4/eyes"]),
    choose(WORD, ["top", "stop"], 0, audio="top", row=True, vary=True, explain="top bắt đầu thẳng bằng /t/.", review=["w6-l2/stop"]),
    choose(WORD, ["dare", "there"], 1, audio="there", row=True, vary=True, explain="there bắt đầu bằng /ð/: hơi đi qua liên tục.", review=["w8-l2/there"]),
    choose(WORD, ["day", "they"], 0, audio="day", row=True, vary=True, explain="day bắt đầu bằng /d/: hơi bị chặn rồi bật ra.", review=["w7-l2/they"]),
    choose(WORD, ["den", "then"], 0, audio="den", row=True, vary=True, explain="den bắt đầu bằng /d/."),
    choose("Trong cụm này, the đọc thế nào?", ["/ðə/", "/ði/"], 1, tag="the exit", row=True, explain="exit bắt đầu bằng một nguyên âm, nên the đọc là /ði/.", review=["w8-l2/the-exit"]),
    choose("Trong cụm này, the đọc thế nào?", ["/ðə/", "/ði/"], 0, tag="the restroom", row=True, explain="restroom bắt đầu bằng một phụ âm, nên the đọc là /ðə/.", review=["w8-l2/the-restroom"]),
    choose("Trong cụm này, the đọc thế nào?", ["/ðə/", "/ði/"], 1, tag="the office", row=True, explain="office bắt đầu bằng một nguyên âm, nên the đọc là /ði/.", review=["w8-l2/the-exit"]),
    choose("Trong cụm \"the stairs\", từ nào được nhấn?", ["the", "stairs"], 1, row=True, explain="The luôn đọc nhẹ. Sức nặng nằm ở danh từ.", review=["w8-l2/the-restroom"]),
    choose("Nghe một cụm từ rồi chọn cụm bạn vừa nghe.", ["the exit", "the elevator", "the office"], 1, audio="the_elevator", row=True, explain="the elevator: thang máy.", review=["w8-l1/elevator"]),
])

L.say("m_a", "the restroom, the stairs, the door.", "lan")
L.say("m_b", "the exit, the elevator, the office.", "lan")
L.say("m_c", "It's over there, on the left.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("a", "Đọc ba cụm có the là /ðə/.", "m_a", "the restroom, the stairs, the door", focus="Nghe xem the có nhẹ và ngắn hơn hẳn danh từ đứng sau không.", check=False),
    speak("b", "Đọc ba cụm có the là /ði/.", "m_b", "the exit, the elevator, the office", focus="Nghe xem the có nối trơn sang nguyên âm đứng sau không.", check=False),
    speak("c", "Đọc một câu chỉ đường có there và the.", "m_c", "It's over there, on the left.", focus="Nghe xem there có được nhấn, còn the thì lướt nhẹ không."),
    speak("d", "Hỏi xem nhà vệ sinh ở đâu.", "wheres_the", "Where's the restroom?", focus="Nghe xem cuối where's có âm /z/ rồi mới tới /ð/ của the không."),
])

L.part("viet", "Viết", [
    dictation("there", "there", prompt="Nghe một từ rồi gõ lại. Từ này nghĩa là \"đó, kia\".", review=["w8-l2/there"]),
    dictation("the_exit", "the exit", prompt="Nghe một cụm từ rồi gõ lại.", review=["w8-l2/the-exit"]),
    dictation("its_over_there", "It's over there.", review=["w8-l1/over-there"]),
    dictation("d1", "Where's the exit?", review=["w8-l1/where-is"]),
])

for id, en, vi, a in [
    ("the-restroom", "the restroom", "the đọc /ðə/ trước một phụ âm", "the_restroom"),
    ("the-exit", "the exit", "the đọc /ði/ trước một nguyên âm", "the_exit"),
    ("there", "there", "đó, kia /ðɛr/", "there"),
    ("door", "door", "cái cửa", "door"),
    ("office", "office", "văn phòng", "office"),
]:
    L.card(id, en, vi, a)
L.save()
