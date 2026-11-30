import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *
from so import house, digits

L = Lesson(
    "w6-l4", "Ngắt đúng nhóm khi đọc số",
    "Hết bài này, bạn đọc được địa chỉ và số điện thoại thành từng nhóm có chỗ ngừng, để người nghe ghi kịp, và nghe ra các nhóm số người khác đọc.",
    ["doc", "lan", "staff"],
    listenNote="Một đoạn hội thoại ngắn nghe ba lượt, và ba dãy số đọc theo nhóm",
    realTask="Hôm nay, bạn đọc số điện thoại và địa chỉ của mình thành tiếng, mỗi thứ ba lần, có chỗ ngừng sau từng nhóm. Bạn thu âm một lần, nghe lại, và thử ghi ra giấy theo bản thu xem có kịp không.",
    canDo=["Đọc số điện thoại thành ba nhóm: ba số, ba số, bốn số.", "Đọc địa chỉ có chỗ ngừng sau mỗi phần.", "Nhờ người khác đọc chậm lại: Can you say that slowly, please?"],
)

dlg = L.dialogue("Đọc chậm lại", [
    ("staff", "d1", "What's your phone number?", [("What's", "là gì"), ("your phone number?", "số điện thoại của chị?")], "Số điện thoại của chị là gì?"),
    ("lan", "d2", "Seven one three, five five five, oh one four two.", [("Seven one three,", "bảy một ba,"), ("five five five,", "năm năm năm,"), ("oh one four two.", "không một bốn hai.")], "Bảy một ba, năm năm năm, không một bốn hai."),
    ("staff", "d3", "And your address?", [("And your address?", "còn địa chỉ của chị?")], "Còn địa chỉ của chị?"),
    ("lan", "d4", "Twenty-five Oak Street, Apartment three.", [("Twenty-five Oak Street,", "số 25 đường Oak,"), ("Apartment three.", "căn hộ số 3.")], "Số 25 đường Oak, căn hộ số 3."),
    ("staff", "d5", "Sorry. Can you say that slowly, please?", [("Sorry.", "xin lỗi chị."), ("Can you say that", "chị nói câu đó"), ("slowly,", "chậm thôi,"), ("please?", "được không?")], "Xin lỗi chị. Chị nói chậm lại được không?"),
    ("lan", "d6", "Twenty-five. Oak Street. Apartment three.", [("Twenty-five.", "hai mươi lăm."), ("Oak Street.", "đường Oak."), ("Apartment three.", "căn hộ số 3.")], "Hai mươi lăm. Đường Oak. Căn hộ số 3."),
])
L.audio["d1"]["contour"] = "fall"
L.audio["d3"]["contour"] = "rise"
L.audio["d5"]["contour"] = "rise"
# Số điện thoại đọc theo ba nhóm, như ở tuần 1.
PHONE = {"text": "Seven one three, five five five, oh one four two.", "voice": "af_bella", "spell": ["sˈɛvən wˈʌn θɹˈiː,", "fˈaɪv fˈaɪv fˈaɪv,", "ˈoʊ wˈʌn fˈɔːɹ tˈuː."], "gap": 0.4}
L.audio["d2"] = dict(PHONE)
L.audio["d6"] = {"text": "Twenty-five. Oak Street. Apartment three.", "voice": "af_heart", "spell": ["twˈɛnti fˈaɪv.", "ˈoʊk stɹˈiːt.", "əpˈɑːɹtmənt θɹˈiː."], "gap": 0.45}

L.audio["phone"] = dict(PHONE)
L.audio["zip"] = {"text": "Seven seven oh, three six.", "voice": "af_bella", "spell": ["sˈɛvən sˈɛvən ˈoʊ,", "θɹˈiː sˈɪks."], "gap": 0.3}
L.audio["addr"] = dict(L.audio["d6"])
L.say("fast", "Seven one three five five five oh one four two.", "minh")
L.say("slowly", "Can you say that slowly, please?", "lan", contour="rise")
L.say("slowly_word", "slowly", "lan")

L.part("nghe", "Nghe", [
    text("Nói để người ta ghi kịp", "Nhân viên ghi số điện thoại và địa chỉ của Lan vào máy. Bạn nghe đoạn hội thoại ba lượt, và để ý những chỗ Lan ngừng lại."),
    *dlg,
    {"type": "listen", "pass": 1, "title": "Ba dãy số đọc theo nhóm", "layout": "list", "lines": [
        {"speaker": "doc", "audio": "phone", "chunks": [{"en": "713-555-0142", "vi": "số điện thoại: ba nhóm", "audio": "phone"}]},
        {"speaker": "doc", "audio": "zip", "chunks": [{"en": "77036", "vi": "ZIP code: năm chữ số", "audio": "zip"}]},
        {"speaker": "doc", "audio": "addr", "chunks": [{"en": "25 Oak Street, Apt 3", "vi": "địa chỉ: ba phần", "audio": "addr"}]},
    ]},
])

L.part("hoc", "Học", [
    text("Vì sao phải ngắt nhóm",
         "Người nghe thường vừa nghe vừa gõ. Một dãy mười chữ số đọc liền một hơi thì không ai ghi kịp: {{fast}}",
         "Cũng dãy số ấy, đọc thành ba nhóm có chỗ ngừng, thì dễ ghi hơn nhiều: {{phone}}"),
    text("Số điện thoại: ba, ba, bốn",
         "Số điện thoại ở Mỹ có mười chữ số, viết thành ba nhóm: 713-555-0142. Bạn đọc đúng theo ba nhóm ấy và ngừng ở mỗi dấu gạch.",
         "Trong mỗi nhóm, các chữ số đọc đều nhau. Giọng hơi lên ở cuối hai nhóm đầu, báo rằng còn nữa, và xuống ở nhóm cuối."),
    text("Địa chỉ: ngừng sau mỗi phần",
         "Với địa chỉ, mỗi phần là một nhóm: số nhà và tên đường, số căn hộ, thành phố, bang, ZIP code.",
         "Khi người nghe cần ghi, bạn tách cả số nhà khỏi tên đường, như Lan: {{addr}}"),
    text("ZIP code",
         "ZIP code chỉ có năm chữ số nên đọc liền cũng được. Nhiều người ngừng rất nhẹ sau ba chữ số đầu: {{zip}}"),
    text("Nhờ người khác đọc chậm lại",
         "Khi chính bạn là người phải ghi, bạn nhờ {{slowly|Chị nói chậm lại được không?}} {{slowly_word|chậm}} là từ mới trong câu này.",
         "Ở tuần 1 bạn đã học Please speak slowly. Câu hôm nay dùng khi bạn muốn nghe lại đúng điều vừa nói, lần này chậm hơn."),
])

def phone(id, a, b, c, who):
    def ph(g): return " ".join({"0": "ˈoʊ", "1": "wˈʌn", "2": "tˈuː", "3": "θɹˈiː", "4": "fˈɔːɹ", "5": "fˈaɪv", "6": "sˈɪks", "7": "sˈɛvən", "8": "ˈeɪt", "9": "nˈaɪn"}[x] for x in g)
    L.audio[id] = {"text": f"{a}-{b}-{c}", "voice": who, "spell": [ph(a) + ",", ph(b) + ",", ph(c) + "."], "gap": 0.45}
phone("p1", "832", "555", "0167", "am_michael"); phone("p2", "281", "555", "0193", "af_bella"); phone("p3", "346", "555", "0118", "am_adam")
L.say("h1", "My address is fourteen fifty Pine Street.", "minh")
L.say("h2", "My address is twenty-one thirteen Lake Street.", "boss", teen=True)
for w in ("top", "stop", "cool", "school", "four", "fourth", "late", "let"):
    L.word(w, vary=True)
WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
L.part("luyen", "Luyện", [
    text("Ôn tai, rồi tới các nhóm số", "Bốn câu đầu ôn lại các cặp của bài 2 và của những tuần trước. Sau đó bạn nghe số điện thoại và địa chỉ.",
         "Mỗi lần mở một câu ôn tai, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["top", "stop"], 1, audio="stop", row=True, vary=True, explain="stop có tiếng xì của /s/ ở đầu.", review=["w6-l2/stop"]),
    choose(WORD, ["cool", "school"], 0, audio="cool", row=True, vary=True, explain="cool bắt đầu thẳng bằng /k/.", review=["w2-l2/school"]),
    choose(WORD, ["four", "fourth"], 1, audio="fourth", row=True, vary=True, explain="fourth có âm /θ/ ở cuối.", review=["w5-l2/4th"]),
    choose(WORD, ["late", "let"], 1, audio="let", row=True, vary=True, explain="let có âm /ɛ/ ngắn.", review=["w4-l2/let"]),
    choose("Nghe một số điện thoại rồi chọn số đúng.", ["832-555-0167", "832-555-0176", "823-555-0167"], 0, at=1, audio="p1", explain="eight three two, five five five, oh one six seven.", review=["w6-l4/phone"]),
    choose("Nghe một số điện thoại rồi chọn số đúng.", ["281-555-0139", "218-555-0193", "281-555-0193"], 2, audio="p2", explain="two eight one, five five five, oh one nine three.", review=["w6-l4/phone"]),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["1450", "1415", "4050"], 0, audio="h1", row=True, tags=True, explain="fourteen fifty: 1450. fifty có đuôi ngắn.", review=["w6-l1/1408", "w3-l2/13-30"]),
    choose("Nghe một địa chỉ rồi chọn số nhà đúng.", ["2130", "2113", "2030"], 1, audio="h2", row=True, tags=True, explain="twenty-one thirteen: 2113. thirteen có âm /n/ ở cuối.", review=["w6-l1/1408", "w3-l2/13-30"]),
    choose("Số điện thoại 713-555-0142 đọc thành mấy nhóm?", ["Hai nhóm", "Ba nhóm", "Mười chữ số liền nhau"], 1, explain="Ba nhóm, theo hai dấu gạch: ba số, ba số, rồi bốn số.", review=["w6-l4/phone"]),
    choose("Người kia đọc địa chỉ quá nhanh, bạn ghi không kịp. Bạn nói câu nào?", ["Can you say that slowly, please?", "What does that mean?", "Month first?"], 0,
           explain="Can you say that slowly, please? nhờ người kia nói lại, chậm hơn.", review=["w6-l4/slowly"]),
])

L.part("noi", "Nói", [
    text(None, "Ở hai câu đầu, bạn đọc số điện thoại và địa chỉ thật của mình, theo nhịp của câu mẫu."),
    speak("phone", "Đọc số điện thoại của bạn thành ba nhóm.", "phone", "[ba số], [ba số], [bốn số]", ask="d1", focus="Nghe xem bạn có ngừng rõ ở hai chỗ, sau nhóm đầu và sau nhóm giữa, không.", check=False),
    speak("addr", "Đọc số nhà, tên đường và số căn hộ của bạn, ngừng sau mỗi phần.", "addr", "[số nhà]. [tên đường]. [số căn hộ].", focus="Nghe xem mỗi phần có tách bạch không. Bạn thử ghi lại theo bản thu xem có kịp không.", check=False),
    speak("slowly", "Nhờ người kia nói chậm lại.", "slowly", "Can you say that slowly, please?", focus="Nghe xem đầu slowly có đủ /s/ rồi /l/ không, và giọng bạn có lên ở cuối không."),
])

L.part("viet", "Viết", [
    number("p3", "346-555-0118", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", note="Bạn gõ có dấu gạch hay không đều được.", review=["w6-l4/phone"]),
    number("p1", "832-555-0167", prompt="Nghe một số điện thoại rồi gõ lại bằng chữ số.", review=["w6-l4/phone"]),
    dictation("slowly", "Can you say that slowly, please?", review=["w6-l4/slowly"]),
])

for id, en, vi, a in [
    ("phone", "Seven one three, five five five, oh one four two.", "713-555-0142, đọc thành ba nhóm", "phone"),
    ("slowly", "Can you say that slowly, please?", "Bạn nói chậm lại được không?", "slowly"), ("slowly-word", "slowly", "chậm, một cách chậm rãi", "slowly_word"),
    ("and-address", "And your address?", "Còn địa chỉ của bạn?", "d3"),
]:
    L.card(id, en, vi, a)
L.save()
