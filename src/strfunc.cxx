#include "strfunc.h"

#include <cstdlib>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

auto split(string s, const string &delimiter, bool keepEmpty)
    -> vector<string> {
  if (s.empty()) {
    return {};
  }
  vector<string> tokens;
  size_t pos = 0;
  string token;
  while ((pos = s.find(delimiter)) != string::npos) {
    token = s.substr(0, pos);
    strip(token);
    /*
     * Push the token to the pack of the string.
     * This token is the value between the delimiter, after being stripped of
     * outer spaces.
     * If keepEmpty is true always add or if the token is not empty add it
     * either way.
     */
    if (keepEmpty || !token.empty())
      tokens.push_back(token);
    /* Remove the token + the delimiter, effectively, from the string */
    s.erase(0, pos + delimiter.length());
  }
  /* Add the rest of the string to the vector. */
  tokens.push_back(s);

  return tokens;
}

auto strip(string &to_strip) -> void {
  /* Leading whitespace */
  to_strip = to_strip.erase(0, to_strip.find_first_not_of(" \t\n\r\f\v"));
  /* Trailing whitespace */
  to_strip = to_strip.erase(to_strip.find_last_not_of(" \t\n\r\f\v") + 1);
}

auto split_whitespace(const string &input) -> vector<string> {
  istringstream stream(input);
  vector<string> tokens;
  string token;

  while (stream >> token) {
    tokens.push_back(token);
  }

  return tokens;
}

auto split_to_char_vec(const string &s) -> vector<char> {
  if (s.empty()) {
    return {};
  }
  vector<char> output = {};
  for (int i = 0; cmp_less(i, s.length()); i++) {
    output.emplace_back(s[i]);
  }
  return output;
}

auto str_to_int_vec(vector<string> input) -> vector<int> {
  if (input.empty())
    return {};
  vector<int> output = {};
  for (int i = 0; cmp_less(i, (input.size() / input[0].size())); i++) {
    output.emplace_back(stoi(input[i]));
  }
  return output;
}
