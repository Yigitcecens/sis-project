#pragma once
#include <optional>
#include <stdexcept>
#include <string>
namespace sis {
struct InputError : std::runtime_error { using std::runtime_error::runtime_error; };
struct NotFound : std::runtime_error { using std::runtime_error::runtime_error; };
struct Student { int id; std::string name, surname, department, email; };
struct Patch {
    std::optional<std::string> name, surname, department, email;
    bool empty() const { return !name && !surname && !department && !email; }
};
int parse_id(const std::string& value);
void validate_text(const std::string& value, const std::string& label, std::size_t max);
void validate_email(const std::string& value);
void validate_student(const Student& value);
void validate_patch(const Patch& value);
}
