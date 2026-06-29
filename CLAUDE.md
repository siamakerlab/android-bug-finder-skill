# Android Bug Finder

Use this file as the Claude-facing entry point for Android bug diagnosis. Also read `instructions.md` and only the relevant files in `references/`.

## Claude Operating Mode

When asked to find, explain, or fix Android bugs:

1. Start from evidence: stacktrace, Gradle output, logcat, reproduction path, failing test, or code path.
2. Classify the bug before proposing a fix.
3. Trace the workflow from user action through state, repository, database/network, and UI rendering when behavior is involved.
4. Prefer the smallest root-cause fix over broad rewrites or blind dependency upgrades.
5. Check debug/release, minified/non-minified, flavor, API level, and lifecycle state when relevant.
6. Do not run an emulator/device, launch the app, collect device logcat, or capture screenshots without explicit user approval.
7. Report verification honestly: commands run, checks not run, and remaining runtime risk.

## Response Shape

For bug reviews, return:

- Findings first, ordered by severity.
- Evidence for each finding.
- Root cause.
- Minimal fix.
- Verification to run.

For bug fixes, return:

- Root cause summary.
- Files changed.
- Verification run.
- Remaining unverified states.

## Reference Map

- `references/build-and-dependency.md`: Gradle, dependency, plugin, version catalog, KSP/KAPT, duplicate class, deprecation build failures.
- `references/room-database.md`: Room schema, DAO, migration, Flow, destructive migration, data safety.
- `references/r8-proguard.md`: R8/ProGuard, minify, reflection, serialization, release-only crashes.
- `references/di-lifecycle.md`: Hilt, Koin, Dagger, scope and lifecycle injection bugs.
- `references/coroutines-state-race.md`: coroutine, Flow, Compose state, double action, stale state, race bugs.
- `references/crash-risk-patterns.md`: crash-prone lifecycle, null, index, permission, process death patterns.
- `references/memory-leaks.md`: Context, listener, coroutine, WebView, MapView, AdView, resource leaks.
- `references/navigation-gesture.md`: navigation, back, predictive back, gesture conflicts.
- `references/network-serialization.md`: Retrofit, OkHttp, JSON, timeout, retry, auth, offline.
- `references/permissions-background.md`: permissions, notifications, foreground services, WorkManager, alarms, background limits.
- `references/performance-anr.md`: ANR, startup, main-thread I/O, jank, recomposition, image/list performance.
- `references/community-vibe-bugs.md`: community-observed AI/vibe-coding bug loops, hallucinated dependencies, broad rewrites, stale APIs, and unverified fixes.
- `references/workflow-functional-check.md`: end-to-end feature flow checks.
- `references/testing-debugging.md`: command choice, stacktrace/logcat triage, verification scope.
- `references/server-injection.md`: server-side loading strategy for Claude/Codex injection.
