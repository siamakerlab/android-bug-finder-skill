# Community Vibe-Coding Bug Patterns

Use this reference when reviewing Android code produced or heavily modified by AI agents, vibe-coding sessions, repeated prompt loops, or broad automated rewrites. These patterns are based on recurring community reports from Reddit and Stack Overflow; treat them as risk checks that must be confirmed against the local code.

## Contents

- Source-Informed Patterns
- AI/Vibe-Coding Failure Modes
- Android-Specific Repeated Bugs
- Triage Workflow
- Fix Rules
- Red Flags

## Source-Informed Patterns

Community discussions repeatedly point to these practical failure classes:

- AI agents often add libraries or upgrade stacks faster than they can maintain compatibility; dependency snowballs make later debugging harder.
- AI-assisted rewrites can produce parallel "modern" implementations that duplicate existing architecture instead of safely migrating behavior.
- Vibe-coding complaints often center on agents claiming a bug is fixed without changing the causal code or running the right check.
- Android developers report that AI can lag behind deprecations, current APIs, and plugin compatibility.
- Stack Overflow Android questions repeatedly show the same concrete failures: Room migration paths/schemas, R8 release-only behavior, Compose Flow/LaunchedEffect lifecycle confusion, WorkManager duplicate execution, and Android 12+ PendingIntent mutability crashes.

## AI/Vibe-Coding Failure Modes

### Dependency Snowball

Why it happens:

- The agent adds a new library for each feature.
- The agent upgrades AGP, Kotlin, KSP, Compose, Hilt, Room, or Retrofit independently.
- The agent follows a web answer for a different version set.

Rules:

- Freeze the version graph before debugging.
- Inspect version catalog and convention plugins before changing dependencies.
- Prefer removing unnecessary new libraries over adding compatibility workarounds.
- If AGP/Kotlin/KSP/Hilt/Room versions move, verify the compatibility cluster together.

### Parallel Rewrite Drift

Why it happens:

- The agent creates `ModernX`, `NewX`, or duplicate ViewModels/screens/repositories instead of migrating existing behavior.
- Old and new code both remain wired in different navigation paths.

Rules:

- Search for duplicate feature names and parallel implementations.
- Verify which implementation is actually used by navigation/DI.
- Delete or isolate dead code only after confirming references.
- Do not fix a bug in a duplicate class that is not on the runtime path.

### Claimed Fix Without Verification

Why it happens:

- The agent edits plausible-looking code but does not rerun the failing command or trace the user flow.
- The symptom changes, but the root cause remains.

Rules:

- Require a failing evidence item before the fix and a matching verification after the fix.
- If the original failure was release-only, run or request release/minified verification.
- If the original failure was workflow-based, trace the workflow instead of only compiling.
- If device/emulator approval is missing, mark runtime verification as not run.

### Stale Or Hallucinated API

Why it happens:

- The agent uses APIs from old samples, future docs, non-Android platforms, or wrong library versions.
- The project has a version catalog but the agent writes code for a different artifact version.

Rules:

- Check imports and dependency versions for every unfamiliar API.
- Prefer project-local patterns over internet snippets.
- If an API does not compile, inspect the installed dependency version before inventing wrappers.

### Broad Rewrite To Fix Local Bug

Why it happens:

- The agent changes global theme, DI, navigation, database, or Gradle setup to fix one screen or one stacktrace.

Rules:

- Identify the smallest causal file set.
- Avoid architecture rewrites unless repeated evidence shows a systemic failure.
- If a shared layer changes, list the neighboring workflows that need regression checks.

## Android-Specific Repeated Bugs

### Room Migration Loop

Observed shape:

- "Migration required but not found."
- Auto-migration cannot find exported schemas.
- New non-null column has no default/backfill.
- Reinstall testing hides migration because no old database exists.

Checks:

- Confirm old database version exists before expecting migration to run.
- Confirm schema export path and migration test assets.
- Confirm migration is added to the builder used in production.
- Confirm every version hop exists.

### R8 Release-Only Failure

Observed shape:

- Debug works; release/minify crashes or Retrofit/serialization fails.
- Missing classes, missing generated adapters, reflection class cast, or Compose resource issue.

Checks:

- Reproduce with release/minified variant.
- Inspect generated missing-rules output if present.
- Add narrow keep rules or library updates only after identifying the reflection/serialization path.
- Do not disable R8/full mode as the first fix unless it is a temporary diagnostic with explicit risk.

### Compose Flow And Effect Confusion

Observed shape:

- Multiple recompositions are mistaken for multiple business executions.
- Flow collection continues while UI is not visible.
- Multiple infinite `collect` calls run sequentially in one coroutine.
- `LaunchedEffect` key is wrong, so work restarts too often or never restarts.

Checks:

- Separate recomposition logs from side-effect logs.
- Use lifecycle-aware collection for UI.
- Run independent infinite Flow collectors in separate child coroutines.
- Model navigation/snackbar as one-shot effects, not replaying durable state.

### WorkManager Duplicate Or Timing Surprise

Observed shape:

- `doWork()` runs multiple times.
- Periodic work is expected to run at an exact interval.
- Same durable job is enqueued repeatedly from app start or screen entry.

Checks:

- Use unique work names and the correct existing-work policy.
- Verify enqueue location is not called on every recomposition/app start.
- Do not use WorkManager for exact timing.
- Check constraints, retries, backoff, and unfinished existing work.

### Android 12+ PendingIntent Crash

Observed shape:

- Notification, alarm, widget, or deep link crashes on Android 12+.
- Lint complains about missing mutability flag.

Checks:

- Add explicit mutable/immutable flag to every PendingIntent.
- Choose immutable by default; mutable only when remote input/bubbles/system mutation requires it.
- Check transitive libraries such as WorkManager if they create PendingIntents.

## Triage Workflow

1. Ask whether the code was recently AI-generated, broadly rewritten, or dependency-upgraded.
2. Run `scripts/scan_android_bugs.py` to map risk areas.
3. Find the actually wired runtime path: navigation, DI binding, manifest, worker name, database builder, or release variant.
4. Compare the failing path with any duplicate "new/modern" path.
5. Fix one causal layer.
6. Verify with the original failure mode, not only a compile.

## Fix Rules

- Prefer reverting or narrowing AI-added surface area before adding more abstractions.
- Keep a bug diary: original symptom, evidence, changed file, verification.
- Do not accept a fix that only changes comments, formatting, or unrelated files.
- When an agent has failed twice on the same bug, stop patching and re-trace the workflow.
- For every AI-produced fix, check imports, dependency versions, lifecycle owner, and release variant assumptions.

## Red Flags

- New dependency added for a one-line platform API.
- `Modern`, `New`, `V2`, or duplicate classes appear without deletion of old path.
- Gradle/plugin versions changed while debugging a runtime bug.
- `fallbackToDestructiveMigration` added to silence a Room crash.
- `android.enableR8.fullMode=false` or minify disabled as the final "fix."
- Runtime bug marked fixed with only `assembleDebug`.
- Device-specific bug investigated without API level, manufacturer, navigation mode, or lifecycle state.
