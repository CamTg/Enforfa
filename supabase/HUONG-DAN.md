# Bật tài khoản và lưu tiến trình bằng Supabase

Tài liệu này dành cho người quản trị Enforfa. Làm xong các bước dưới đây, người học tạo được tài khoản bằng email và mật khẩu, và tiến trình của họ được giữ trên tài khoản. Khi chưa làm, app vẫn chạy như trước và lưu mọi thứ trên máy người học.

Các nhãn [Đã kiểm], [Suy luận], [Chưa kiểm] cho biết mỗi nhận định đứng ở đâu. Tên các mục trong trang quản trị Supabase có thể đổi theo thời gian; nếu không thấy đúng tên, tìm mục có nghĩa tương đương.

## Gói miễn phí cho phép gì

[Đã kiểm, trang giá của Supabase, tháng 12 năm 2026] Gói Free cho 50.000 người dùng hoạt động mỗi tháng, 500 MB cơ sở dữ liệu cho mỗi dự án, 5 GB lưu lượng, và tối đa hai dự án đang chạy. Với dưới 100 người học, mỗi người vài trăm dòng dữ liệu nhỏ, mức dùng thấp hơn các hạn mức này rất xa.

[Đã kiểm, tài liệu Project Pausing] Dự án gói Free bị tạm dừng khi ít hoạt động trong 7 ngày. Dự án đã tạm dừng khôi phục được trong vòng một năm bằng một nút bấm ở trang quản trị, và dữ liệu vẫn còn. Mục cuối của tài liệu này nói cách tránh bị tạm dừng.

[Đã kiểm, tài liệu Auth SMTP] Dịch vụ gửi thư có sẵn của Supabase chỉ gửi tới địa chỉ của thành viên nhóm quản trị dự án, tối đa 2 thư mỗi giờ. Vì vậy Enforfa dùng email và mật khẩu, không gửi thư xác nhận và không gửi đường dẫn đăng nhập.

## Bước 1: Tạo dự án

1. Mở https://supabase.com, tạo tài khoản rồi bấm New project.
2. Đặt tên dự án, ví dụ `enforfa`. Đặt một mật khẩu cơ sở dữ liệu mạnh và cất vào nơi an toàn; app không dùng mật khẩu này.
3. Chọn vùng máy chủ gần người học nhất. Nếu người học ở Mỹ, chọn một vùng ở Mỹ.
4. Chờ dự án khởi tạo xong, thường mất một hai phút.

## Bước 2: Tạo bảng và quy tắc bảo mật

1. Trong trang quản trị, mở SQL Editor.
2. Mở tệp `supabase/schema.sql` trong kho mã này, chép toàn bộ nội dung, dán vào ô soạn và bấm Run.
3. Kết quả đúng là một thông báo thành công, không có dòng lỗi màu đỏ. Sau đó bảng `records` xuất hiện trong Table Editor.

Tệp này tạo bảng `records`, bật bảo mật theo dòng để mỗi người chỉ đọc và ghi được dữ liệu của chính mình, và tạo hàm `ping` cho lịch giữ dự án hoạt động. [Đã kiểm] Tôi đã chạy tệp này trên Postgres 16 cục bộ với hai người dùng thử: người này không đọc, không sửa, không ghi hộ được dòng của người kia; người chưa đăng nhập không đọc được bảng; bản gửi lên cũ hơn bản đang có thì bị bỏ qua. [Chưa kiểm] Tệp chưa được chạy trên một dự án Supabase thật.

## Bước 3: Tắt xác nhận email

1. Mở Authentication, rồi mục Sign In / Providers (có bản gọi là Providers).
2. Bấm vào Email.
3. Tắt Confirm email. Giữ Email provider ở trạng thái bật.
4. Đặt Minimum password length là 8 nếu có ô này, rồi bấm Save.

[Đã kiểm, tài liệu Password-based Auth] Trên dự án Supabase chạy trên mây, Confirm email bật sẵn. Nếu để bật, người học tạo tài khoản xong sẽ phải bấm đường dẫn trong một lá thư mà dịch vụ thư có sẵn không gửi tới họ, nên họ không đăng nhập được.

Hệ quả cần biết: app không kiểm được địa chỉ email có thật hay không. Ai gõ sai email khi tạo tài khoản thì vẫn đăng nhập được bằng đúng địa chỉ gõ sai ấy.

## Bước 4: Lấy địa chỉ dự án và khóa công khai

1. Bấm nút Connect ở đầu trang quản trị để thấy Project URL, có dạng `https://abcdefgh.supabase.co`.
2. Mở Settings, API Keys, chép Publishable key, có dạng `sb_publishable_…`. Nếu dự án chỉ có khóa kiểu cũ thì chép khóa `anon`.
3. Mở tệp `js/config.js` trong kho mã và điền hai giá trị:

   ```js
   export const SUPABASE_URL = "https://abcdefgh.supabase.co";
   export const SUPABASE_KEY = "sb_publishable_…";
   ```

4. Lưu và đẩy thay đổi lên nhánh `main`. Có thể sửa thẳng trên GitHub bằng nút bút chì ở tệp ấy.

Khóa publishable và khóa anon là khóa công khai, được phép nằm trong mã nguồn; quyền đọc ghi do các quy tắc ở bước 2 quyết định. Khóa `secret` và `service_role` thì bỏ qua mọi quy tắc ấy, nên không bao giờ dán vào kho mã, vào app hay gửi cho ai.

## Bước 5: Thử

1. Mở app, vào trang Của bạn. Mục Tài khoản hiện ra khi `js/config.js` đã có hai giá trị. Nếu chưa thấy, đóng hẳn app rồi mở lại để nhận bản mới.
2. Tạo một tài khoản thử, học vài bước của một bài, chờ khoảng mười giây.
3. Trong trang quản trị, mở Table Editor, bảng `records`: phải có các dòng `progress`, `settings`.
4. Mở app trên một máy khác hoặc một cửa sổ ẩn danh, đăng nhập bằng tài khoản ấy: tiến trình phải hiện lại.

## Việc quản trị thường gặp

Người học quên mật khẩu. App không tự đặt lại được vì không gửi thư. [Suy luận, chưa thử trên dự án thật] Cách làm là mở Authentication, Users, tìm người ấy theo email, rồi đặt mật khẩu mới cho họ nếu trang quản trị có mục này; nếu không có, xóa người dùng ấy để họ tạo lại tài khoản, và khi đó tiến trình trên tài khoản cũ mất theo. Người học đã đăng nhập thì tự đổi mật khẩu được ở trang Của bạn.

Xóa một tài khoản. Mở Authentication, Users, xóa người dùng. Mọi dòng của người ấy trong bảng `records` được xóa theo, vì bảng khai báo `on delete cascade`.

Ngừng nhận tài khoản mới. [Chưa kiểm tên mục] Mở Authentication, Sign In / Providers, tắt mục cho phép người mới đăng ký (Allow new users to sign up). Người đã có tài khoản vẫn đăng nhập được.

Xem tiến trình của người học. Bảng `records` có một dòng cho mỗi mục: `collection` là loại (progress, cards, notes, goals, test…), `id` là mã bài hay mã thẻ, `data` là nội dung. Người quản trị đọc được mọi dòng trong trang quản trị, nên trang Về Enforfa trong app đã nói rõ điều này với người học.

## App gửi gì lên tài khoản

Tiến độ từng bài, thẻ từ và lịch ôn, ghi chú, mục tiêu tuần, các ô tự đánh giá, kết quả bài kiểm tra, con dấu và ngày có học được gửi lên. Bản thu giọng và số liệu học thử (thời gian ở mỗi bước) chỉ nằm trên máy.

Khi một người đăng nhập lần đầu trên máy đã có tiến trình, tiến trình ấy được đưa lên tài khoản của họ. Khi đăng xuất, tiến trình trên máy được xóa sau khi đã gửi hết lên tài khoản, để người dùng chung máy không thấy dữ liệu của nhau.

Hai máy cùng sửa một mục thì bản sửa sau cùng thắng. Riêng tiến độ bài học lấy chỗ học xa nhất.

## Giữ dự án không bị tạm dừng

Tệp `.github/workflows/giu-supabase-thuc.yml` gọi hàm `ping` của dự án mỗi ngày một lần. Lịch tự đọc địa chỉ và khóa từ `js/config.js`, nên sau bước 4 không phải cài gì thêm. Có thể chạy thử ngay: mở tab Actions của kho mã, chọn "Giữ Supabase hoạt động", bấm Run workflow.

[Suy luận] Tài liệu của Supabase nói vài yêu cầu tới cơ sở dữ liệu mỗi ngày thường là đủ để dự án không bị coi là ít hoạt động, và không công bố ngưỡng chính xác. Một lần gọi mỗi ngày cộng với hoạt động của người học nhiều khả năng đủ, nhưng tôi không bảo đảm được. Nếu vẫn nhận email báo sắp tạm dừng, tăng lịch lên vài lần mỗi ngày bằng cách sửa dòng `cron`.

[Chưa kiểm lại trong đợt này, theo hiểu biết sẵn có của tôi về GitHub Actions] GitHub tắt các lịch chạy của một kho công khai không có hoạt động nào trong 60 ngày và gửi email báo trước. Khi nhận email ấy, vào tab Actions bấm Enable workflow.

Nếu dự án đã bị tạm dừng, vào trang quản trị Supabase và bấm Restore project. Trong lúc dự án dừng, app vẫn chạy và lưu trên máy người học; khi dự án chạy lại, app tự gửi phần còn chờ.
