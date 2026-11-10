#include <cstdlib>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

auto split(
    std::string s,
    const std::string& delimiter
) -> std::vector<std::string> {
  if (s.empty()) {
    return {};
  }
  std::vector<std::string> tokens;
  size_t pos = 0;
  std::string token;
  while ((pos = s.find(delimiter)) != std::string::npos) {
    token = s.substr(0, pos);
    /* Leading whitespace */
    token = token.erase(0, token.find_first_not_of(" \t\n\r\f\v"));
    /* Trailing whitespace */
    token = token.erase(token.find_last_not_of(" \t\n\r\f\v") + 1);
    /*
     * Push the token to the pack of the string.
     * This token is the value between the delimiter, after being stripped of
     * outer spaces.
     */
    tokens.push_back(token);
    /* Remove the token + the delimiter, effectively, from the string */
    s.erase(0, pos + delimiter.length());
  }
  /* Add the rest of the string to the vector. */
  tokens.push_back(s);

  return tokens;
}

auto split_whitespace(const std::string& input) -> std::vector<std::string> {
  std::istringstream stream(input);
  std::vector<std::string> tokens;
  std::string token;

  while (stream >> token) {
    tokens.push_back(token);
  }

  return tokens;
}

auto split_to_char_vec(const std::string& s) -> std::vector<char> {
  if (s.empty()) {
    return {};
  }
  std::vector<char> output = {};
  for (int i = 0; std::cmp_less(i, s.length()); i++) {
    output.emplace_back(s[i]);
  }
  return output;
}
