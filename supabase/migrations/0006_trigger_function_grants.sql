-- Close the RPC endpoints of the trigger-only functions.
--
-- count_appraisal, handle_new_user and rls_auto_enable are SECURITY
-- DEFINER functions that only ever run as triggers:
--   count_appraisal  -> BEFORE INSERT on public.saved_estimates (0003)
--   handle_new_user  -> AFTER INSERT on auth.users (0003)
--   rls_auto_enable  -> event trigger ensure_rls on ddl_command_end
--                       (created by the Supabase dashboard, not by a
--                       migration in this repository)
-- Postgres checks EXECUTE when a trigger is created, not each time it
-- fires, so clients never need the privilege. Leaving it granted exposed
-- the three functions as /rest/v1/rpc endpoints to anonymous and
-- signed-in users (Supabase security advisor lints 0028 and 0029); with
-- count_appraisal that could inflate the usage counters.
--
-- Applied to the production project on 2026-12-22. Checked afterwards: a
-- signed-in user can still save an estimate and the counter still goes
-- up, a new table still gets RLS, and direct calls from anon or
-- authenticated get "permission denied".
--
-- Apply in the Supabase dashboard: SQL Editor > New query > paste > Run.

revoke execute on function public.count_appraisal() from public, anon, authenticated;
revoke execute on function public.handle_new_user() from public, anon, authenticated;
revoke execute on function public.rls_auto_enable() from public, anon, authenticated;
