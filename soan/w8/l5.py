import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l5", "Biển chỉ dẫn trong toà nhà",
    "Hết bài này, bạn đọc được những tấm biển hay gặp nhất trong một toà nhà: EXIT, ENTRANCE, RESTROOMS, MEN, WOMEN, PUSH, PULL, OUT OF ORDER, EMPLOYEES ONLY, và đọc được bảng chỉ dẫn các tầng.",
    ["lan", "minh"],
    realTask="Hôm nay, ở một toà nhà hay cửa hàng bạn tới, bạn tìm ít nhất năm tấm biển tiếng Anh và đọc to từng tấm. Tấm nào chưa hiểu, bạn chụp lại để tra hoặc hỏi: What does that mean?",
    canDo=["Đọc được EXIT, ENTRANCE, RESTROOMS, MEN, WOMEN.", "Biết PUSH là đẩy, PULL là kéo.", "Hiểu OUT OF ORDER và EMPLOYEES ONLY.", "Tìm một nơi trên bảng chỉ dẫn các tầng."],
)

dlg = L.dialogue("Cánh cửa không mở", [
    ("lan", "d1", "The door is closed.", [("The door", "cái cửa"), ("is closed.", "đóng rồi.")], "Cửa đóng rồi."),
    ("minh", "d2", "No, it's open. Look. It says pull.", [("No,", "không,"), ("it's open.", "nó mở mà."), ("Look.", "nhìn này."), ("It says", "nó ghi"), ("pull.", "kéo.")], "Không, cửa mở mà. Nhìn này. Biển ghi \"kéo\"."),
    ("lan", "d3", "Oh! Pull, not push. Thank you.", [("Oh!", "ồ!"), ("Pull,", "kéo,"), ("not push.", "không phải đẩy."), ("Thank you.", "cảm ơn bạn.")], "Ồ! Kéo chứ không phải đẩy. Cảm ơn bạn."),
    ("minh", "d4", "And the elevator is out of order. The stairs are over there.", [("And the elevator", "còn thang máy"), ("is out of order.", "đang hỏng."), ("The stairs", "cầu thang bộ"), ("are over there.", "ở đằng kia.")], "Mà thang máy đang hỏng. Cầu thang bộ ở đằng kia."),
])

for w in ("exit", "entrance", "push", "pull", "men", "women", "stairs", "elevator"):
    L.word(w)
L.say("restrooms", "restrooms", "lan")
L.say("out_of_order", "out of order", "lan")
L.say("employees_only", "employees only", "lan")
L.say("it_says", "It says pull.", "minh", ipa="ɪt sˈɛz: pˈʊl.")   # có dấu hai chấm thì giọng này đọc rõ pull
L.say("s_ooo", "The elevator is out of order.", "minh")
L.say("what_mean", "What does that mean?", "lan", contour="fall")
DIR = "DIRECTORY|1  Front Desk · Pharmacy|2  Dr. Lee · Dr. Tran|3  Lab · Office"
L.say("dir3", "The lab is on the third floor.", "lan")
L.say("directory", "directory", "lan")

L.part("nghe", "Nghe", [
    text("Lan đẩy mãi không được", "Lan và Minh tới một toà nhà. Lan đẩy cửa mà cửa không mở. Bạn nghe đoạn hội thoại ba lượt."),
    *dlg,
])

L.part("hoc", "Học", [
    text("Ra và vào",
         "Biển [[EXIT]] là {{exit|lối ra}}. Ở Mỹ, biển này thường có chữ đỏ hoặc xanh và luôn sáng đèn, để ai cũng tìm được lối thoát khi có cháy.",
         "Biển [[ENTRANCE]] là {{entrance|lối vào}}. Có nơi ghi ENTER với cùng nghĩa."),
    text("Đẩy và kéo",
         "Trên cửa thường có một trong hai chữ: [[PUSH]] là {{push|đẩy}}, [[PULL]] là {{pull|kéo}}.",
         "Hai từ bắt đầu giống nhau nên dễ lẫn. Push kết thúc bằng /ʃ/ như trong she. Pull kết thúc bằng /l/.",
         "Khi kể lại điều một tấm biển ghi, người ta dùng It says: {{it_says|Nó ghi \"kéo\".}}"),
    text("Nhà vệ sinh",
         "Biển chỉ đường ghi [[RESTROOMS]], có s vì thường có hai phòng: {{restrooms}}. Trên từng cửa ghi [[MEN]] cho {{men|nam}} và [[WOMEN]] cho {{women|nữ}}.",
         "Women viết với chữ o nhưng đọc là /ˈwɪmɪn/, âm đầu như trong win."),
    text("Hai biển báo không dùng được, không vào được",
         "[[OUT OF ORDER]] là {{out_of_order|đang hỏng, tạm ngưng}}. Bạn gặp biển này trên thang máy, máy bán hàng, nhà vệ sinh: {{s_ooo|Thang máy đang hỏng.}}",
         "[[EMPLOYEES ONLY]] là {{employees_only|chỉ dành cho nhân viên}}. Khách không đi qua cửa có biển này."),
    text("Bảng chỉ dẫn các tầng",
         "Ở sảnh nhiều toà nhà có một tấm bảng tên là {{directory|bảng chỉ dẫn}}, ghi mỗi tầng có những gì: [[" + DIR + "]]",
         "Số ở đầu dòng là số tầng. Bạn tìm tên nơi cần tới, rồi nhìn sang số ở đầu dòng ấy: {{dir3|Phòng xét nghiệm ở tầng ba.}}",
         "Dr. là chữ viết tắt của Doctor, đứng trước họ của bác sĩ."),
    text("Gặp biển chưa hiểu",
         "Bạn chỉ vào tấm biển và hỏi một người gần đó: {{what_mean|Cái đó nghĩa là gì?}} Đây là câu bạn đã dùng với mẫu đơn ở tuần 6."),
])

L.say("r1", "It says push.", "lan")
L.say("r2", "The restroom is out of order.", "lan")
L.say("r3", "The exit is on the right.", "minh")
L.part("luyen", "Luyện", [
    choose("Bạn muốn ra khỏi toà nhà. Bạn đi theo biển nào?", ["ENTRANCE", "EXIT", "EMPLOYEES ONLY"], 1, tags=True, row=True, explain="EXIT là lối ra.", review=["w8-l1/exit"]),
    choose("Cửa có biển này. Bạn làm gì?", ["Đẩy cửa", "Kéo cửa", "Không vào"], 1, tag="PULL", row=True, explain="PULL là kéo.", review=["w8-l5/pull"]),
    choose("Cửa có biển này. Bạn làm gì?", ["Đẩy cửa", "Kéo cửa", "Không vào"], 0, tag="PUSH", row=True, explain="PUSH là đẩy.", review=["w8-l5/push"]),
    choose("Cửa có biển này. Bạn là khách. Bạn làm gì?", ["Đẩy cửa", "Kéo cửa", "Không vào"], 2, tag="EMPLOYEES ONLY", row=True, explain="EMPLOYEES ONLY: chỉ dành cho nhân viên.", review=["w8-l5/employees-only"]),
    choose("Thang máy có biển này. Bạn làm gì?", ["Đi thang máy", "Đi cầu thang bộ", "Chờ ở đó"], 1, tag="OUT OF ORDER", row=True, explain="OUT OF ORDER: thang máy đang hỏng.", review=["w8-l5/out-of-order"]),
    choose("Cửa nhà vệ sinh nào dành cho nữ?", ["MEN", "WOMEN"], 1, tags=True, row=True, explain="WOMEN là nữ, MEN là nam.", review=["w8-l5/women"]),
    choose("Bạn nhìn bảng rồi trả lời. Nhà thuốc ở tầng mấy?", ["Tầng một", "Tầng hai", "Tầng ba"], 0, tag=DIR, row=True, explain="Pharmacy nằm ở dòng số 1.", review=["w8-l5/directory", "w8-l3/pharmacy"]),
    choose("Bạn nhìn bảng rồi trả lời. Bạn có hẹn với bác sĩ Tran. Bạn lên tầng mấy?", ["Tầng một", "Tầng hai", "Tầng ba"], 1, tag=DIR, row=True, explain="Dr. Tran nằm ở dòng số 2.", review=["w8-l5/directory"]),
    choose("Nghe một câu rồi chọn tấm biển người ấy đang đọc.", ["PULL", "PUSH"], 1, audio="r1", tags=True, row=True, explain="It says push. Push kết thúc bằng /ʃ/.", review=["w8-l5/push"]),
    choose("Nghe một câu rồi chọn ý đúng.", ["Nhà vệ sinh ở bên phải.", "Nhà vệ sinh đang hỏng.", "Nhà vệ sinh chỉ dành cho nhân viên."], 1, audio="r2", explain="The restroom is out of order.", review=["w8-l5/out-of-order"]),
])

L.part("noi", "Nói", [
    text(None, "Bạn nghe câu mẫu, thu âm câu của mình, rồi nghe lại và so với mẫu."),
    speak("says", "Bạn của bạn đẩy mãi một cánh cửa có biển này. Bạn nói cho họ biết biển ghi gì.", "it_says", "It says pull.", tag="PULL", focus="Nghe xem cuối pull có âm /l/, và đầu từ là /p/ có bật hơi không."),
    speak("ooo", "Nói cho một người biết thang máy đang hỏng.", "s_ooo", "The elevator is out of order.", tag="OUT OF ORDER", focus="Nghe xem out of order có đọc nối liền không: ou-to-vorder."),
    speak("dir", "Bạn nhìn bảng và nói phòng xét nghiệm ở tầng mấy.", "dir3", "The lab is on the third floor.", tag=DIR, focus="Nghe xem third có âm /θ/ ở đầu không."),
    speak("ask", "Bạn chỉ vào một tấm biển chưa hiểu và hỏi nghĩa.", "what_mean", "What does that mean?", focus="Nghe xem cuối mean có âm /n/ không."),
])

L.part("viet", "Viết", [
    dictation("exit", "exit", prompt="Nghe một từ rồi gõ lại.", review=["w8-l1/exit"]),
    dictation("push", "push", prompt="Nghe một từ rồi gõ lại.", review=["w8-l5/push"]),
    dictation("pull", "pull", prompt="Nghe một từ rồi gõ lại.", review=["w8-l5/pull"]),
    dictation("s_ooo", "The elevator is out of order.", review=["w8-l5/out-of-order"]),
])

for id, en, vi, a in [
    ("entrance", "ENTRANCE", "lối vào", "entrance"), ("push", "PUSH", "đẩy", "push"), ("pull", "PULL", "kéo", "pull"),
    ("men", "MEN", "nam", "men"), ("women", "WOMEN", "nữ /ˈwɪmɪn/", "women"),
    ("out-of-order", "OUT OF ORDER", "đang hỏng, tạm ngưng", "out_of_order"), ("employees-only", "EMPLOYEES ONLY", "chỉ dành cho nhân viên", "employees_only"),
    ("directory", "directory", "bảng chỉ dẫn các tầng", "directory"), ("it-says", "It says pull.", "Nó ghi \"kéo\".", "it_says"),
]:
    L.card(id, en, vi, a)
L.save()
