# Presentation Q&A preparation

**Why separate containers?** The application and DB have independent images/lifecycles. PostgreSQL data outlives disposable application containers through a named volume.

**Why Bash rather than Compose?** The assignment explicitly requires Docker CLI orchestration with Bash. start.sh creates resources, starts services and waits for readiness directly.

**What makes start idempotent?** It inspects names and ownership labels, creates only missing network/volume/DB resources, restarts a stopped DB, then builds the image, reuses an unchanged app container (or replaces it when its image changes), and runs an idempotent initial migration. Repeated start retains student data. It is safe for sequential invocations; a checkout lock rejects overlapping lifecycle operations.

**Why pg_isready over a fixed sleep?** PostgreSQL initialization time varies. The script polls readiness over TCP, with a bounded timeout. Running migrate then also validates authenticated application connectivity.

**What happens after a startup error?** An EXIT trap removes newly-created app/DB/network resources from that attempt when possible, releases the lock, returns failure and retains the data volume. Existing DB resources are not blindly deleted. Inspect logs before retrying.

**What is a transaction?** An atomic set of changes. The code commits only on success. libpqxx transaction destruction aborts an uncommitted transaction during exception unwinding.

**How does the rollback demo prove atomicity?** Both inserts are in one pqxx::work. The duplicate second insert aborts the transaction. The integration test checks the first insert is absent afterward. An initial conflict is reported as an error, not misreported as demonstration success.

**How are SQL injection attempts handled?** Values are bound with exec_params, not concatenated into SQL. A test stores an apostrophe/SQL-looking surname literally and checks the table remains usable.

**Why also enforce constraints in PostgreSQL?** Database constraints protect integrity across clients and concurrent writes. Validation gives earlier, clearer feedback; the DB is the final authority for uniqueness.

**Can partial updates lose concurrent changes?** The code locks the row with SELECT FOR UPDATE, reads current values under that lock, merges provided fields and updates within the same transaction.

**Why use lower(email) for uniqueness?** The project treats email addresses case-insensitively. A unique expression index enforces that policy while preserving original display spelling.

**What are unit versus integration tests?** Unit tests verify pure parsing/validation without a DB. Integration tests invoke the real executable against PostgreSQL and verify behavior/data. Docker lifecycle tests additionally exercise orchestration and persistent storage.

**What does stop remove?** Both containers and the private network. The named volume remains. reset --yes also deletes the volume and its data.

**Where are logs?** The C++ program writes UTC event logs to stderr. Wrapper output can be redirected to a file. docker exec output is not stored in the parent container's docker logs stream.

**Why postgres:latest, and what is the tradeoff?** It follows the assignment. Latest is a moving tag and may change major version. Production should pin a supported version/digest and use explicit upgrades/backups. Never reopen a volume with an incompatible major version.

**What happens if credentials in .env change?** Docker PostgreSQL initialization variables do not reset users in an existing data volume. Existing credentials must be restored or deliberately rotated in PostgreSQL.

**What remains outside the code?** Blackboard submission, presentation attendance, and the student's ability to explain and demonstrate the code. Repository account and CI/publication evidence is linked in VERIFICATION.md.

**What would you improve for production?** A restricted DB role, TLS where required, real migration versioning, backup/restore tests, pagination, access controls, structured retained audit logs and pinned dependencies.
