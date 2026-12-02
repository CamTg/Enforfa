-- Bảng lưu tiến trình của người học Enforfa.
-- Chạy toàn bộ tệp này một lần trong SQL Editor của dự án Supabase.
-- Chạy lại lần nữa cũng không hỏng gì.

create table if not exists public.records (
  user_id    uuid        not null default auth.uid() references auth.users (id) on delete cascade,
  collection text        not null check (char_length(collection) between 1 and 40),
  id         text        not null check (char_length(id) between 1 and 200),
  data       jsonb       not null default '{}'::jsonb check (pg_column_size(data) <= 65536),
  updated_at bigint      not null default 0,          -- giờ trên máy người học, tính bằng mili giây
  deleted    boolean     not null default false,
  server_at  timestamptz not null default now(),      -- giờ máy chủ nhận bản ghi
  primary key (user_id, collection, id)
);

create index if not exists records_user_server_at on public.records (user_id, server_at);

-- Mỗi lần ghi, máy chủ tự đóng dấu giờ nhận. Bản gửi lên cũ hơn bản đang có
-- thì bị bỏ qua, để một máy lâu ngày không mở không ghi đè tiến trình mới.
create or replace function public.records_stamp()
returns trigger
language plpgsql
as $$
begin
  if tg_op = 'UPDATE' and new.updated_at < old.updated_at then
    return null;
  end if;
  new.server_at := now();
  return new;
end;
$$;

drop trigger if exists records_stamp on public.records;
create trigger records_stamp
  before insert or update on public.records
  for each row execute function public.records_stamp();

-- Bảo mật theo dòng: mỗi người chỉ đọc và ghi được dòng của chính mình.
alter table public.records enable row level security;

drop policy if exists "records: đọc dòng của mình" on public.records;
create policy "records: đọc dòng của mình" on public.records
  for select to authenticated
  using ((select auth.uid()) = user_id);

drop policy if exists "records: thêm dòng của mình" on public.records;
create policy "records: thêm dòng của mình" on public.records
  for insert to authenticated
  with check ((select auth.uid()) = user_id);

drop policy if exists "records: sửa dòng của mình" on public.records;
create policy "records: sửa dòng của mình" on public.records
  for update to authenticated
  using ((select auth.uid()) = user_id)
  with check ((select auth.uid()) = user_id);

-- Người chưa đăng nhập không có quyền gì trên bảng. Người đã đăng nhập không
-- có quyền xóa dòng: app đánh dấu deleted để máy khác cũng biết mà xóa.
revoke all on public.records from anon, authenticated;
grant select, insert, update on public.records to authenticated;

-- Một hàm nhỏ cho lịch gọi tự động (.github/workflows/giu-supabase-thuc.yml):
-- mỗi lần gọi là một truy vấn thật vào cơ sở dữ liệu, không lộ dữ liệu nào.
create or replace function public.ping()
returns timestamptz
language sql
stable
as $$ select now() $$;

revoke all on function public.ping() from public;
grant execute on function public.ping() to anon, authenticated;
