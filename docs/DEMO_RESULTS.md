# Local Docker demo results

The project was rehearsed on an Apple Silicon Mac with Docker Desktop on 15-16 December 2026. The application compiled inside the Ubuntu container; a native macOS C++ compiler was not required.

## Application and tests

The full local rehearsal on 16 December produced these selected lines:

```text
Expected error verified (exit 4).
Expected error verified (exit 2).
Rollback verified: no student inserted.
40 passed; 0 failed
Ran 18 tests in 13.071s
OK (skipped=1)
Demo finished. The application is still running.
```

The Docker integration run passed 17 scenarios and skipped the connection-failure scenario. That scenario runs in the native PostgreSQL CI job instead. The skip is intentional and is not reported as a passed test. Native CI results: https://github.com/Yigitcecens/sis-project/actions/runs/49583227076

The Docker lifecycle test on 15 December also reported:

```text
Docker CRUD, repeated start/stop/reset, persistence, and reset verification passed.
Project containers, network, and data volume removed.
```

The tests used synthetic records and separate temporary resources. The live rehearsal checked repeated start, CRUD, duplicate ID, invalid email, rollback and persistence after stop/start. Temporary lifecycle-test resources were cleaned by the test script.

## Presentation evidence

- Slide 4: `src/database.cpp`, `Database::add`, lines 37-42.
- Slide 5: `scripts/start.sh`, schema/connection checks, lines 63-65.
- Slide 6: the selected real local output above.

Code pictures are rendered excerpts of this project's own source. The eight slides and speaking notes use simple English.

The student still needs to practise the explanation, submit the ZIP on Blackboard and attend the presentation. Automated checks do not count as attendance or a Blackboard submission.
