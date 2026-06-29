# Room Database Bugs

Use this reference for Room compile errors, migration crashes, data loss, DAO query failures, Flow not updating, suspend/transaction bugs, schema drift, and destructive migration risk.

## High-Risk Areas

- Database version changed without a migration.
- `fallbackToDestructiveMigration` used in production.
- Schema export disabled, making migration review harder.
- Entity field renamed without `@ColumnInfo(name = ...)` or a migration.
- DAO query returns nullable data but UI assumes non-null.
- Relation query not wrapped in `@Transaction`.
- Long DB work runs on the main thread.
- Flow is collected without lifecycle awareness or is converted to state with wrong initial values.
- Multiple sources update the same table without conflict strategy.

## Migration Rules

- Treat migration bugs as data safety bugs, not only crash bugs.
- Verify old schema to new schema using a migration test when possible.
- Do not use destructive migration as a fix unless the product explicitly accepts data loss.
- Keep exported schemas in version control if the project already uses Room schema export.
- When adding a non-null column, provide a default value or backfill.
- When renaming, write explicit SQL or use a supported auto-migration with clear specs.

## DAO And Flow Rules

- Use `@Transaction` for multi-query relation reads.
- Avoid returning mutable entity objects directly to UI state if mutation can bypass DB.
- Check `OnConflictStrategy`; replace/upsert semantics must match product behavior.
- Check that `Flow` is not repeatedly collected from unstable Compose scopes.
- Check query parameters for empty lists and nullable filters.

## Crash Clues

- `A migration from X to Y was required but not found`: missing migration path.
- `Cannot access database on the main thread`: dispatcher/threading issue.
- `no such column` or `no such table`: schema drift or migration SQL mismatch.
- `NOT NULL constraint failed`: migration/default/backfill problem.

## Verification

Run compile plus targeted tests:

```bash
./gradlew :app:testDebugUnitTest --tests '*Migration*'
./gradlew :app:assembleDebug
```

If no migration tests exist, recommend adding one for the changed versions.
