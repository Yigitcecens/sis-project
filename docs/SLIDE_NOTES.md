# Presentation speaking notes

1. **Introduction:** Hello. My project is a student information system. It helps us manage student records.
2. **Main functions:** We can add, list, update and delete students. Each record has an ID, a name, a surname, a department and an email.
3. **How it works:** The system has two parts: an application and a database. The application runs the commands. The database stores student records. Docker runs them in separate containers.
4. **Data protection:** The program checks the input. It does not accept the same ID twice. If a step fails, the whole change is undone. The small code image shows our Database::add function: validation, a transaction, an INSERT and commit.
5. **Scripts:** I use scripts to start, stop and check the system. Stopping keeps the data; reset removes it. The code image shows how the application checks the database before reporting that startup succeeded.
6. **Tests:** There are 40 unit checks and 18 database test scenarios. The image contains real selected output from the local rehearsal: 40 unit checks passed; the Docker integration run had 17 passed and 1 expected skip. The skipped connection-failure case runs in native CI. See DEMO_RESULTS.md for the evidence.
7. **Live demo:** Now I will show the program. First I start the system. Then I add, list, update and delete a student. I also show a wrong input, an undone change and data after a restart.
8. **Closing:** The project brings together an application, a database, containers and tests. Thank you for listening.

## Short phrases during the demo

- Start: I run start twice. It reuses the existing resources.
- CRUD: I add a student. Here is the record. Now I change the email.
- Errors: This ID already exists. This email is not valid.
- Rollback: This change fails. No new record is saved.
- Persistence: I restart the system. The student is still here.
- Delete: Now I delete the student. The record is gone.

Sources: src/database.cpp lines 37-42; scripts/start.sh lines 63-65; src/validation.cpp; tests/; docs/DEMO_RESULTS.md; docs/VERIFICATION.md. The code pictures come from this project's own files.
