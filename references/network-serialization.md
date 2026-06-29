# Network And Serialization Bugs

Use this reference for Retrofit/OkHttp, JSON parsing, offline states, retries, timeouts, auth refresh, pagination, and API schema drift.

## Common Root Causes

- API returns nullable/missing fields but model assumes non-null.
- Error body is consumed once and then read again.
- Auth refresh causes request storms or races.
- Retry policy repeats non-idempotent calls.
- Timeout is too short or only configured for one client.
- Pagination key is reused after refresh.
- Offline state is treated as generic unknown error.
- Enum/string value unknown to the app crashes parsing.
- Date/time parsing assumes local timezone or a fixed format.

## Fix Rules

- Model network DTOs separately from domain state when schema can drift.
- Parse error bodies defensively.
- Gate auth refresh with a single-flight mechanism.
- Retry only idempotent operations unless product semantics are explicit.
- Surface offline, timeout, auth, server, and validation errors distinctly when UX needs different recovery.
- Treat unknown enum values safely.

## Verification

- Success.
- Empty body/list.
- Error body.
- Timeout.
- Offline.
- Auth expired.
- Retry after failure.
- Pagination refresh and append.
