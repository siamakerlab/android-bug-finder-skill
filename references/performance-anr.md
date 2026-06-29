# Performance And ANR Bugs

Use this reference for ANR, slow startup, frozen UI, jank, excessive recomposition, main-thread I/O, bitmap/image pressure, list performance, StrictMode findings, and release performance regressions.

## Common Root Causes

- Disk, database, network, bitmap decode, JSON parsing, or crypto runs on the main thread.
- Startup initializes heavy SDKs before first frame.
- Compose recomposes large subtrees from unstable parameters or broad state reads.
- Lazy list items lack stable keys for mutating lists.
- Images load at original size instead of target size.
- Large allocations happen during scroll or animation.
- Flow emits too frequently and triggers expensive UI work.
- Work runs in `Dispatchers.Main` by default because dispatcher is not injected or specified.
- Synchronous binder/content resolver calls happen in UI interaction.
- Release build lacks baseline profile or has different minification/resource behavior.

## Diagnosis Rules

- Separate startup, interaction, scroll, background, and release-only performance.
- Find the thread that performs the expensive work.
- Check whether work is repeated because of recomposition, retry loop, or lifecycle restart.
- For ANR, identify the blocked main-thread operation and the lock/wait source if visible.
- Check list/image sizes and whether data is transformed per item on every recomposition.

## Fix Rules

- Move blocking work off main.
- Keep UI state small and stable.
- Use lazy list keys for changing item collections.
- Memoize expensive derived UI data with correct keys.
- Decode/load images at displayed size.
- Delay non-critical startup work until after first usable screen.
- Prefer targeted performance fixes over broad dispatcher changes.
- Add StrictMode, benchmark, or regression test recommendations when the risk is recurring.

## Verification

- Build or unit tests for changed code.
- Static inspection for main-thread blocking.
- Runtime profiling, macrobenchmark, or device trace only with explicit user approval.
