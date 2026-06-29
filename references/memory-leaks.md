# Memory Leak Bugs

Use this reference for Context leaks, listener leaks, coroutine leaks, resource cleanup, WebView/MapView/AdView lifecycle, bitmap/cache leaks, and long-running callbacks.

## High-Risk Patterns

- Singleton stores Activity, Fragment, View, NavController, or Context that is not application context.
- Fragment view binding is not cleared.
- Listener, callback, receiver, observer, or sensor registration is not removed.
- Coroutine launched in GlobalScope or a manually created scope that is never cancelled.
- Compose `DisposableEffect` missing cleanup.
- WebView, MapView, AdView, camera, media player, or location client is not released.
- Large bitmap/list/cache tied to screen lifecycle.
- Static object stores ViewModel or UI state.

## Fix Rules

- Match every registration with unregistration.
- Match every created resource with release/destroy/close.
- Use lifecycle-aware scopes.
- Use application context in long-lived dependencies.
- Keep UI references inside UI lifecycle owners only.
- For Compose side effects, use `DisposableEffect` for cleanup.

## Review Questions

- What owns this object?
- What lifecycle ends ownership?
- What callback can outlive the screen?
- What thread/scope keeps work alive?
- Is cleanup executed on every exit path?

## Verification

Static review is often enough for obvious leaks. Runtime heap/leak tools require explicit user approval if they involve running the app or device.
