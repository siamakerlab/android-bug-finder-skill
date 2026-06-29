# Server Injection

Use this reference when injecting `android-bug-finder` into Claude, Codex, or another model through an operating server.

## Loading Strategy

Always inject a compact core:

- `instructions.md`

Conditionally inject detailed references:

- Build, Gradle sync, dependency, plugin, version catalog, KSP/KAPT, duplicate class, or deprecation build task: `references/build-and-dependency.md`, `rules/build.yaml`
- Room, migration, schema, DAO, destructive migration, data safety task: `references/room-database.md`, `rules/room.yaml`
- R8, ProGuard, minify, release-only crash, reflection, serialization task: `references/r8-proguard.md`, `rules/r8.yaml`
- Hilt, Koin, Dagger, DI scope, generated component task: `references/di-lifecycle.md`, `rules/di.yaml`
- Coroutine, Flow, Compose state, double action, stale state, race task: `references/coroutines-state-race.md`, `rules/state.yaml`
- Crash investigation task: `references/crash-risk-patterns.md`, `references/testing-debugging.md`
- Memory leak, lifecycle cleanup, Context leak, WebView, MapView, AdView task: `references/memory-leaks.md`, `rules/lifecycle.yaml`
- Navigation, back, predictive back, gesture conflict task: `references/navigation-gesture.md`
- Retrofit, OkHttp, JSON, auth, offline, timeout, retry task: `references/network-serialization.md`
- Permission, notification, foreground service, WorkManager, AlarmManager, background execution task: `references/permissions-background.md`, `rules/platform.yaml`
- ANR, startup, main-thread I/O, jank, recomposition, image/list performance task: `references/performance-anr.md`, `rules/performance.yaml`
- AI-generated code, vibe-coding, repeated failed fix, hallucinated API/dependency, broad rewrite task: `references/community-vibe-bugs.md`, `rules/ai_assisted.yaml`
- End-to-end feature workflow task: `references/workflow-functional-check.md`, `assets/workflow-check-template.md`
- Broad bug audit: `assets/bug-audit-template.md`
- Multi-file or risky fix planning: `assets/fix-plan-template.md`

## Prompt Contract

The server should pass the model:

- User request.
- Available evidence: stacktrace, Gradle output, logcat, reproduction path, failing test, or affected files.
- Project file tree and relevant build files when available.
- The compact core instructions.
- Only relevant detailed references.

Avoid injecting every reference for every request. Bug diagnosis depends on fresh local evidence; large always-on prompts make the model more likely to reason from generic patterns instead of the current code.

## Runtime Notes

- For Codex, emphasize file inspection, exact command output, narrow edits, and verification.
- For Claude, emphasize diagnosis clarity, root-cause explanation, severity, and workflow trace.
- For both, require explicit mention of which checks were not run.
- Device/emulator/app launch/logcat/screenshot verification still requires explicit user approval.
