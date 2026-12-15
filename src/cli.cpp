#include "sis/cli.hpp"
#include <set>
namespace sis {
const char* usage() {
    return "Student Information System v1.0\n"
           "sis migrate\n"
           "sis add --id ID --name NAME --surname SURNAME --dept DEPT --email EMAIL\n"
           "sis list\n"
           "sis update --id ID [--name NAME] [--surname SURNAME] [--dept DEPT] [--email EMAIL]\n"
           "sis delete --id ID\n"
           "sis rollback-demo --id UNUSED_ID --name NAME --surname SURNAME --dept DEPT --email EMAIL\n"
           "sis --db-check\n"
           "sis help | --help | --version\n";
}
Command parse_command(const std::vector<std::string>& args) {
    if (args.empty()) return {"help", {}};
    Command c{args[0], {}};
    if (c.action == "--help") c.action = "help";
    const std::set<std::string> actions{"help", "--version", "migrate", "--db-check", "add", "list", "update", "delete", "rollback-demo"};
    if (!actions.count(c.action)) throw InputError("Unknown command: " + c.action);
    std::set<std::string> allowed;
    if (c.action == "add" || c.action == "update" || c.action == "rollback-demo")
        allowed = {"--id", "--name", "--surname", "--dept", "--email"};
    if (c.action == "delete") allowed = {"--id"};
    for (std::size_t i = 1; i < args.size(); i += 2) {
        if (!allowed.count(args[i])) throw InputError("Unknown option: " + args[i]);
        if (i + 1 >= args.size()) throw InputError("Missing value for " + args[i]);
        if (!c.options.emplace(args[i], args[i + 1]).second)
            throw InputError("Duplicate option: " + args[i]);
    }
    if (!allowed.empty()) {
        if (!c.options.count("--id")) throw InputError("Missing --id.");
        parse_id(c.options.at("--id"));
    }
    if (c.action == "add" || c.action == "rollback-demo") {
        for (const auto& key : allowed)
            if (!c.options.count(key)) throw InputError("Missing " + key);
        validate_student(student_from(c));
    }
    if (c.action == "update") validate_patch(patch_from(c));
    return c;
}
Student student_from(const Command& c) {
    return {parse_id(c.options.at("--id")), c.options.at("--name"),
            c.options.at("--surname"), c.options.at("--dept"), c.options.at("--email")};
}
Patch patch_from(const Command& c) {
    Patch p;
    auto assign = [&](const std::string& key, std::optional<std::string>& field) {
        auto it = c.options.find(key);
        if (it != c.options.end()) field = it->second;
    };
    assign("--name", p.name); assign("--surname", p.surname);
    assign("--dept", p.department); assign("--email", p.email);
    return p;
}
}
