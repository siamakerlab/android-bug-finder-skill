# Testing And Debugging

Use this reference to choose commands and verification scope.

## Command Selection

Build/config bugs:

```bash
./gradlew :app:assembleDebug --stacktrace
```

Unit logic, ViewModel, repository, Room migrations:

```bash
./gradlew :app:testDebugUnitTest
```

Lint/deprecation/static checks:

```bash
./gradlew :app:lintDebug
```

Release-only/R8:

```bash
./gradlew :app:assembleRelease --stacktrace
```

Dependency conflicts:

```bash
./gradlew :app:dependencyInsight --dependency <name> --configuration debugRuntimeClasspath
```

## Stacktrace Rules

- Keep the exact exception and first app frame.
- Do not overfocus on coroutine/framework wrapper frames.
- If obfuscated, request mapping or use retrace when available.
- Match stacktrace line numbers to the checked-out code.

## Device/Emulator Rule

Do not start an emulator/device, install APKs, collect logcat, or capture screenshots without explicit user approval. If approval is missing, mark workflow/device verification as not run.
