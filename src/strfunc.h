#pragma once
#include <string>
#include <vector>
using namespace std;
auto split(string s, const string &delimiter, bool keepEmpty = true)
    -> vector<string>;

auto strip(string &to_strip) -> void;
auto split_whitespace(const string &input) -> vector<string>;

auto split_to_char_vec(const string &s) -> vector<char>;

auto str_to_int_vec(vector<string> input) -> vector<int>;
