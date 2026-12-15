#include "sis/model.hpp"
#include <algorithm>
#include <charconv>
#include <cctype>
#include <regex>
namespace sis {
int parse_id(const std::string& value) {
    int id = 0;
    const auto parsed = std::from_chars(value.data(), value.data() + value.size(), id);
    if (parsed.ec != std::errc{} || parsed.ptr != value.data() + value.size() || id <= 0)
        throw InputError("ID must be an integer between 1 and 2147483647.");
    return id;
}
void validate_text(const std::string& value, const std::string& label, std::size_t max) {
    if (value.empty() || value.size() > max)
        throw InputError(label + " must contain 1-" + std::to_string(max) + " UTF-8 bytes.");
    bool visible = false;
    for (unsigned char c : value) {
        if (c < 32 || c == 127) throw InputError(label + " must not contain control characters.");
        if (!std::isspace(c)) visible = true;
    }
    if (!visible) throw InputError(label + " cannot be blank.");
}
void validate_email(const std::string& value) {
    validate_text(value, "Email", 254);
    // Practical ASCII address policy, not a complete RFC 5322 parser.
    static const std::regex pattern(R"(^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)+$)");
    const auto at = value.find('@');
    if (!std::regex_match(value, pattern) || at > 64 || value.front() == '.' ||
        value[at - 1] == '.' || value.substr(0, at).find("..") != std::string::npos)
        throw InputError("Email must be a valid ASCII address such as ali@school.edu.");
}
void validate_student(const Student& s) {
    if (s.id <= 0) throw InputError("ID must be positive.");
    validate_text(s.name, "Name", 100);
    validate_text(s.surname, "Surname", 100);
    validate_text(s.department, "Department", 100);
    validate_email(s.email);
}
void validate_patch(const Patch& p) {
    if (p.empty()) throw InputError("Update requires at least one field.");
    if (p.name) validate_text(*p.name, "Name", 100);
    if (p.surname) validate_text(*p.surname, "Surname", 100);
    if (p.department) validate_text(*p.department, "Department", 100);
    if (p.email) validate_email(*p.email);
}
}
