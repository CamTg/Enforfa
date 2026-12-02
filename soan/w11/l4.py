import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l4", "Từ nhẹ: a, at, to, from, and",
    "Hết bài này, bạn nghe ra năm từ nhỏ a, at, to, from, and khi chúng bị đọc lướt trong câu, và tự đọc được chúng thật nhẹ với âm /ə/.",
    ["doc", "lan", "minh"],
    listenNote="Năm từ, mỗi từ nghe hai kiểu: đọc riêng, rồi đọc trong câu",
    realTask="Hôm nay, bạn đọc to ba câu I work at a restaurant. I work from nine to five. I have a son and a daughter. Lần đầu bạn đọc rõ từng từ. Lần hai và lần ba bạn đọc lướt các từ at, a, from, to, and. Bạn thu âm lần ba và nghe lại.",
    canDo=["Nghe ra a, at, to, from, and khi chúng bị đọc lướt.", "Đọc năm từ ấy nhẹ, với âm /ə/.", "Nghe ra câu có to với câu có two."],
)

W = [("a", "ˈeɪ.", "a_cook", "a cook", "ɐ kˈʊk.", "một đầu bếp"),
     ("at", "ˈæt.", "at_work", "at work", "ət wˈɜːk.", "ở chỗ làm"),
     ("to", "tˈuː.", "nine_to_five", "nine to five", "nˈaɪn tə fˈaɪv.", "chín giờ tới năm giờ"),
     ("from", "fɹˈʌm.", "from_vietnam", "from Vietnam", "fɹəm viːˌɛtnˈɑːm.", "từ Việt Nam"),
     ("and", "ˈænd.", "son_and", "a son and a daughter", "ɐ sˈʌn ən ɐ dˈɔːɾɚ.", "một trai và một gái")]
for w, ipa, pid, pt, pipa, _ in W:
    L.say(f"w_{w}", w, "lan", ipa=ipa)
    L.say(pid, pt, "lan", ipa=pipa)

L.part("nghe", "Nghe", [
    text("Cùng một từ, hai cách đọc", "Ở bài 2 bạn đã biết từ nối thì đọc nhẹ. Bài này nhìn gần vào năm từ nối hay gặp nhất. Mỗi từ có một dạng mạnh, dùng khi đọc riêng, và một dạng nhẹ, dùng trong câu.",
         "Với mỗi từ, bạn nghe dạng mạnh rồi nghe nó trong một cụm."),
    {"type": "listen", "pass": 1, "title": "Đọc riêng, rồi đọc trong cụm", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": pid, "chunks": [{"en": w, "vi": "đọc riêng", "audio": f"w_{w}"}, {"en": pt, "vi": vi, "audio": pid}]} for w, _, pid, pt, _, vi in W]},
])

L.say("s_at_a", "I work at a restaurant.", "lan")
L.say("s_from_to", "I work from nine to five.", "lan")
L.say("s_and", "I have a son and a daughter.", "lan")
L.say("s_to", "from Monday to Friday", "lan")
L.say("s_two", "I have two children.", "lan")
L.say("s_go_to", "I go to work at seven.", "lan")
L.part("hoc", "Học", [
    text("Âm /ə/ làm việc ở đây",
         "Ở tuần 1 bạn đã gặp /ə/, âm ngắn và mờ nhất của tiếng Anh, trong các âm tiết không nhấn. Từ nối cũng không được nhấn, nên nguyên âm của chúng cũng thu lại thành /ə/.",
         "a đọc là /ə/: {{a_cook}}. at đọc là /ət/: {{at_work}}. to đọc là /tə/: {{nine_to_five}}. from đọc là /frəm/: {{from_vietnam}}."),
    text("and còn mất cả âm cuối",
         "Trong câu, and thường chỉ còn /ən/, có khi chỉ còn /n/: {{son_and}}",
         "Vì vậy rock and roll hay được viết đùa là rock 'n' roll. Bạn nghe thấy một tiếng /n/ nhẹ giữa hai danh từ thì đó là and."),
    text("to và two",
         "Đọc riêng, to và two giống hệt nhau. Trong câu thì khác: two là con số, mang ý, nên luôn mạnh và rõ: {{s_two}}",
         "To là từ nối nên nhẹ: {{s_to}} Khi nghe giờ làm, bạn phân biệt nine to five, tức từ chín tới năm, với nine twenty-five nhờ chỗ này."),
    text("Hai từ nhẹ đứng liền nhau",
         "{{s_at_a}} Hai từ at a dính vào nhau, và âm /t/ ở giữa đọc rất nhanh, nghe gần như \"ơ-đơ\".",
         "{{s_from_to}} Cả from lẫn to đều nhẹ, và hai con số nổi lên."),
    text("Bạn có cần nói như vậy không",
         "Nếu bạn đọc rõ từng từ nối, người nghe vẫn hiểu. Điều quan trọng hơn là tai bạn: người bản xứ luôn đọc lướt những từ này, nên bạn cần biết chúng nghe ra sao để không bỏ sót.",
         "Khi nói, bạn bắt đầu bằng việc làm cho chúng ngắn lại. Âm /ə/ sẽ tự tới."),
])

L.say("t1", "I work at a hotel.", "minh")
L.say("t2", "I work from eight to four.", "minh")
L.say("t3", "I have two brothers.", "lan")
L.say("t4", "I go to work at six.", "minh")
L.say("t5", "a cook and a driver", "lan")
L.say("t6", "from Tuesday to Sunday", "minh")
L.part("luyen", "Luyện", [
    text("Bắt từ nhẹ", "Bạn nghe từng câu và chọn câu đúng. Các lựa chọn chỉ khác nhau ở một từ nhỏ."),
    choose("Nghe một câu rồi chọn câu bạn vừa nghe.", ["I work at a hotel.", "I work in a hotel.", "I work at the hotel."], 0, audio="t1", explain="at a: hai từ nhẹ dính vào nhau.", review=["w11-l4/at-a"]),
    choose("Nghe một câu rồi chọn giờ làm đúng.", ["8:00 – 4:00", "8:24", "8:00 – 2:04"], 0, audio="t2", row=True, tags=True, explain="from eight to four: to là từ nối, đọc nhẹ.", review=["w11-l4/to-two"]),
    choose("Nghe một câu. Bạn nghe thấy to hay two?", ["to", "two"], 1, audio="t3", row=True, explain="I have two brothers. Two là con số, đọc mạnh.", review=["w11-l4/to-two"]),
    choose("Nghe một câu. Bạn nghe thấy to hay two?", ["to", "two"], 0, audio="t4", row=True, explain="I go to work at six. To là từ nối, đọc nhẹ.", review=["w11-l4/to-two"]),
    choose("Nghe một cụm rồi chọn cụm bạn vừa nghe.", ["a cook in a diner", "a cook and a driver", "a cook at a diner"], 1, audio="t5", explain="and chỉ còn là một tiếng /ən/ nhẹ.", review=["w11-l4/and"]),
    choose("Nghe một cụm rồi chọn ý đúng.", ["Từ thứ Ba tới Chủ nhật", "Từ thứ Năm tới Chủ nhật", "Thứ Ba và Chủ nhật"], 0, audio="t6", explain="from Tuesday to Sunday.", review=["w11-l3/mon-fri"]),
    choose("Trong câu, từ a thường đọc thế nào?", ["/eɪ/", "/ə/", "/æ/"], 1, row=True, explain="a là từ nối, đọc là /ə/.", review=["w11-l4/schwa"]),
    choose("Trong câu này, and thường đọc thế nào?", ["/ænd/, rõ cả ba âm", "/ən/, rất nhẹ"], 1, tag="a son and a daughter", explain="Trong câu, and thu lại thành /ən/.", review=["w11-l4/and"]),
    choose("Từ nào trong câu này đọc mạnh?", ["from", "to", "nine"], 2, tag="from nine to five", row=True, explain="Con số mang ý, nên mạnh. From và to là từ nối.", review=["w11-l2/rhythm"]),
    choose("Bạn nghe không ra một từ nhỏ giữa hai từ mạnh. Cách làm hợp lý là gì?", ["Dừng lại và bỏ cả câu.", "Bám vào hai từ mạnh để đoán ý.", "Coi như người nói sai."], 1,
           explain="Từ mạnh mang ý của câu. Từ nhẹ thường đoán được.", review=["w11-l2/rhythm"]),
])

L.part("noi", "Nói", [
    text(None, "Mỗi câu bạn đọc theo mẫu, thu âm lại, rồi nghe bản thu. Bạn đọc lướt năm từ at, a, from, to, and."),
    speak("a", "Đọc cả câu, lướt qua at a.", "s_at_a", "I work at a restaurant.", focus="Nghe xem at a có ngắn hơn hẳn work và restaurant không.", check=False),
    speak("b", "Đọc cả câu, lướt qua from và to.", "s_from_to", "I work from nine to five.", focus="Nghe xem to của bạn có nhẹ không, hay đang nghe như two.", check=False),
    speak("c", "Đọc cả câu, lướt qua and.", "s_and", "I have a son and a daughter.", focus="Nghe xem and có chỉ còn là một tiếng nhẹ không.", check=False),
    speak("d", "Nói giờ làm thật của bạn, hoặc của một người trong nhà.", "s_from_to", "I work from [giờ] to [giờ].", focus="Nghe xem hai con số có nổi lên rõ không.", check=False),
])

L.part("viet", "Viết", [
    text(None, "Bạn nghe cả câu và gõ lại đủ mọi từ. Những từ nhẹ là chỗ dễ sót nhất."),
    dictation("t1", "I work at a hotel.", review=["w11-l4/at-a"]),
    dictation("s_from_to", "I work from nine to five.", review=["w11-l4/to-two"]),
    dictation("s_and", "I have a son and a daughter.", review=["w11-l4/and"]),
    dictation("t4", "I go to work at six.", review=["w11-l4/to-two"]),
])

for id, en, vi, a in [
    ("schwa", "a · at · to · from", "Trong câu đọc nhẹ: /ə/ · /ət/ · /tə/ · /frəm/", "s_from_to"),
    ("at-a", "I work at a restaurant.", "at a dính vào nhau, đọc lướt.", "s_at_a"),
    ("to-two", "nine to five · two children", "to (tới) đọc nhẹ · two (hai) đọc mạnh", "nine_to_five"),
    ("and", "a son and a daughter", "and trong câu chỉ còn /ən/", "son_and"),
    ("go-to-work", "I go to work at seven.", "Tôi đi làm lúc bảy giờ.", "s_go_to"),
]:
    L.card(id, en, vi, a)
L.save()
