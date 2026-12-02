// Nối app với một dự án Supabase để người học đăng nhập và giữ tiến trình
// trên tài khoản. Để trống cả hai dòng thì app chạy như trước: không có tài
// khoản, mọi thứ lưu trên máy.
//
// Địa chỉ dự án lấy ở nút Connect của trang quản trị Supabase; khóa lấy ở
// Settings, API Keys.
// Khóa ở đây là khóa công khai (publishable hoặc anon). Khóa này được phép
// nằm trong mã nguồn vì quyền đọc ghi do quy tắc trong supabase/schema.sql
// quyết định. Không bao giờ dán khóa secret hay service_role vào đây.
// Cách làm từng bước: xem supabase/HUONG-DAN.md.

export const SUPABASE_URL = "";
export const SUPABASE_KEY = "";
