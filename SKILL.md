---
name: android-bug-finder
description: Android bug diagnosis, crash analysis, build failure triage, dependency and Gradle conflict review, Room database and migration checks, R8/ProGuard release-only bug investigation, dependency injection failure analysis, deprecated API cleanup, memory leak risk review, gesture/navigation conflict detection, coroutine/state/action race analysis, permissions/background work/notification bug review, ANR and performance risk triage, AI/vibe-coding regression review, and end-to-end Android workflow verification. Use when Codex is asked to find, explain, prioritize, or fix Android app bugs in Kotlin, Java, Jetpack Compose, XML Views, Gradle, Room, Hilt, Koin, Dagger, Retrofit, WorkManager, navigation, lifecycle, release builds, permissions, notifications, background work, startup, ANR, AI-generated code, vibe-coded apps, or feature flows.
---

# Android Bug Finder

## Core Rule

Treat Android bug work as evidence-driven diagnosis. Do not guess from symptoms alone. Classify the failure, collect concrete evidence, trace the relevant workflow from user action to persistence/network/UI state, make the smallest safe fix, then add the verification that would have caught the bug.

Read `instructions.md` first. Then load only the references relevant to the failure class.

## Diagnosis Workflow

1. Classify the bug.
   - Build failure, dependency conflict, runtime crash, release-only crash, data corruption, UI workflow failure, race condition, memory leak, gesture/navigation conflict, permissions/background/notification failure, ANR/performance/jank, or deprecated API migration.
   - Identify variant: debug/release, minified/non-minified, flavor, emulator/device, OS/API level, orientation, locale, network state, and authentication state.

2. Collect evidence before editing.
   - Read the exact stacktrace, Gradle error, logcat excerpt, failing test, or user reproduction steps.
   - Inspect nearby code, build files, version catalog, generated-code plugins, app startup, navigation graph, ViewModel/action pipeline, repository, database, and UI state collector as needed.
   - If evidence is missing, state the weakest assumption and verify through code/static reasoning before changing behavior.

3. Trace the workflow.
   - Follow `user action -> UI event -> ViewModel/action -> use case/repository -> DB/network/cache -> state emission -> UI render -> navigation/result`.
   - For crashes, find the first app frame, not only the outer framework frame.
   - For state bugs, identify duplicate actions, stale state, cancellation, lifecycle collection, and recomposition/event replay points.

4. Fix narrowly.
   - Prefer local, causal fixes over broad rewrites.
   - Do not upgrade libraries blindly to hide dependency or API misuse.
   - Do not weaken R8, Room migration, or DI configuration without explaining the production impact.

5. Verify and prevent regression.
   - Run the smallest meaningful command first, then expand only when risk requires it.
   - Emulator/device execution, app launch, and screenshot/log capture require explicit user approval.
   - If approval is not available, report unverified runtime states honestly.
   - Add or recommend tests/checks for migrations, release minification, workflow actions, and lifecycle cleanup when risk is recurring.

## Reference Routing

- Build, Gradle, dependency conflicts, plugin mismatch, Kotlin/AGP/KSP/KAPT issues: read `references/build-and-dependency.md` and `rules/build.yaml`.
- Room database, schema, DAO, Flow, migration, destructive migration, data corruption: read `references/room-database.md` and `rules/room.yaml`.
- R8, ProGuard, minify, reflection, serialization, release-only crash: read `references/r8-proguard.md` and `rules/r8.yaml`.
- Hilt, Koin, Dagger, dependency injection, scope, generated component errors: read `references/di-lifecycle.md` and `rules/di.yaml`.
- Coroutine, Flow, StateFlow, Compose state, double click, stale lambda, race condition: read `references/coroutines-state-race.md` and `rules/state.yaml`.
- Crashes, lifecycle, permissions, process death, configuration change, null/index/state exceptions: read `references/crash-risk-patterns.md`.
- Memory leaks, Context leaks, listeners, WebView, AdView, MapView, coroutine scope leaks: read `references/memory-leaks.md` and `rules/lifecycle.yaml`.
- Gesture conflict, back handling, predictive back, nested scroll, pager, drawer, bottom sheet, navigation bugs: read `references/navigation-gesture.md`.
- Retrofit, OkHttp, JSON, offline, retry, timeout, auth, serialization bugs: read `references/network-serialization.md`.
- Runtime permission, notification permission/channel, foreground service, WorkManager, AlarmManager, background execution, app standby, exact alarm, boot receiver, or process restart bugs: read `references/permissions-background.md` and `rules/platform.yaml`.
- ANR, slow startup, main-thread I/O, jank, recomposition churn, bitmap/image memory, list performance, StrictMode, or baseline profile issues: read `references/performance-anr.md` and `rules/performance.yaml`.
- AI-generated or vibe-coded Android bugs, repeated failed fixes, hallucinated APIs/dependencies, broad rewrites, context drift, and "it says fixed but still broken" loops: read `references/community-vibe-bugs.md` and `rules/ai_assisted.yaml`.
- End-to-end feature flow checking or "walk through this app feature": read `references/workflow-functional-check.md` and use `assets/workflow-check-template.md`.
- Test/debug command selection, logcat, stacktrace triage, CI failures: read `references/testing-debugging.md`.
- Server, Claude, Codex, or prompt-injection loading strategy: read `references/server-injection.md` and `assets/injection-manifest.json`.

## Assets And Scripts

- `scripts/scan_android_bugs.py <project-root>`: summarize Android build files, dependencies, Room/DI/R8/lifecycle risk files, deprecated markers, and likely workflow entry points.
- `assets/bug-audit-template.md`: use for structured bug reports.
- `assets/workflow-check-template.md`: use when checking a feature from user action through final state.
- `assets/fix-plan-template.md`: use for multi-file or risky fixes.
- `assets/injection-manifest.json`: use as a server-side conditional loading map.

## Output Expectations

For bug reviews, lead with prioritized findings and concrete evidence. For fixes, explain the root cause, files changed, verification run, and remaining runtime states not verified. For broad audits, produce a risk-ranked plan instead of trying to fix unrelated issues in one pass.
