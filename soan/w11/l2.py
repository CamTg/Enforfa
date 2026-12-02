import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from common import *

L = Lesson(
    "w11-l2", "Nhịp của câu: từ mạnh và từ nhẹ",
    "Hết bài này, bạn nghe ra những từ được nhấn trong một câu tiếng Anh, và tự nói được câu có nhịp: từ mang ý chính thì mạnh và dài, từ nối thì nhẹ và nhanh.",
    ["doc", "lan", "minh"],
    listenNote="Sáu câu, mỗi câu nghe hai kiểu: gõ nhịp chỉ với từ mạnh, rồi cả câu",
    realTask="Hôm nay, bạn nói ba câu về mình, I'm a…, I'm from…, I live in…, và vỗ tay vào mỗi từ mạnh. Bạn thu âm lại rồi nghe xem các từ a, from, in có nhẹ hơn hẳn những từ còn lại không.",
    canDo=["Nghe ra từ được nhấn trong câu.", "Nói từ mang ý chính mạnh và dài hơn.", "Nói a, at, in, from nhẹ và nhanh."],
)

S = [("s1", "I'm a COOK.", "I'm a cook.", "COOK", "Tôi là đầu bếp."),
     ("s2", "I'm from VietNAM.", "I'm from Vietnam.", "VietNAM", "Tôi từ Việt Nam tới."),
     ("s3", "I LIVE in HOUSton.", "I live in Houston.", "LIVE … HOUSton", "Tôi sống ở Houston."),
     ("s4", "I WORK at a REStaurant.", "I work at a restaurant.", "WORK … REStaurant", "Tôi làm ở một nhà hàng."),
     ("s5", "I HAVE two CHILdren.", "I have two children.", "HAVE … TWO … CHILdren", "Tôi có hai con."),
     ("s6", "My HUSband is a DRIver.", "My husband is a driver.", "HUSband … DRIver", "Chồng tôi là tài xế.")]
for id, _, t, _, _ in S:
    L.say(id, t, "lan")
L.audio["k3"] = {"text": "live. Houston.", "voice": "af_heart", "spell": ["lˈɪv.", "hjˈuːstən."], "gap": 0.25}
L.audio["k4"] = {"text": "work. restaurant.", "voice": "af_heart", "spell": ["wˈɜːk.", "ɹˈɛstɹɑːnt."], "gap": 0.25}
L.audio["k6"] = {"text": "husband. driver.", "voice": "af_heart", "spell": ["hˈʌzbənd.", "dɹˈaɪvɚ."], "gap": 0.25}

L.part("nghe", "Nghe", [
    text("Tiếng Anh có nhịp mạnh nhẹ", "Trong tiếng Việt, mỗi tiếng được đọc rõ và dài gần bằng nhau. Trong tiếng Anh, chỉ một vài từ trong câu được đọc mạnh và dài; các từ còn lại bị nén lại giữa chúng.",
         "Ba câu đầu, bạn nghe riêng những từ mạnh, rồi nghe cả câu. Bạn sẽ thấy cả câu không dài hơn bao nhiêu so với chỉ các từ mạnh."),
    {"type": "listen", "pass": 1, "title": "Chỉ từ mạnh, rồi cả câu", "layout": "pairs",
     "lines": [{"speaker": "doc", "audio": b, "chunks": [{"en": k, "vi": "chỉ từ mạnh", "audio": a}, {"en": t, "vi": "cả câu", "audio": b}]}
               for a, b, k, t in [("k3", "s3", "LIVE … HOUSton", "I LIVE in HOUSton."), ("k4", "s4", "WORK … REStaurant", "I WORK at a REStaurant."), ("k6", "s6", "HUSband … DRIver", "My HUSband is a DRIver.")]]},
    {"type": "listen", "pass": 1, "title": "Ba câu nữa", "layout": "list",
     "lines": [{"speaker": "doc", "audio": id, "chunks": [{"en": show, "vi": vi, "audio": id}]} for id, show, _, _, vi in (S[0], S[1], S[4])]},
])

L.say("a", "a", "lan", ipa="ɐ.")
L.say("slow_wrong", "I. am. a. cook.", "lan")
L.audio["slow_wrong"] = {"text": "I. am. a. cook.", "voice": "af_heart", "spell": ["ˈaɪ.", "ˈæm.", "ˈeɪ.", "kˈʊk."], "gap": 0.12}
L.part("hoc", "Học", [
    text("Từ nào mạnh",
         "Từ mạnh là từ mang ý: tên người, tên vật, tên nơi, hành động, con số, từ tả. Trong {{s4}}, đó là work và restaurant.",
         "Nếu bạn chỉ nghe được hai từ ấy, bạn vẫn hiểu cả câu. Người bản xứ nghe theo đúng cách đó."),
    text("Từ nào nhẹ",
         "Từ nhẹ là từ nối: a, an, the, at, in, from, to, is, am, và thường cả I, my. Chúng được đọc nhanh, nhỏ, và nguyên âm thu lại thành /ə/.",
         "Trong {{s1}}, hai từ I'm a lướt qua rất nhanh, và cả sức nặng dồn vào cook."),
    text("Mạnh nghĩa là gì",
         "Từ mạnh được đọc dài hơn, cao hơn và rõ hơn. Nếu là từ nhiều âm tiết, phần mạnh rơi vào âm tiết có trọng âm mà bạn đã học ở tuần 1: HUS-band, DRI-ver, RES-tau-rant.",
         "Bạn không cần nói to hơn. Kéo dài nguyên âm của từ mạnh là đủ."),
    text("Nếu đọc đều như tiếng Việt",
         "Bạn nghe một câu đọc đều từng từ: {{slow_wrong}} Người nghe vẫn hiểu, nhưng phải cố, vì họ không biết từ nào là chính.",
         "Rồi nghe câu có nhịp: {{s1}}",
         "Ngược lại, khi bạn nghe người bản xứ nói nhanh, những chỗ bạn nghe không ra thường chính là các từ nhẹ. Biết vậy, bạn bám vào từ mạnh để đoán ý."),
    text("Cách tập: vỗ tay",
         "Bạn vỗ tay đều, mỗi nhịp một từ mạnh: LIVE, HOUS-ton. Giữ nguyên nhịp vỗ ấy, bạn nhét các từ nhẹ vào giữa: I LIVE in HOUS-ton.",
         "Nhịp vỗ không chậm lại khi có thêm từ nhẹ. Từ nhẹ phải tự co lại cho vừa."),
])

L.say("t1", "I'm a nurse.", "minh")
L.say("t2", "I work at a hotel.", "minh")
L.say("t3", "She's from Mexico.", "lan")
L.say("t4", "My son is six.", "lan")
PICK = "Nghe một câu rồi chọn từ được đọc mạnh nhất."
L.part("luyen", "Luyện", [
    text("Tìm từ mạnh", "Bạn nghe từng câu và chọn từ được đọc mạnh và dài nhất. Sau đó là vài câu hỏi về quy tắc."),
    choose(PICK, ["I'm", "a", "nurse"], 2, audio="t1", row=True, explain="nurse là từ mang ý chính.", review=["w11-l2/rhythm"]),
    choose(PICK, ["I'm", "from", "Vietnam"], 2, audio="s2", row=True, explain="Vietnam là từ mang ý chính.", review=["w11-l2/rhythm"]),
    choose("Nghe một câu rồi chọn hai từ được đọc mạnh.", ["I, at", "work, hotel", "at, a"], 1, audio="t2", row=True, explain="work và hotel mang ý. I, at, a đều nhẹ.", review=["w11-l2/rhythm"]),
    choose("Nghe một câu rồi chọn hai từ được đọc mạnh.", ["My, is", "son, six", "My, son"], 1, audio="t4", row=True, explain="son và six mang ý.", review=["w11-l2/rhythm"]),
    choose("Trong câu này, từ nào đọc nhẹ?", ["live", "in", "Houston"], 1, tag="I live in Houston.", row=True, explain="in là từ nối, đọc nhẹ và nhanh.", review=["w11-l2/weak"]),
    choose("Trong câu này, từ nào đọc nhẹ?", ["husband", "is", "driver"], 1, tag="My husband is a driver.", row=True, explain="is là từ nối. Từ a trong câu cũng nhẹ.", review=["w11-l2/weak"]),
    choose("Loại từ nào thường được đọc mạnh?", ["a, the, at, in", "Tên nghề, tên nơi, con số", "I'm, is, are"], 1, explain="Từ mang ý thì mạnh.", review=["w11-l2/rhythm"]),
    choose("Để làm một từ mạnh lên, bạn làm gì là chính?", ["Kéo dài nguyên âm của nó", "Nói thật to", "Ngừng trước nó"], 0, explain="Dài hơn và cao hơn một chút là đủ.", review=["w11-l2/rhythm"]),
    choose("Trong từ restaurant, âm tiết nào mạnh?", ["RES", "tau", "rant"], 0, row=True, explain="RES-tau-rant: trọng âm ở âm tiết đầu.", review=["w11-l3/restaurant"]),
    choose("Nghe một câu rồi chọn câu bạn vừa nghe.", ["She's from Mexico.", "She's in Mexico."], 0, audio="t3", row=True, explain="She's from Mexico. Từ from rất nhẹ, nghe như frm.", review=["w11-l2/weak"]),
])

L.part("noi", "Nói", [
    text(None, "Mỗi câu bạn vỗ tay vào từ mạnh trong lúc đọc, thu âm lại, rồi nghe bản thu. Chữ in hoa là chỗ mạnh."),
    speak("a", "Đọc câu này với một nhịp mạnh.", "s1", "I'm a COOK.", focus="Nghe xem I'm a có lướt nhanh, còn cook có dài không.", check=False),
    speak("b", "Đọc câu này với hai nhịp mạnh.", "s3", "I LIVE in HOUSton.", focus="Nghe xem in có nhẹ hơn hẳn live và Houston không.", check=False),
    speak("c", "Đọc câu này với hai nhịp mạnh.", "s4", "I WORK at a REStaurant.", focus="Nghe xem at a có dính vào nhau thành một tiếng nhẹ không.", check=False),
    speak("d", "Nói một câu thật về mình, và nhấn vào từ mang ý chính.", "s1", "I'm [a / an] [NGHỀ CỦA BẠN].", focus="Nghe xem người nghe có nhận ra ngay từ chính của bạn không.", check=False),
])

L.part("viet", "Viết", [
    text(None, "Bạn nghe cả câu và gõ lại đủ mọi từ, kể cả những từ nhẹ. Đây là bài tập bắt từ nhẹ bằng tai."),
    dictation("t2", "I work at a hotel.", review=["w11-l2/weak"]),
    dictation("s6", "My husband is a driver.", review=["w11-l2/weak"]),
    dictation("t3", "She's from Mexico.", review=["w11-l2/weak"]),
])

for id, en, vi, a in [
    ("rhythm", "I WORK at a REStaurant.", "Từ mang ý thì mạnh và dài. Từ nối thì nhẹ và nhanh.", "s4"),
    ("weak", "a · at · in · from · is", "Những từ nối: đọc nhẹ, nguyên âm thu lại.", "s3"),
    ("im-a-cook", "I'm a COOK.", "Tôi là đầu bếp. Một nhịp mạnh, ở cook.", "s1"),
]:
    L.card(id, en, vi, a)
L.save()
