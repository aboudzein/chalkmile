-- The immutable attempt log and its current projection are private to one auth user.
create table public.study_events (
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  event_id uuid not null,
  course_id text not null check (length(course_id) between 1 and 96),
  lesson_id text not null check (length(lesson_id) between 1 and 96),
  course_version text not null check(length(course_version) between 1 and 64),
  outcome text not null check (outcome in ('started','guided','incorrect','independent','self_checked','reopen','summary')),
  source text not null check (source in ('web','mcp')),
  note text not null default '' check(length(note)<=1200),
  created_at timestamptz not null default clock_timestamp(),
  primary key(user_id,event_id)
);
create index study_history on public.study_events(user_id,course_id,created_at desc);
create table public.study_progress (
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  course_id text not null,
  lesson_id text not null,
  attempts integer not null default 0,
  streak integer not null default 0,
  status text not null default 'learning' check(status in ('learning','practicing','completed','self_checked')),
  last_note text not null default '',
  updated_at timestamptz not null default clock_timestamp(),
  primary key(user_id,course_id,lesson_id)
);
alter table public.study_events enable row level security;
alter table public.study_progress enable row level security;
revoke all on public.study_events, public.study_progress from anon, authenticated, public;
grant select on public.study_events, public.study_progress to authenticated;
create policy own_history on public.study_events for select to authenticated using (user_id=(select auth.uid()));
create policy own_progress on public.study_progress for select to authenticated using (user_id=(select auth.uid()));

-- One transaction per attempt. A client retry with the same ID cannot earn credit twice.
create function public.record_study(p_event uuid,p_course text,p_lesson text,p_version text,p_outcome text,p_source text,p_note text default '')
returns public.study_progress language plpgsql security definer set search_path = ''
as $$
declare
  learner uuid := auth.uid();
  result public.study_progress;
begin
  if learner is null then raise exception 'Sign in first'; end if;
  insert into public.study_events(user_id,event_id,course_id,lesson_id,course_version,outcome,source,note)
    values(learner,p_event,p_course,p_lesson,p_version,p_outcome,p_source,p_note)
    on conflict (user_id,event_id) do nothing;
  if not found then
    if not exists (select from public.study_events where user_id=learner and event_id=p_event and
      (course_id,lesson_id,course_version,outcome,source,note)=(p_course,p_lesson,p_version,p_outcome,p_source,p_note))
    then raise exception 'Event ID already used for a different attempt'; end if;
    select * into result from public.study_progress where user_id=learner and course_id=p_course and lesson_id=p_lesson;
    return result;
  end if;
  insert into public.study_progress(user_id,course_id,lesson_id) values(learner,p_course,p_lesson) on conflict do nothing;
  update public.study_progress set
    attempts=attempts+case when p_outcome in ('guided','incorrect','independent') then 1 else 0 end,
    streak=case when p_outcome='independent' then streak+1 when p_outcome in ('incorrect','guided','reopen') then 0 else streak end,
    status=case
      when p_outcome='reopen' then 'learning'
      when status='completed' then status
      when p_outcome='self_checked' then 'self_checked'
      when p_outcome='independent' and streak>=1 then 'completed'
      when p_outcome in ('independent','guided','incorrect') then 'practicing'
      else status end,
    last_note=case when p_note<>'' then p_note else last_note end,
    updated_at=clock_timestamp()
  where user_id=learner and course_id=p_course and lesson_id=p_lesson
  returning * into result;
  return result;
end $$;
revoke all on function public.record_study(uuid,text,text,text,text,text,text) from public,anon;
grant execute on function public.record_study(uuid,text,text,text,text,text,text) to authenticated;
alter publication supabase_realtime add table public.study_progress;
