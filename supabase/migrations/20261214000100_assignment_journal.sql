-- Short learning handoffs only. Assignment evidence is independent of course credit.
create table public.assignment_journal (
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  assignment_id text not null check (assignment_id ~ '^[a-z0-9-]{1,64}$'),
  version integer not null check (version > 0),
  revision integer not null check (revision > 0),
  source text not null check (source in ('mcp','recap')),
  entries jsonb not null check (jsonb_typeof(entries) = 'array'
    and jsonb_array_length(entries) between 1 and 5
    and octet_length(entries::text) <= 65536),
  created_at timestamptz not null default clock_timestamp(),
  primary key (user_id,assignment_id,revision)
);
alter table public.assignment_journal enable row level security;
revoke all on public.assignment_journal from public, anon, authenticated;
grant select on public.assignment_journal to authenticated;
grant insert (assignment_id,version,revision,source,entries) on public.assignment_journal to authenticated;
create policy own_assignment_notes on public.assignment_journal for select to authenticated
  using (user_id = (select auth.uid()));
create policy add_own_assignment_notes on public.assignment_journal for insert to authenticated
  with check (user_id = (select auth.uid()));

alter publication supabase_realtime add table public.assignment_journal;
