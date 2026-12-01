#include "sis/student.hpp"
#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    if (argc == 1 || (argc == 2 && std::string(argv[1]) == "--help")) {
        std::cout << "Student Information System - initial scaffold\n"
                  << "Usage: sis [--help | --version]\n"
                  << "Planned commands: add, list, update, delete.\n"
                  << "Database operations are not implemented yet.\n";
        return 0;
    }
    if (argc == 2 && std::string(argv[1]) == "--version") {
        std::cout << "sis 0.1.0\n";
        return 0;
    }
    std::cerr << "Command not available in this initial version. Use --help.\n";
    return 2;
}
