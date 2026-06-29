# Dependency Injection And Lifecycle Bugs

Use this reference for Hilt, Dagger, Koin, ViewModel injection, assisted injection, scope mismatch, generated component errors, and lifecycle-owned dependency bugs.

## DI Checks

- Identify DI framework: Hilt, Dagger, Koin, manual DI, or mixed.
- Check Gradle plugin and compiler setup before changing code.
- Check scopes: singleton, activity, fragment, ViewModel, navigation graph, custom scope.
- Check constructor injection vs module provider.
- Check qualifiers for duplicate types.
- Check generated-code errors at the first missing binding, not the final aggregation error.

## Common Root Causes

- Hilt plugin missing from the app module.
- KSP/KAPT compiler dependency missing or mismatched.
- Injecting an Activity/Fragment-scoped object into Singleton.
- Missing `@HiltViewModel` or wrong `ViewModelProvider`.
- Assisted parameters modeled as ordinary injected dependencies.
- Multiple bindings for the same type without qualifiers.
- Koin module not loaded for the tested flavor or feature module.
- Holding Activity context in singleton dependencies.

## Lifecycle Rules

- Dependencies that observe UI lifecycle must not outlive that lifecycle.
- Use application context for singletons that need Context.
- Do not inject Activity/Fragment into repositories or global managers.
- Close/unregister resources owned by a scoped dependency at the matching lifecycle boundary.

## Fix Rules

- Fix the narrow missing binding or scope violation.
- Do not convert everything to singleton.
- Prefer constructor injection for stable dependencies.
- Use qualifiers for same-type dependencies.
- For ViewModels, follow the project's established creation path.
