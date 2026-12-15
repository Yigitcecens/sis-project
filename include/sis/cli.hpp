#pragma once
#include "sis/model.hpp"
#include <map>
#include <vector>
namespace sis {
struct Command { std::string action; std::map<std::string, std::string> options; };
Command parse_command(const std::vector<std::string>& args);
Student student_from(const Command& command);
Patch patch_from(const Command& command);
const char* usage();
}
