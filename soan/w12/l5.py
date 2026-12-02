import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w12-l5", "Kiểm tra chặng 1: nghe",
    "Bài kiểm tra này có hai mươi mốt câu nghe, chia ba phần: âm, con số, và câu hỏi đáp. Cuối bài, app cho bạn biết bạn đúng bao nhiêu câu ngay lần đầu và phần nào cần ôn thêm. Kết quả chỉ nằm trên máy của bạn.",
    ["doc", "lan", "staff", "minh", "anna", "boss"],
    listenNote="Hai mươi mốt câu nghe, mỗi câu nghe lại bao nhiêu lần cũng được",
    realTask="Hôm nay, bạn xem phần nào trong kết quả thấp nhất, rồi mở lại một bài của phần ấy và làm lại phần Luyện.",
    canDo=["Biết mình nghe được tới đâu sau mười hai tuần: âm, con số, câu hỏi đáp.", "Biết phần nào cần ôn trước khi sang chặng 2."],
)

L.part("mo", "Trước khi làm", [
    text("Cách làm bài kiểm tra này",
         "Bạn làm bài ở một chỗ yên tĩnh, có tai nghe thì tốt. Mỗi câu bạn được nghe lại bao nhiêu lần tuỳ ý, như khi bạn nhờ người đối diện nhắc lại.",
         "App đếm những câu bạn làm đúng ngay lần chọn đầu tiên. Câu sai vẫn làm lại được, và thẻ từ liên quan được đưa lên đầu lịch ôn.",
         "Bài này không có đậu hay rớt. Con số cuối bài giúp bạn quyết định ôn gì trước khi sang chặng 2."),
])

for w in ("seat", "wet", "bad", "bag", "eyes"):
    L.word(w, vary=True)
L.say("n13", "thirteen", "minh", teen=True)
L.say("coffee_q", "Coffee?", "anna", contour="rise")
L.part("am", "Âm", [
    text(None, "Phần này có bảy câu. Mỗi câu bạn nghe một từ hay một câu ngắn, rồi chọn cái bạn vừa nghe."),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["sit", "seat"], 1, audio="seat", row=True, vary=True, explain="seat có âm /iː/ dài.", review=["w1-l4/seat", "w1-l4/sit"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["wet", "wait"], 0, audio="wet", row=True, vary=True, explain="wet có âm /ɛ/ ngắn. Wait có âm /eɪ/ trượt.", review=["w4-l2/wet", "w4-l2/wait"]),
    choose("Nghe một con số rồi chọn số bạn vừa nghe.", ["13", "30"], 0, audio="n13", row=True, explain="thirteen nhấn ở teen và có /n/ ở cuối.", review=["w3-l2/13-30"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bed", "bad"], 1, audio="bad", row=True, vary=True, explain="bad có âm /æ/: miệng mở rộng.", review=["w9-l2/bad"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["bag", "back"], 0, audio="bag", row=True, vary=True, explain="bag: nguyên âm kéo dài hơn, kết thúc bằng /g/.", review=["w10-l4/bag"]),
    choose("Nghe một từ rồi chọn từ bạn vừa nghe.", ["ice", "eyes"], 1, audio="eyes", row=True, vary=True, explain="eyes kết thúc bằng /z/, nguyên âm kéo dài hơn.", review=["w7-l4/eyes"]),
    choose("Nghe một câu ngắn rồi chọn: người nói đang kể hay đang hỏi?", ["Đang kể", "Đang hỏi"], 1, audio="coffee_q", row=True, explain="Giọng đi lên ở cuối: Coffee?", review=["w9-l4/rise"]),
])

L.say("ph", "My phone number is seven one three, five five five, oh one four two.", "minh")
L.say("tot", "Your total is fourteen fifty.", "staff", teen=True)
L.say("bus", "The bus is at six forty-five.", "anna")
L.say("appt", "Your appointment is on March twenty-first.", "staff")
L.say("dob", "My date of birth is June fifth, two thousand five.", "lan")
L.say("addr", "I live at thirteen twenty Pine Street.", "minh", teen=True)
L.part("so", "Con số", [
    text(None, "Phần này có sáu câu. Mỗi câu bạn nghe một câu có con số, rồi gõ con số ấy bằng chữ số."),
    number("ph", "713-555-0142", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w1-l6/phone-number", "w6-l4/phone"]),
    number("tot", "14.50", prompt="Nghe tổng tiền rồi gõ lại bằng chữ số.", review=["w3-l1/your-total", "w3-l3/twelve-fifty"]),
    clock("bus", "6:45", prompt="Nghe giờ xe buýt rồi gõ lại bằng chữ số.", review=["w4-l1/745", "w4-l1/at-745"]),
    datenum("appt", "3/21", prompt="Nghe ngày hẹn rồi gõ lại bằng chữ số, tháng trước, ngày sau.", note="Bạn gõ 3/21 hay 03/21 đều được.", review=["w5-l3/on-may-21", "w5-l3/21st"]),
    datenum("dob", "06/05/2005", prompt="Nghe một ngày sinh rồi gõ lại theo kiểu MM/DD/YYYY.", note="Bạn gõ 6/5/2005 hay 06/05/2005 đều được.", review=["w5-l5/a-dob", "w5-l4/2005"]),
    number("addr", "1320", prompt="Nghe một địa chỉ rồi gõ lại số nhà bằng chữ số.", review=["w6-l1/1408", "w6-l1/i-live-at"]),
])

L.say("q_from", "Where are you from?", "anna", contour="fall")
L.say("q_spell", "Can you spell that, please?", "staff", contour="rise")
L.say("q_close", "What time do you close?", "minh", contour="fall")
L.say("q_rest", "Excuse me. Where is the restroom?", "anna", contour="fall")
L.say("q_ec", "Who is your emergency contact?", "staff", contour="fall")
L.say("q_these", "How much are these?", "minh", contour="fall")
L.say("q_do", "What do you do?", "boss", contour="fall")
L.say("s_pharm", "The pharmacy is on the second floor, across from the elevator.", "staff")
L.part("cau", "Câu hỏi đáp", [
    text(None, "Phần này có tám câu. Ở bảy câu đầu, bạn nghe một câu hỏi rồi chọn câu đáp hợp với câu hỏi ấy. Ở câu cuối, bạn nghe một câu chỉ đường."),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["I'm from Vietnam.", "I'm in the kitchen.", "I'm fine, thanks."], 0, at=1, audio="q_from", explain="Where are you from? hỏi quê.", review=["w1-l5/where-from", "w1-l5/im-from"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["Yes, it is.", "It's a pen.", "N-G-U-Y-E-N."], 2, audio="q_spell", explain="Can you spell that, please? Người hỏi nhờ bạn đánh vần.", review=["w1-l2/spell-that"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["We close at nine.", "It's Monday.", "It's nine dollars."], 0, audio="q_close", explain="What time do you close? hỏi giờ đóng cửa.", review=["w4-l3/q-close", "w4-l3/we-close"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["It's cold today.", "It's next to the elevator.", "It's my wallet."], 1, audio="q_rest", explain="Where is the restroom? hỏi chỗ.", review=["w8-l1/where-is", "w8-l3/next-to"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["My address is 25 Oak Street.", "I'm a cook.", "My husband. His name is Nam."], 2, audio="q_ec", explain="Who is your emergency contact? hỏi người cần báo tin.", review=["w7-l6/who-is", "w7-l6/my-ec"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["It's five dollars.", "They're five dollars each.", "It's five o'clock."], 1, audio="q_these", explain="Hỏi bằng are these thì đáp bằng They're.", review=["w10-l3/how-much-are", "w10-l3/theyre"]),
    choose("Nghe câu hỏi rồi chọn câu đáp.", ["I'm a nurse.", "I'm tired.", "I'm at work."], 0, at=2, audio="q_do", explain="What do you do? hỏi nghề.", review=["w11-l1/what-do", "w11-l1/im-a"]),
    choose("Nghe một câu chỉ đường rồi chọn ý đúng.", ["Tầng hai, cạnh thang máy", "Tầng hai, đối diện thang máy", "Tầng một, đối diện thang máy"], 1, audio="s_pharm", explain="On the second floor, across from the elevator.", review=["w8-l3/second-floor", "w8-l3/across-from"]),
])

L.part("ketqua", "Kết quả", [
    {"type": "result", "prompt": "Kết quả phần nghe", "bands": [
        {"min": 0.85, "body": ["Bạn nghe vững nội dung của chặng 1. Những câu còn sai đã nằm sẵn trong lịch ôn thẻ từ, bạn ôn theo lịch là đủ."]},
        {"min": 0.6, "body": ["Bạn nghe được phần lớn nội dung của chặng 1. Bạn xem phần nào có ít câu đúng nhất ở bảng trên, rồi ôn phần ấy trong vài ngày tới song song với việc học tiếp."]},
        {"min": 0, "body": ["Nhiều chỗ của chặng 1 còn chưa chắc. Bạn nên dành một tuần ôn lại trước khi sang chặng 2, vì chặng 2 dùng lại toàn bộ con số, giờ, ngày tháng và các mẫu câu hỏi đáp này."]},
     ], "body": [
        "Phần Âm thấp: bạn làm lại các bài phát âm sau: bài 4 tuần 1, bài 2 tuần 3, bài 2 tuần 4, bài 4 tuần 7, bài 2 và bài 4 tuần 9, bài 4 tuần 10.",
        "Phần Con số thấp: bạn làm lại tuần 3 (giá tiền), tuần 4 (giờ), tuần 5 (ngày tháng) và bài 1 của tuần 6 (số nhà).",
        "Phần Câu hỏi đáp thấp: bạn nghe lại đoạn hội thoại ở bài 1 của mỗi tuần, mỗi ngày một đoạn.",
        "Bài tiếp theo kiểm tra đọc và viết."]},
])

L.save()
