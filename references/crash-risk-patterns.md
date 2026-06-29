# Crash Risk Patterns

Use this reference for runtime crash review and crash-prone code.

## Crash Triage

- Read the top exception type and message.
- Find the first app frame.
- Determine whether the crash happens on app start, screen entry, user action, background callback, process restore, or release only.
- Identify the data and lifecycle state at the crash point.

## Frequent Android Crash Sources

- Null or late-init access before async data arrives.
- Index access after list mutation or empty state.
- Fragment view binding used after `onDestroyView`.
- Activity result or permission callback delivered after owner changed.
- Navigation called twice or after state is saved.
- SavedStateHandle missing required argument after process death.
- Parcelable/Serializable mismatch across app versions.
- Main-thread disk/network access causing strict mode or ANR risk.
- Broadcast receiver/service started with missing permission or wrong exported config.
- Notification pending intent mutability flags missing on newer Android.

## Fix Rules

- Replace unsafe assumptions with explicit loading/empty/error states.
- Do not silence crashes with broad try/catch unless a recoverable path is defined.
- Move lifecycle-sensitive calls to the correct owner.
- Guard navigation with current destination or one-shot event handling.
- Preserve process-death arguments and defaults.
- For platform API changes, branch by SDK level and use compatible APIs.
