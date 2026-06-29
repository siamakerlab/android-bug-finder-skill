# Build And Dependency Bugs

Use this reference for Gradle sync failures, compile errors, duplicate classes, plugin mismatch, KSP/KAPT failures, version catalog drift, dependency conflicts, and deprecation-driven build breaks.

## Checklist

- Identify the exact failing task and module.
- Read `settings.gradle`, root build files, module build files, convention plugins, and version catalog.
- Check AGP, Gradle wrapper, Kotlin, Compose compiler/plugin, KSP/KAPT, Java toolchain, min/target/compile SDK.
- Check whether dependencies are declared in multiple places.
- Check generated-code processors: Room, Hilt/Dagger, Moshi, Glide, Data Binding, Navigation Safe Args.
- Check duplicate classes, forced versions, exclusions, BOM usage, and transitive dependencies.
- Check whether the failure only happens on CI, a flavor, release, or test variant.

## Common Root Causes

- Kotlin plugin and KSP version mismatch.
- AGP or Gradle wrapper too old for the requested compile SDK.
- Compose compiler/plugin mismatch with Kotlin.
- Dependency declared once through BOM and again with an explicit incompatible version.
- Old annotation processor on KAPT while the project moved to KSP.
- Generated code missing because a plugin is applied to the wrong module.
- Duplicate classes from mixing AndroidX and legacy support libraries or multiple artifacts that package the same classes.
- Java/Kotlin target mismatch.
- Deprecated APIs compiling with warnings now failing because warnings are treated as errors.

## Fix Rules

- Do not upgrade everything at once. Change the smallest compatible set.
- Prefer version catalog consistency over hard-coded versions in module files.
- If a BOM exists, keep related dependencies versionless unless the BOM docs require otherwise.
- If changing Kotlin, check Compose compiler/plugin and KSP compatibility.
- If moving KAPT to KSP, verify every processor supports KSP.
- If excluding a dependency, explain why the removed transitive artifact is safe.
- If a deprecation has a direct replacement, migrate the call site instead of suppressing globally.

## Commands

Use project-specific wrappers when present:

```bash
./gradlew :app:assembleDebug --stacktrace
./gradlew :app:dependencies --configuration debugRuntimeClasspath
./gradlew :app:dependencyInsight --dependency <name> --configuration debugRuntimeClasspath
./gradlew lintDebug
```

For release-only issues:

```bash
./gradlew :app:assembleRelease --stacktrace
```
