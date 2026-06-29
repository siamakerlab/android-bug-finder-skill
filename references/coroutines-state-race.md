# Coroutines, State, And Race Bugs

Use this reference for double actions, stale UI state, Flow collection bugs, cancellation issues, Compose recomposition side effects, race conditions, and action ordering problems.

## Trace Model

Trace state bugs as:

```text
User action
Event handler
ViewModel/action reducer
Coroutine launch
Repository/database/network
StateFlow/SharedFlow/Channel emission
UI collection
Navigation or one-shot effect
```

## Common Root Causes

- Button can be tapped twice before loading state is set.
- Action launches multiple coroutines without cancellation or mutex.
- UI collects a Flow outside lifecycle-aware APIs.
- `LaunchedEffect` key is unstable or too broad.
- `remember` stores state that should come from ViewModel.
- One-shot events are represented as persistent state and replay after rotation.
- `collectLatest` cancels work that should complete.
- `first()` or blocking call waits forever because no emission arrives.
- Stale lambda captures old state in callbacks.
- Repository emits success before persistence is complete.

## Fix Rules

- Make actions idempotent or guarded by explicit in-flight state.
- Put business state in ViewModel; keep UI-only ephemeral state in Compose.
- Use lifecycle-aware collection for UI.
- Use `Mutex`, job cancellation, debounce, or conflation only when the user workflow requires it.
- Model one-shot effects separately from durable screen state.
- Avoid launching work directly from composable body.
- Use stable keys for `LaunchedEffect` and `DisposableEffect`.

## Verification

- Test double tap or repeated action.
- Test rotation/recreation if state survives configuration changes.
- Test offline/error path and retry.
- Check that loading clears on success, error, and cancellation.
