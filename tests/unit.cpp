#include "sis/cli.hpp"
#include <functional>
#include <iostream>
#include <limits>
namespace {
int passed = 0, failed = 0;
void check(const std::string& name, const std::function<void()>& fn) {
    try { fn(); ++passed; std::cout << "PASS " << name << '\n'; }
    catch (const std::exception& e) { ++failed; std::cerr << "FAIL " << name << ": " << e.what() << '\n'; }
}
void require(bool condition) { if (!condition) throw std::runtime_error("requirement failed"); }
void rejects(const std::function<void()>& fn) {
    try { fn(); } catch (const sis::InputError&) { return; }
    throw std::runtime_error("expected InputError");
}
}
int main() {
    check("positive id", [] { require(sis::parse_id("1001") == 1001); });
    check("maximum id", [] { require(sis::parse_id("2147483647") == std::numeric_limits<int>::max()); });
    for (const std::string id : {"0", "-1", "", "1x", "2147483648", "+1", " 1", "1.0"})
        check("reject id '" + id + "'", [id] { rejects([&] { sis::parse_id(id); }); });
    check("ordinary email", [] { sis::validate_email("ali@school.edu"); });
    check("plus email", [] { sis::validate_email("ali+test@dept.school.edu"); });
    for (const std::string email : {"invalid", "a@b", "@school.edu", "a b@school.edu", "a..b@school.edu", ".a@school.edu", "a.@school.edu", "a@-school.edu"})
        check("reject email '" + email + "'", [email] { rejects([&] { sis::validate_email(email); }); });
    check("long email", [] { rejects([] { sis::validate_email(std::string(65, 'a') + "@school.edu"); }); });
    check("empty name", [] { rejects([] { sis::validate_text("", "Name", 100); }); });
    check("blank name", [] { rejects([] { sis::validate_text("   ", "Name", 100); }); });
    check("control character", [] { rejects([] { sis::validate_text("Ali\nAdmin", "Name", 100); }); });
    check("oversize name", [] { rejects([] { sis::validate_text(std::string(101, 'a'), "Name", 100); }); });
    check("UTF-8 name", [] { sis::validate_text("Ayşe", "Name", 100); });
    check("apostrophe", [] { sis::validate_text("O'Connor", "Surname", 100); });
    check("default help", [] { require(sis::parse_command({}).action == "help"); });
    check("help flag", [] { require(sis::parse_command({"--help"}).action == "help"); });
    check("database check command", [] { require(sis::parse_command({"--db-check"}).action == "--db-check"); });
    check("unknown command", [] { rejects([] { sis::parse_command({"drop"}); }); });
    check("missing id", [] { rejects([] { sis::parse_command({"delete"}); }); });
    check("missing value", [] { rejects([] { sis::parse_command({"delete", "--id"}); }); });
    check("duplicate option", [] { rejects([] { sis::parse_command({"delete", "--id", "1", "--id", "2"}); }); });
    check("unknown option", [] { rejects([] { sis::parse_command({"list", "--email", "x"}); }); });
    check("missing add field", [] { rejects([] { sis::parse_command({"add", "--id", "1"}); }); });
    check("empty update", [] { rejects([] { sis::parse_command({"update", "--id", "1"}); }); });
    check("invalid update email", [] { rejects([] { sis::parse_command({"update", "--id", "1", "--email", "x"}); }); });
    check("valid partial update", [] {
        const auto c = sis::parse_command({"update", "--id", "1", "--email", "a@school.edu"});
        require(sis::patch_from(c).email.value() == "a@school.edu");
        require(!sis::patch_from(c).name);
    });
    check("valid student", [] {
        const auto c = sis::parse_command({"add", "--id", "1001", "--name", "Ali", "--surname", "Yilmaz", "--dept", "CSE", "--email", "ali@school.edu"});
        require(sis::student_from(c).id == 1001);
    });
    std::cout << passed << " passed; " << failed << " failed\n";
    return failed == 0 ? 0 : 1;
}
