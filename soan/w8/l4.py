import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w8-l4", "Nối âm: Where‿is‿it?",
    "Hết bài này, bạn nghe ra các từ bị nối liền trong câu chỉ đường, và tự nối được phụ âm cuối sang nguyên âm đầu của từ sau: Where‿is, It's‿on, It's‿over there.",
    ["doc", "lan", "minh"],
    listenNote="Sáu câu, mỗi câu nghe hai kiểu: đọc rời từng từ, rồi đọc nối như ngoài đời",
    realTask="Hôm nay, bạn đọc to ba câu Where is it? It's on the left. It's over there. Mỗi câu bạn đọc rời từng từ một lần, rồi đọc nối liền ba lần. Bạn thu âm lần cuối và nghe lại.",
    canDo=["Nghe ra từng từ trong một câu đọc nối.", "Nối phụ âm cuối sang nguyên âm đầu của từ sau.", "Đọc next to và across from thành một cụm liền."],
)

S = [("where_is_it", "Where is it?", "whe-ri-zit", "Nó ở đâu?"), ("its_on", "It's on the left.", "it-son the left", "Nó ở bên trái."),
     ("its_over", "It's over there.", "it-so-ver there", "Nó ở đằng kia."), ("next_to", "It's next to the exit.", "nex-to the-yexit", "Nó ở cạnh lối ra."),
     ("across", "It's across from the office.", "it-sa-cross from the-yoffice", "Nó ở đối diện văn phòng."), ("is_it", "Is it on the second floor?", "i-zi-ton the second floor", "Nó ở tầng hai phải không?")]
for id, t, _, _ in S:
    if id == "is_it": L.say(id, t, "lan", contour="rise")
    elif t.endswith("?"): L.say(id, t, "lan", contour="fall")
    else: L.say(id, t, "lan")
L.audio["slow_where"] = {"text": "Where. is. it?", "voice": "af_heart", "spell": ["wˈɛɹ.", "ˈɪz.", "ˈɪt."], "gap": 0.3}
L.audio["slow_on"] = {"text": "It's. on. the. left.", "voice": "af_heart", "spell": ["ˈɪts.", "ˈɔn.", "ðˈə.", "lˈɛft."], "gap": 0.3}
L.audio["slow_over"] = {"text": "It's. over. there.", "voice": "af_heart", "spell": ["ˈɪts.", "ˈoʊvɚ.", "ðˈɛɹ."], "gap": 0.3}

L.part("nghe", "Nghe", [
    text("Vì sao nghe không ra từng từ", "Khi đọc từng từ riêng, bạn nhận ra hết. Khi người ta nói cả câu, các từ dính vào nhau và nghe như một từ dài. Bài này tập đúng chỗ đó.",
         "Ba câu đầu, bạn nghe bản đọc rời rồi bản đọc nối. Ba câu sau chỉ có bản đọc nối."),
    {"type": "listen", "pass": 1, "title": "Đọc rời, rồi đọc nối", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": b, "chunks": [{"en": t, "vi": "đọc rời", "audio": a}, {"en": t, "vi": "đọc nối", "audio": b}]}
               for a, b, t in [("slow_where", "where_is_it", "Where is it?"), ("slow_on", "its_on", "It's on the left."), ("slow_over", "its_over", "It's over there.")]]},
    {"type": "listen", "pass": 1, "title": "Ba câu đọc nối", "layout": "list",
     "lines": [{"speaker": "doc", "audio": id, "chunks": [{"en": t, "vi": vi, "audio": id}]} for id, t, _, vi in S[3:]]},
])

L.say("an_exit", "an exit", "lan")
L.say("next_to_p", "next to", "lan")
L.say("across_from_p", "across from", "lan")
L.say("second_floor_p", "second floor", "lan")
L.part("hoc", "Học", [
    text("Phụ âm cuối nối sang nguyên âm đầu",
         "Khi một từ kết thúc bằng phụ âm và từ sau bắt đầu bằng nguyên âm, phụ âm ấy được đọc dính vào từ sau. Bạn đã gặp điều này ở tuần 2 với {{an_exit|an‿exit}}.",
         "{{where_is_it}} có hai chỗ nối: /r/ của where nối sang is, và /z/ của is nối sang it. Câu nghe như whe-ri-zit.",
         "Tiếng Việt đọc tách từng tiếng, nên người Việt hay ngắt sau mỗi từ. Nói như vậy vẫn hiểu được. Điều khó là nghe: người bản xứ luôn nối, nên tai bạn phải quen."),
    text("It's + nguyên âm",
         "It's kết thúc bằng /ts/. Trước một nguyên âm, cụm /ts/ ấy chạy sang từ sau: {{its_on}} nghe như it-son, {{its_over}} nghe như it-so-ver.",
         "Đây cũng là một cách giữ âm cuối. Nếu bạn thấy khó đọc /ts/ ở cuối it's, bạn cứ để nó dính sang từ sau thì lại dễ hơn."),
    text("Hai phụ âm giống nhau chỉ đọc một lần",
         "Trong {{next_to_p}}, âm /t/ cuối của next và âm /t/ đầu của to nhập làm một: nex-to. Bạn không cần bật hai lần.",
         "Trong {{across_from_p}}, /s/ kéo dài rồi tới /f/, không có khoảng nghỉ ở giữa."),
    text("Âm cuối không bật ra",
         "Trong {{second_floor_p}}, âm /d/ cuối của second chỉ được chặn lại chứ không bật ra, rồi môi chuyển ngay sang /f/. Lưỡi vẫn chạm đúng chỗ của /d/.",
         "Chặn mà không bật khác với bỏ hẳn. Nếu bỏ hẳn, second nghe thành \"secon\"; nếu chặn, người nghe vẫn nhận ra có một phụ âm ở đó."),
    text("Cách tập",
         "Bạn đọc từ cuối câu ngược lên: left. the left. on the left. It's on the left. Mỗi lần thêm một mảnh, bạn nối nó vào phần đã đọc trơn.",
         "Cách này giữ cho đoạn cuối câu, là đoạn mang ý chính, luôn được tập nhiều nhất."),
])

L.say("c1", "It's on the right.", "minh")
L.say("c2", "It's over there.", "minh")
L.say("c3", "Where is the office?", "minh", contour="fall")
L.say("c4", "Is it open?", "lan", contour="rise")
L.say("c5", "It's across from the exit.", "minh")
HOW = "Nghe một câu đọc nối rồi chọn số từ của câu ấy."
L.part("luyen", "Luyện", [
    text("Đếm từ, rồi chọn câu", "Ở bốn câu đầu, bạn nghe một câu và đếm xem câu ấy có mấy từ. It's tính là một từ. Sau đó bạn chọn câu mình nghe được."),
    choose(HOW, ["2", "3", "4"], 1, audio="where_is_it", row=True, explain="Where is it? có ba từ, nghe như whe-ri-zit.", review=["w8-l4/where-is-it"]),
    choose(HOW, ["2", "3", "4"], 2, audio="c1", row=True, explain="It's on the right. có bốn từ.", review=["w8-l4/its-on"]),
    choose(HOW, ["2", "3", "4"], 1, audio="c4", row=True, explain="Is it open? có ba từ, nghe như i-zi-topen.", review=["w8-l4/where-is-it"]),
    choose(HOW, ["3", "4", "5"], 2, audio="c5", row=True, explain="It's across from the exit. có năm từ.", review=["w8-l3/across-from"]),
    choose("Nghe một câu rồi chọn câu bạn vừa nghe.", ["It's on the left.", "It's on the right."], 1, audio="c1", row=True, explain="It's on the right.", review=["w8-l1/on-right"]),
    choose("Nghe một câu rồi chọn câu bạn vừa nghe.", ["It's over there.", "It's right here."], 0, audio="c2", row=True, explain="It's over there.", review=["w8-l1/over-there"]),
    choose("Nghe một câu rồi chọn câu bạn vừa nghe.", ["Where is the exit?", "Where is the office?", "Where is the elevator?"], 1, audio="c3", explain="Where is the office?", review=["w8-l2/office"]),
    choose("Trong câu \"Where is it?\", âm /z/ của is nối sang từ nào?", ["Where", "it"], 1, row=True, explain="/z/ là âm cuối của is, nối sang nguyên âm đầu của it.", review=["w8-l4/where-is-it"]),
    choose("Trong \"next to\", bạn bật âm /t/ mấy lần?", ["Một lần", "Hai lần"], 0, row=True, explain="Hai âm /t/ nhập làm một: nex-to.", review=["w8-l3/next-to"]),
    choose("Chỗ nào trong câu này có nối phụ âm sang nguyên âm?", ["It's‿on", "on‿the", "the‿left"], 0, tag="It's on the left.", row=True, explain="It's kết thúc bằng phụ âm, on bắt đầu bằng nguyên âm.", review=["w8-l4/its-on"]),
])

L.part("noi", "Nói", [
    text(None, "Mỗi câu bạn đọc theo mẫu đọc nối, thu âm lại, rồi nghe bản thu. Bạn có thể tập từ cuối câu ngược lên trước khi thu."),
    speak("a", "Đọc nối cả câu.", "where_is_it", "Where‿is‿it?", focus="Nghe xem ba từ có liền thành một hơi không: whe-ri-zit.", check=False),
    speak("b", "Đọc nối cả câu.", "its_on", "It's‿on the left.", focus="Nghe xem /ts/ có chạy sang on không: it-son.", check=False),
    speak("c", "Đọc nối cả câu.", "its_over", "It's‿over there.", focus="Nghe xem bạn có ngắt sau It's không. Mẫu không ngắt.", check=False),
    speak("d", "Đọc nối cả câu.", "next_to", "It's next‿to the exit.", focus="Nghe xem next to có chỉ một âm /t/ không.", check=False),
])

L.part("viet", "Viết", [
    text(None, "Bạn nghe câu đọc nối và gõ lại từng từ. Đây là bài tập tách từ bằng tai."),
    dictation("where_is_it", "Where is it?", review=["w8-l4/where-is-it"]),
    dictation("c1", "It's on the right.", review=["w8-l1/on-right"]),
    dictation("c4", "Is it open?", review=["w4-l3/we-open"]),
    dictation("is_it", "Is it on the second floor?", review=["w8-l3/second-floor"]),
])

for id, en, vi, a in [
    ("where-is-it", "Where‿is‿it?", "Nó ở đâu? Đọc nối: whe-ri-zit", "where_is_it"),
    ("its-on", "It's‿on the left.", "Nó ở bên trái. Đọc nối: it-son", "its_on"),
    ("its-over", "It's‿over there.", "Nó ở đằng kia. Đọc nối: it-so-ver", "its_over"),
]:
    L.card(id, en, vi, a)
L.save()
