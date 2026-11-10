#pragma once
#include <string>
#include <vector>

auto split(
    std::string s,
    const std::string& delimiter
) -> std::vector<std::string>;

auto split_whitespace(const std::string& input) -> std::vector<std::string>;

auto split_to_char_vec(const std::string& s) -> std::vector<char>;
