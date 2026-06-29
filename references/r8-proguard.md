# R8 And ProGuard Bugs

Use this reference for release-only crashes, missing classes, reflection failures, serialization problems, minified stacktraces, native library stripping, and keep-rule issues.

## Diagnosis

- Confirm whether debug works and release/minified fails.
- Build the same variant with minification enabled.
- Find the first app/library frame in the release stacktrace.
- Check `proguard-rules.pro`, consumer rules, Gradle minify settings, and mapping files.
- Identify reflection or generated adapters: Gson, Moshi, kotlinx.serialization, Retrofit, Room, Hilt/Dagger, Koin, WorkManager, WebView JS bridges.

## Common Root Causes

- Model classes used by reflection are obfuscated or constructors removed.
- Retrofit service interfaces or annotations are stripped.
- Gson/Moshi adapters missing keep rules.
- Enum names are obfuscated but persisted or parsed by name.
- Hilt/Dagger generated classes not produced because build plugin config is wrong.
- WebView `@JavascriptInterface` objects obfuscated unexpectedly.
- Release build uses different resource shrinking/config than debug.

## Fix Rules

- Prefer library-provided consumer ProGuard rules before custom broad keeps.
- Keep the smallest set required: class, members, annotations, signatures.
- Do not disable minification globally to hide a release bug.
- Keep persisted/serialized names stable with annotations where possible.
- If adding a keep rule, explain which reflection path requires it.
- Re-run release build after the fix.

## Useful Commands

```bash
./gradlew :app:assembleRelease --stacktrace
./gradlew :app:minifyReleaseWithR8 --stacktrace
```

Use mapping/retrace if stacktrace is obfuscated and mapping is available.
