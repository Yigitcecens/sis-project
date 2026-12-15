#include "sis/cli.hpp"
#include "sis/database.hpp"
#include <ctime>
#include <iomanip>
#include <iostream>
namespace {
void log(const std::string& level, const std::string& event) {
    const auto now = std::time(nullptr);
    std::cerr << std::put_time(std::gmtime(&now), "%Y-%m-%dT%H:%M:%SZ")
              << " level=" << level << " event=" << event << '\n';
}
}
int main(int argc, char* argv[]) {
    try {
        auto c = sis::parse_command(std::vector<std::string>(argv + 1, argv + argc));
        if (c.action == "help") { std::cout << sis::usage(); return 0; }
        if (c.action == "--version") { std::cout << "sis 1.0.0\n"; return 0; }
        sis::Database db;
        if (c.action == "--db-check") { db.check(); std::cout << "Database connection: OK\n"; }
        if (c.action == "migrate") { db.migrate(); std::cout << "Schema ready.\n"; }
        if (c.action == "add") { db.add(sis::student_from(c)); std::cout << "Student added.\n"; }
        if (c.action == "list") {
            std::cout << "ID\tNAME\tSURNAME\tDEPARTMENT\tEMAIL\n";
            for (const auto& s : db.list())
                std::cout << s.id << '\t' << s.name << '\t' << s.surname << '\t'
                          << s.department << '\t' << s.email << '\n';
        }
        if (c.action == "update") {
            db.update(sis::parse_id(c.options.at("--id")), sis::patch_from(c));
            std::cout << "Student updated.\n";
        }
        if (c.action == "delete") {
            db.remove(sis::parse_id(c.options.at("--id"))); std::cout << "Student deleted.\n";
        }
        if (c.action == "rollback-demo") {
            db.rollback_demo(sis::student_from(c)); std::cout << "Rollback verified: no student inserted.\n";
        }
        log("INFO", c.action + "_success");
        return 0;
    } catch (const sis::InputError& e) {
        log("WARN", "invalid_input"); std::cerr << "Input error: " << e.what() << '\n'; return 2;
    } catch (const sis::NotFound& e) {
        log("WARN", "not_found"); std::cerr << e.what() << '\n'; return 3;
    } catch (const pqxx::unique_violation&) {
        log("WARN", "duplicate_record"); std::cerr << "ID or email already exists.\n"; return 4;
    } catch (const pqxx::broken_connection&) {
        log("ERROR", "database_connection_failed");
        std::cerr << "Cannot connect to PostgreSQL. Check database status and PG* settings.\n"; return 5;
    } catch (const pqxx::sql_error&) {
        log("ERROR", "database_query_failed");
        std::cerr << "Database operation failed. Run migrate and check the schema/server logs.\n"; return 6;
    } catch (const std::exception&) {
        log("ERROR", "unexpected_failure"); std::cerr << "Unexpected operation failure.\n"; return 1;
    }
}
