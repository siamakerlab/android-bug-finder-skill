# Permissions, Notifications, And Background Work Bugs

Use this reference for runtime permission bugs, notification permission/channel failures, foreground services, WorkManager, AlarmManager, exact alarms, boot receivers, background execution limits, process death, and app standby issues.

## Common Root Causes

- Permission is declared in the manifest but never requested at runtime.
- Runtime permission result is handled after the screen or lifecycle owner changed.
- Android 13+ notification permission is missing or denied but the app assumes notifications work.
- Notification channel is not created before posting.
- PendingIntent mutability flags are missing or wrong.
- Foreground service type/permission does not match the actual work.
- Background service starts from a restricted state.
- WorkManager constraints prevent work from running, but UI reports it as scheduled.
- One-time work is enqueued repeatedly instead of being unique.
- Periodic work is expected to run immediately or exactly.
- Exact alarm permission or policy is ignored.
- Boot receiver does not reschedule durable work after reboot.
- Process death clears in-memory scheduling state.

## Fix Rules

- Treat manifest permission, runtime request, rationale, denial, and settings recovery as one workflow.
- Check API-level branches for permissions and notification behavior.
- Create notification channels before posting notifications.
- Use explicit `PendingIntent` mutability flags.
- Use WorkManager for deferrable durable work; use foreground service only for user-visible active work.
- Use unique work names when duplicate scheduling would be harmful.
- Persist scheduling intent if work must survive process death or reboot.
- Do not promise exact timing for WorkManager.

## Verification Matrix

- Permission already granted.
- Permission denied once.
- Permission denied permanently.
- Notification permission denied.
- App process killed and relaunched.
- Reboot path, if boot receiver or durable scheduling is involved.
- Battery saver or constrained network, if constraints matter.

Device/emulator verification requires explicit user approval.
