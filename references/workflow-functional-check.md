# Workflow Functional Check

Use this reference when the user asks to check whether a feature works end to end, or when a bug can only be understood by following the user flow.

## Workflow Trace

Document the flow:

```text
Entry point
Preconditions
User action
UI event
ViewModel/action
Domain/repository call
Database/network/cache side effect
State update
UI render
Navigation/result
Persistence after leaving and returning
```

## Required States

Check the states that apply:

- Initial.
- Loading.
- Success.
- Empty.
- Validation error.
- Network/server error.
- Offline.
- Permission denied.
- Retry.
- Cancel/back.
- Rotation/recreation.
- Process death restore, if state is critical.

## Bug Patterns

- UI shows success before durable write completes.
- Back or rotation loses unsaved state.
- Error state blocks retry.
- Loading never clears after cancellation.
- Same action runs twice.
- Screen reload overwrites user edits.
- Navigation result is delivered to the wrong destination.
- Cache and network disagree without conflict handling.

## Output Shape

Use `assets/workflow-check-template.md` for broad reviews. For code fixes, keep the final answer shorter: root cause, fix, verification, residual risk.
