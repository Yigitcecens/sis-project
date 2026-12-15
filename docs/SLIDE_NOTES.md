# Presentation speaking notes

1. **Introduction:** This is a C++17/PostgreSQL student information system. Bash scripts manage the containers without Docker Compose.
2. **Architecture:** The ./sis wrapper calls docker exec. The C++ application connects to the database container by its private network name. A named volume stores data separately from the containers. The database port is not exposed to the host.
3. **Data model and CRUD:** IDs and case-insensitive email addresses are unique. Explain the UTF-8 byte limits. Add requires every field; update changes only the supplied fields.
4. **Transactions:** Two INSERTs run inside one pqxx::work. The second INSERT conflicts, so commit is never reached. Destroying the transaction object rolls back the first INSERT too. If the first ID already exists, the demo command reports an error.
5. **Scripts:** Explain start, stop and reset. Stop preserves data; reset --yes removes it. Ownership labels and a lock protect unrelated resources and prevent concurrent orchestration.
6. **Tests:** There are 40 unit checks, 18 native database scenarios and a real Docker lifecycle test. The Docker wrapper skips one connection-failure scenario that runs in native CI. Open the successful run linked in VERIFICATION.md.
7. **Live demo:** Follow DEMO.md: start twice, perform CRUD, show expected validation errors and rollback, verify persistence after stop/start, then delete the demo record.
8. **Delivery:** Show GitHub, Docker Hub and the release tag. Automated test results support the demo, but be ready to explain why the code works and answer questions.

Sources: src/main.cpp, src/cli.cpp, src/database.cpp, src/validation.cpp, scripts/, tests/, docs/VERIFICATION.md.
