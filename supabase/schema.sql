-- Run once in the Supabase SQL editor of your own project.
-- Only teddygirma20@gmail.com can change content; change it here if you sign in with another address.
create table if not exists public.content (
  id text not null,
  collection text not null check (collection in ('projects','roles','skills','principles','extras')),
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (collection, id)
);
-- Safe to re-run: widens the allowed collections on a table made by an earlier version.
alter table public.content drop constraint if exists content_collection_check;
alter table public.content add constraint content_collection_check
  check (collection in ('projects','roles','skills','principles','extras'));
alter table public.content enable row level security;

drop policy if exists "anyone can read" on public.content;
create policy "anyone can read" on public.content for select using (true);

drop policy if exists "owner can write" on public.content;
create policy "owner can write" on public.content for all
  using ((auth.jwt() ->> 'email') = 'teddygirma20@gmail.com')
  with check ((auth.jwt() ->> 'email') = 'teddygirma20@gmail.com');
