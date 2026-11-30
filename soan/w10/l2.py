import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w10-l2", "Ba cách đọc chữ s cuối từ",
    "Hết bài này, bạn biết chữ s của số nhiều có ba cách đọc, /s/ trong hats, /z/ trong bags, /ɪz/ trong boxes, và đọc được chữ s ấy thành tiếng.",
    ["doc", "lan", "minh"],
    listenNote="Chín cặp từ: một cái, rồi nhiều cái",
    realTask="Hôm nay, bạn nhìn quanh nhà và đếm to năm thứ bằng tiếng Anh, mỗi thứ hai lần: one key, two keys; one cup, two cups; one box, two boxes. Bạn nghe xem mình có đọc ra chữ s không.",
    canDo=["Đọc /s/ trong hats, cups, books.", "Đọc /z/ trong bags, keys, pens.", "Đọc /ɪz/ trong boxes, watches, glasses.", "Nghe ra một từ là số ít hay số nhiều."],
)

S = [("hat", "hats"), ("cup", "cups"), ("book", "books")]
Z = [("bag", "bags"), ("key", "keys"), ("pen", "pens")]
IZ = [("box", "boxes"), ("watch", "watches"), ("glass", "glasses")]
for a, b in S + Z + IZ:
    L.word(a, vary=True); L.word(b, vary=True)
    L.pair(f"p_{a}", a, b, voice="af_sarah" if a == "pen" else None)

def block(title, pairs, tag):
    return {"type": "listen", "pass": 1, "title": title, "layout": "pairs",
            "lines": [{"speaker": "doc", "audio": f"p_{a}", "chunks": [{"en": a, "vi": "một", "audio": a}, {"en": b, "vi": tag, "audio": b}]} for a, b in pairs]}

L.part("nghe", "Nghe", [
    text("Một cái, nhiều cái", "Tiếng Việt nói \"hai cái mũ\", từ \"mũ\" giữ nguyên. Tiếng Anh thêm s vào cuối danh từ khi có từ hai cái trở lên, và chữ s ấy phải đọc ra thành tiếng.",
         "Bạn nghe chín cặp từ, chia làm ba nhóm theo cách đọc chữ s. Ở mỗi cặp, bạn bấm Nghe cả đoạn để nghe theo thứ tự A, B, A, B."),
    block("Nhóm 1: thêm /s/", S, "nhiều: /s/"),
    block("Nhóm 2: thêm /z/", Z, "nhiều: /z/"),
    block("Nhóm 3: thêm /ɪz/", IZ, "nhiều: /ɪz/"),
])

L.say("two_bags", "two bags", "lan")
L.say("three_boxes", "three boxes", "lan")
L.say("ten_dollars", "ten dollars", "lan")
L.say("one_dollar", "one dollar", "lan")
L.part("hoc", "Học", [
    text("Vì sao có ba cách đọc",
         "Chữ viết chỉ có một: thêm s, hoặc es. Cách đọc thì đi theo âm đứng ngay trước nó. Bạn không cần thuộc quy tắc để nói đúng; miệng bạn sẽ tự chọn cách dễ đọc nhất, và đó chính là quy tắc.",
         "Điều cần tập là đừng bỏ mất âm ấy, vì tiếng Việt không có phụ âm /s/ hay /z/ ở cuối từ."),
    text("/s/ sau âm không rung",
         "Sau /t/, /p/, /k/, /f/, là những âm không rung ở cổ, chữ s đọc là /s/: {{hats}}, {{cups}}, {{books}}.",
         "Hai âm đọc liền nhau: /ts/, /ps/, /ks/. Bạn đã đọc /ts/ trong It's và /ks/ trong six."),
    text("/z/ sau âm có rung",
         "Sau một nguyên âm hoặc một phụ âm có rung như /ɡ/, /n/, /d/, /l/, /m/, chữ s đọc là /z/: {{bags}}, {{keys}}, {{pens}}.",
         "Đây là âm /z/ bạn đã tập ở tuần 7 với he's và his. Từ dollars cũng thuộc nhóm này: {{one_dollar}}, {{ten_dollars}}."),
    text("/ɪz/ sau âm xì",
         "Sau /s/, /z/, /ʃ/, /tʃ/, /dʒ/, là những âm xì hoặc xát, không thể đọc thêm một /s/ sát vào được. Tiếng Anh chêm một nguyên âm ngắn vào giữa, và từ dài thêm một âm tiết: {{boxes}}, {{watches}}, {{glasses}}.",
         "Box có một âm tiết, boxes có hai: BOK-siz. Những từ này thường viết thêm es."),
    text("Số nhiều trong câu",
         "Sau một số từ hai trở lên, danh từ luôn có s: {{two_bags}}, {{three_boxes}}.",
         "Người nghe dựa vào chữ s ấy để biết bạn nói một hay nhiều. Khi mua hàng, bỏ chữ s có thể khiến người bán đưa bạn một món trong khi bạn cần hai."),
])

WORD = "Nghe một từ rồi chọn từ bạn vừa nghe."
HOW = "Chữ s trong từ này đọc thế nào?"
L.part("luyen", "Luyện", [
    text("Một hay nhiều", "Sáu câu đầu, bạn nghe và chọn từ số ít hay số nhiều. Sau đó bạn chọn cách đọc chữ s.",
         "Mỗi lần mở một câu, bạn nghe một giọng đọc khác nhau."),
    choose(WORD, ["hat", "hats"], 1, audio="hats", row=True, vary=True, explain="hats có /s/ ở cuối, sau /t/.", review=["w10-l2/s"]),
    choose(WORD, ["bag", "bags"], 0, audio="bag", row=True, vary=True, explain="bag kết thúc bằng /ɡ/, không có /z/.", review=["w10-l2/z"]),
    choose(WORD, ["key", "keys"], 1, audio="keys", row=True, vary=True, explain="keys có /z/ ở cuối.", review=["w10-l2/z"]),
    choose(WORD, ["box", "boxes"], 1, audio="boxes", row=True, vary=True, explain="boxes có hai âm tiết.", review=["w10-l2/iz"]),
    choose(WORD, ["book", "books"], 0, audio="book", row=True, vary=True, explain="book kết thúc bằng /k/.", review=["w10-l2/s"]),
    choose(WORD, ["pen", "pens"], 1, audio="pens", row=True, vary=True, explain="pens có /z/ ở cuối, sau /n/.", review=["w10-l2/z"]),
    choose(HOW, ["/s/", "/z/", "/ɪz/"], 0, tag="cups", row=True, explain="Sau /p/, là âm không rung, chữ s đọc là /s/.", review=["w10-l2/s"]),
    choose(HOW, ["/s/", "/z/", "/ɪz/"], 1, tag="phones", row=True, explain="Sau /n/, là âm có rung, chữ s đọc là /z/.", review=["w10-l2/z"]),
    choose(HOW, ["/s/", "/z/", "/ɪz/"], 2, tag="dishes", row=True, explain="Sau /ʃ/, là một âm xì, đuôi đọc là /ɪz/ và từ có thêm một âm tiết.", review=["w10-l2/iz"]),
    choose(HOW, ["/s/", "/z/", "/ɪz/"], 0, tag="jackets", row=True, explain="Sau /t/, chữ s đọc là /s/.", review=["w10-l2/s"]),
    choose("Từ nào có hai âm tiết?", ["bags", "hats", "buses"], 2, row=True, explain="buses kết thúc bằng /ɪz/: BUS-iz.", review=["w10-l2/iz"]),
])

L.seq("m_s", ["hats", "cups", "books"])
L.seq("m_z", ["bags", "keys", "pens"], voice="af_sarah")
L.seq("m_iz", ["boxes", "watches", "glasses"])
L.say("m_count", "one key, two keys. one box, two boxes.", "lan")
L.part("noi", "Nói", [
    text(None, "Bạn đọc từng nhóm theo mẫu, thu âm lại, rồi nghe bản thu. Mỗi nhóm có một điểm cần chú ý khi nghe lại."),
    speak("s", "Đọc ba từ có đuôi /s/.", "m_s", "hats, cups, books", focus="Nghe xem cuối mỗi từ có tiếng xì của /s/ không.", check=False),
    speak("z", "Đọc ba từ có đuôi /z/.", "m_z", "bags, keys, pens", focus="Nghe xem cuối mỗi từ có /z/, có rung, hay bạn đã bỏ mất.", check=False),
    speak("iz", "Đọc ba từ có đuôi /ɪz/.", "m_iz", "boxes, watches, glasses", focus="Nghe xem mỗi từ có đủ hai âm tiết không.", check=False),
    speak("count", "Đếm một rồi hai.", "m_count", "one key, two keys. one box, two boxes.", focus="Nghe xem từ số ít và từ số nhiều của bạn có khác nhau rõ không.", check=False),
])

W = "Nghe một từ rồi gõ lại."
L.part("viet", "Viết", [
    dictation("bags", "bags", prompt=W, vary=True, review=["w10-l2/z"]),
    dictation("hats", "hats", prompt=W, vary=True, review=["w10-l2/s"]),
    dictation("boxes", "boxes", prompt=W, vary=True, review=["w10-l2/iz"]),
    dictation("three_boxes", "three boxes", prompt="Nghe một cụm từ rồi gõ lại.", review=["w10-l2/iz"]),
])

for id, en, vi, a in [
    ("s", "hats · cups · books", "Đuôi /s/, sau âm không rung /t/ /p/ /k/.", "m_s"),
    ("z", "bags · keys · pens", "Đuôi /z/, sau nguyên âm và âm có rung.", "m_z"),
    ("iz", "boxes · watches · glasses", "Đuôi /ɪz/, sau âm xì. Từ dài thêm một âm tiết.", "m_iz"),
    ("two-bags", "one bag · two bags", "một cái túi · hai cái túi", "p_bag"),
]:
    L.card(id, en, vi, a)
L.save()
