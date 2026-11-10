#include "solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <print>
#include <string>
#include <utility>
#include <vector>

auto char_to_int_vec(const std::vector<char> &chars) -> std::vector<int> {
  std::vector<int> ints;
  ints.reserve(chars.size());
  for (const char c : chars) {
    ints.push_back(c - '0');
  }
  return ints;
}

// returns the position of the largest int.
auto max_vec(
    std::vector<int> &ints,
    int to_pos = -1,
    int from_pos = 0
) -> int {
  if (to_pos < 0) to_pos = ints.size() + to_pos;
  if (ints.empty() || ints.size() == 1) return 0;
  if (from_pos == to_pos) return from_pos;
  if (std::cmp_greater(to_pos, ints.size()) ||
      std::cmp_greater(from_pos, ints.size()) || from_pos > to_pos)
    return -1;
  int max = 0;
  int max_pos = 0;
  for (int i = from_pos; i <= to_pos; i++) {
    if (ints[i] > max) {
      max = ints[i];
      max_pos = i;
    }
  }
  return max_pos;
}

auto joltage_line(
    std::vector<int> &ints,
    int amount = 2
) -> long long {
  long long joltage = 0;
  int start = 0;
  std::string output;
  for (int i = 0; i < amount; i++) {
    start = max_vec(ints, -(amount - i), start);
    output += std::to_string(ints[start]);
    start++;
  }
  joltage = std::stol(output);
  return joltage;
}

auto parse_content(const std::vector<std::string> &content)
    -> std::vector<std::vector<int>> {
  std::vector<std::vector<int>> output = {};
  for (const auto &line : content) {
    auto chars = split_to_char_vec(line);
    auto ints = char_to_int_vec(chars);
    output.emplace_back(ints);
  }
  return output;
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  for (auto vec : parsed_content) {
    result += joltage_line(vec);
  }
  return result;
}

auto solutionV2(const std::string &filename) -> long long {
  long long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  for (auto vec : parsed_content) {
    result += joltage_line(vec, 12);
  }
  return result;
}
