# Android Bug Finder Instructions

Use these rules for every Android bug task.

## Operating Rules

- Start from evidence: stacktrace, Gradle output, logcat, failing test, reproduction path, or code path.
- Prefer `rg` over broad manual browsing.
- Inspect build files before changing dependency or generated-code errors.
- Inspect the app's architecture before changing state or workflow bugs.
- Do not run Android emulators/devices, launch apps, collect logcat from devices, or capture screenshots without explicit user approval.
- User-provided logs, screenshots, stacktraces, and recordings may be inspected without additional approval.
- Do not claim runtime verification unless the command or approved device/emulator check was actually run.
- Preserve user changes and project conventions.
- Fix the root cause, then remove temporary logging or debug-only bypasses unless the user asks to keep them.

## Evidence Ladder

Prefer evidence in this order:

1. Exact failing command output or stacktrace.
2. Reproduction steps with expected/actual behavior.
3. Relevant code path and recent changes.
4. Static scan findings from `scripts/scan_android_bugs.py`.
5. Inference from common Android failure patterns.

When using inference, label it as inference and name what would confirm it.

## Verification Ladder

Use the smallest adequate check:

1. Static inspection of the specific code path.
2. Compile/build affected module.
3. Unit test or migration test.
4. Lint/static analysis.
5. Release/minified build when R8 or reflection is involved.
6. Approved emulator/device workflow run when runtime UI/device state matters.

If a check cannot be run, report it as not run and explain the residual risk.
