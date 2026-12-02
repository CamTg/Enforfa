# Enforfa

Enforfa là app tự học tiếng Anh miễn phí, phi lợi nhuận, dành cho người lớn nói tiếng Việt. Mỗi ngày một bài, giảng bằng tiếng Việt, xoay quanh những việc người học sẽ gặp trong thực tế, và luyện có chủ đích những chỗ người Việt hay vướng: âm cuối, trọng âm, nguyên âm dài và ngắn, các âm tiếng Việt không có.

## Mỗi bài gồm gì

Một bài chia năm phần, người học dừng được sau bất kỳ bước nào và hôm sau học tiếp.

| Phần | Người học làm gì |
| --- | --- |
| Nghe | Nghe một đoạn hội thoại ba lượt: có nghĩa từng cụm, có bản dịch cả câu, rồi chỉ còn tiếng |
| Học | Đọc lời giảng bằng tiếng Việt; mọi cụm tiếng Anh đều bấm vào nghe được |
| Luyện | Nghe rồi chọn câu đáp, xếp chữ thành câu, phân biệt hai cách nói |
| Nói | Thu âm giọng mình, nghe lại cạnh câu mẫu, tự đánh giá |
| Viết | Nghe một câu rồi gõ lại, tự gõ câu của mình; app chỉ ra chữ nào sai |

Học xong một bài, thẻ từ của bài vào kho ôn: ôn được ngay, rồi gặp lại theo lịch cách quãng. Cuối bài có một việc nhỏ để thử ngoài đời; người học làm rồi thì đóng một con dấu, hiện trên bản đồ lộ trình.

## Chạy thử trên máy

App là trang tĩnh, không cần cài đặt hay biên dịch. Chạy một máy chủ tĩnh bất kỳ ở thư mục gốc:

```sh
python3 -m http.server 8000
```

rồi mở http://localhost:8000. Muốn thử thu âm trên điện thoại thì trang phải chạy qua HTTPS (GitHub Pages đã có sẵn).

## Cấu trúc

```
index.html          trang duy nhất của app
css/app.css         giao diện
js/main.js          trang chính, ôn từ, chuyển trang
js/lesson.js        trình chạy một bài học
js/store.js         dữ liệu của người học: lưu trên máy trước, đồng bộ sau
js/srs.js           lịch ôn thẻ từ
js/fun.js           tiếng báo, giấy màu, chuỗi ngày học, con dấu
js/map.js           bản đồ lộ trình
js/recorder.js      thu âm, lưu bản thu ngay trên máy
js/audio.js         phát âm thanh mẫu
content/course.json danh sách tuần và bài
content/w1/l1.json  nội dung một bài (mỗi tuần có bảy bài, l1 đến l7)
audio/<id bài>/     âm thanh mẫu đã tạo sẵn
tools/build_audio.py tạo âm thanh từ nội dung bài
tools/check_audio.py cho máy nhận dạng nghe lại các tệp âm thanh
soan/               nguồn soạn bài: từ tuần 2, mỗi bài là một tệp Python dựng ra tệp JSON
```

## Thêm hoặc sửa một bài

Tuần 1 được sửa thẳng trong `content/w1/*.json`. Từ tuần 2, nguồn của mỗi bài là `soan/<tuần>/l<n>.py`; sửa ở đó rồi tạo lại tệp JSON:

```sh
python soan/soan.py w2
```

Trong `soan/` còn có `common.py` (khung soạn và các kiểu bước), `ipa.json` (phiên âm các từ đứng riêng), `giong.json` (giọng đọc đã chọn cho từng từ, do `chon_giong.py` tạo) và `ten.json` (phiên âm những câu có tên riêng). Soạn một tuần mới thì chép thư mục `soan/w2` làm mẫu.

Từ tuần 3 có thêm `so.py` (số đếm và cách đọc giá tiền bằng chữ) và mấy kiểu trình bày cho bài về tiền. Trong chữ của bài, `[[$12.50]]` vẽ một nhãn giá (dấu `|` xuống dòng trong nhãn) và `[chữ](https://…)` tạo một liên kết mở trang ngoài. Bước `choose` nhận `tag` (một nhãn giá lớn dưới câu hỏi), `tags` (mỗi lựa chọn là một nhãn giá) và `at` (vị trí của đáp án đúng). Bước `speak` cũng nhận `tag`. Hàm `number` tạo bước nghe rồi gõ lại một số tiền bằng chữ số. Chạy `chon_giong.py` sau khi thêm từ đứng riêng mới, rồi chạy lại `soan.py`.

Từ tuần 4, `common.py` có thêm mấy thứ sau.

- Các kiểu câu gõ số: `number` (số, giá tiền, số điện thoại), `clock` (giờ, gõ 7:30 hay 730 đều được) và `datenum` (ngày kiểu Mỹ, tháng trước ngày sau).
- `L.seq` đọc rời một dãy từ cho câu mẫu của bài phát âm, và `L.pair` nhận thêm `voice` để cả hai từ của một cặp do cùng một giọng đọc.
- Ba quy tắc sửa lỗi của giọng máy, áp dụng khi lưu bài: số có đuôi teen được ghi phiên âm có trọng âm ở teen (`teen=True`, lưu trong `teen.json`); câu kể của giọng `af_jessica` đọc theo phiên âm không có dấu câu cuối để khỏi thừa âm /s/ (`staff.json`); và Excuse me luôn đọc với /z/.
- Người nói `anna` (giọng `af_sarah`), dùng cho các đoạn làm quen ở tuần 11 và 12.
- Kiểu bước `result`, dùng ở hai bài kiểm tra của tuần 12. Bước này đếm những câu `choose`, `order`, `cloze` và câu gõ đứng trước nó mà người học làm đúng ngay lần đầu, hiện tổng và số câu đúng của từng phần, rồi hiện lời khuyên theo `bands` (danh sách `{min, body}`, lấy mục đầu tiên có tỉ lệ đúng từ `min` trở lên).

`ONLY_NEW=1 python soan/chon_giong.py --model …` chỉ chọn giọng cho những từ chưa có trong `giong.json`, để giọng của các bài đã phát hành không đổi.

Một điều cần biết khi soạn bài phát âm: giọng `af_bella` đọc các từ có /ɛ/ như bed, men, pen gần với /æ/. Với những cặp từ như bad và bed, bài dùng `voice="af_sarah"`; riêng sad và said dùng `af_heart`.

Các bước dưới đây áp dụng cho cả hai cách.

1. Viết hoặc sửa tệp `content/<tuần>/<bài>.json`, theo mẫu `content/w1/l1.json`. Trong lời giảng, `{{mã}}` sẽ thành một cụm tiếng Anh bấm nghe được, với `mã` là một mục trong phần `audio` của bài.
2. Khai báo bài trong `content/course.json` (thêm trường `file`).
3. Tạo âm thanh:

   ```sh
   pip install -r tools/requirements.txt
   python tools/build_audio.py --models /đường/dẫn/thư-mục-model
   ```

   Thư mục model cần `kokoro-v1.0.onnx` và `voices-v1.0.bin`, tải từ [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases). Công cụ cũng cần `ffmpeg` có bộ lọc `rubberband` (bản ffmpeg đầy đủ trên hầu hết hệ điều hành đều có).

4. Kiểm âm thanh. Giọng máy có lúc đọc sai từ đứng riêng, nên sau khi tạo, cho máy nhận dạng nghe lại:

   ```sh
   pip install sherpa-onnx
   python tools/check_audio.py --model /đường/dẫn/sherpa-onnx-whisper-small.en content/w2/l2.json
   ```

   Dòng mở bằng `!!` là tệp máy nghe ra khác câu trong bài. Đó là danh sách tệp cần người nghe lại; với tệp hỏng thật, đổi `voice` của từ ấy (giọng `af_bella` đọc từ đứng riêng rõ nhất) hoặc thêm `"cut": true`.

Các kiểu bước dùng được trong một bài: `text`, `listen` (lượt 1, 2, 3; `layout` là `grid` hay `pairs`), `choose` (`audio` có thể là danh sách để nghe nối nhau; `layout: "row"` cho lựa chọn ngắn), `order`, `speak` (`ask` là câu hỏi phát trước câu mẫu), `write` (`mode` là `dictation`, `intro`, `letters` hay `field`), `cloze`, `checklist`, `goal`, `compare`, `quick`. Bước `quick` (Đáp nhanh) có `context`, `seconds` và danh sách `items`, mỗi mục gồm `ask` (mã âm thanh câu hỏi), `model` (mã âm thanh câu trả lời mẫu) và `say` (chữ của câu trả lời); app phát các câu hỏi theo thứ tự ngẫu nhiên, đếm giờ và thu âm câu trả lời, rồi cho người học tự so với câu mẫu. Bước `choose` hay `write` có `"vary": true` thì mỗi lần mở, app phát ngẫu nhiên một trong các bản đọc của cùng một từ (mã `bed`, `bed__2`, `bed__3`… trong phần `audio`), để người học quen nhiều giọng. Bước `speak` có `focus` thì app hiện điều cần chú ý khi nghe lại bản thu; nút Cho máy nghe thử chỉ hiện ở câu từ ba chữ trở lên. Bước nào có `review` (danh sách mã thẻ) thì khi người học làm sai, các thẻ ấy lên đầu lịch ôn.

Với từ dùng để dạy phát âm, luôn ghi thêm trường `ipa` trong phần `audio`. Chuỗi đánh vần hay số điện thoại dùng trường `spell` (danh sách phiên âm từng phần) để mỗi phần được đọc riêng, cách nhau rõ ràng. Bộ đoán phiên âm tự động có lúc đọc sai, ví dụ đọc "live" thành /laɪv/.

## Dữ liệu và quyền riêng tư

Tiến độ, thẻ từ và ghi chú lưu trong trình duyệt của người học. Bản thu âm cũng chỉ nằm trên máy người học và không được gửi đi đâu. Mọi việc đọc và ghi dữ liệu đi qua `js/store.js`.

## Tài khoản và lưu tiến trình online

App có thể nối với một dự án Supabase để người học đăng nhập bằng email và mật khẩu, và giữ tiến trình trên tài khoản. Phần này tắt khi `js/config.js` còn trống. Cách bật từng bước nằm ở [supabase/HUONG-DAN.md](supabase/HUONG-DAN.md).

- `js/account.js` lo đăng nhập và đồng bộ. App vẫn ghi vào máy trước; khi có mạng và đã đăng nhập, app tải bản ghi mới về gộp rồi gửi phần còn chờ lên. Mô-đun gọi thẳng Auth và Data API của Supabase bằng `fetch`, không dùng thư viện ngoài.
- `supabase/schema.sql` tạo bảng `records` và quy tắc bảo mật theo dòng.
- `.github/workflows/giu-supabase-thuc.yml` gọi dự án mỗi ngày để gói miễn phí không tạm dừng dự án.

## Giấy phép

- Mã nguồn: MIT (xem `LICENSE`).
- Nội dung bài học trong `content/` và âm thanh trong `audio/`: CC BY 4.0 (xem `CONTENT_LICENSE.md`).
- Nguồn tham khảo và công cụ bên thứ ba: xem `CREDITS.md`.
