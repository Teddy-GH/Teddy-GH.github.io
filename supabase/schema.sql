-- Run once in the Supabase SQL editor of your own project.
-- Replace YOUR_EMAIL@example.com with the address you sign in with. Only that address can change content.
create table if not exists public.content (
  id text not null,
  collection text not null check (collection in ('projects','roles','skills','principles')),
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (collection, id)
);
alter table public.content enable row level security;

drop policy if exists "anyone can read" on public.content;
create policy "anyone can read" on public.content for select using (true);

drop policy if exists "owner can write" on public.content;
create policy "owner can write" on public.content for all
  using ((auth.jwt() ->> 'email') = 'YOUR_EMAIL@example.com')
  with check ((auth.jwt() ->> 'email') = 'YOUR_EMAIL@example.com');
