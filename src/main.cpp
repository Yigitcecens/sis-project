#include "sis/student.hpp"
#include <pqxx/pqxx>
#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    const std::string command = argc == 2 ? argv[1] : "";
    if (argc == 1 || command == "--help") {
        std::cout << "Student Information System\n"
                  << "Usage: sis [--help | --version | --db-check]\n"
                  << "CRUD commands will be added in the next stage.\n";
        return 0;
    }
    if (command == "--version") {
        std::cout << "sis 0.2.0\n";
        return 0;
    }
    if (command == "--db-check") {
        try {
            // libpq reads PGHOST, PGPORT, PGUSER, PGDATABASE and PGPASSWORD.
            pqxx::connection connection;
            pqxx::read_transaction transaction(connection);
            const auto result = transaction.exec("SELECT 1");
            if (result.size() != 1 || result[0][0].as<int>() != 1) {
                std::cerr << "Unexpected database response.\n";
                return 1;
            }
            std::cout << "Database connection: OK\n";
            return 0;
        } catch (const std::exception&) {
            // Connection errors can contain credentials; do not print them.
            std::cerr << "Database connection failed. Check DB status and PG settings.\n";
            return 1;
        }
    }
    std::cerr << "Unknown command or arguments. Use --help.\n";
    return 2;
}
