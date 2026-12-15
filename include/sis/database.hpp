#pragma once
#include "sis/model.hpp"
#include <pqxx/pqxx>
#include <vector>
namespace sis {
class Database {
    pqxx::connection connection_;
public:
    Database();
    void migrate();
    void check();
    void add(const Student& student);
    std::vector<Student> list();
    void update(int id, const Patch& patch);
    void remove(int id);
    void rollback_demo(const Student& student);
};
}
