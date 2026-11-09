#include "solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <string>
#include <utility>
#include <vector>

auto char_to_int_vec(const std::vector<char> &chars) -> std::vector<int> {
  std::vector<int> ints;
  ints.reserve(chars.size());
  for (const char c : chars) {
    ints.push_back(static_cast<int>(c));
  }
  return ints;
}

// returns the position of the largest int.
auto max_vec(
    std::vector<int> &ints,
    int to_pos = -1,
    int from_pos = 0
) -> int {
  if (ints.empty() || ints.size() == 1) return 0;
  if (from_pos == to_pos) return from_pos;
  if (std::cmp_greater(to_pos, ints.size()) ||
      std::cmp_greater(from_pos, ints.size()) ||
      (from_pos > to_pos && to_pos != -1))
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

auto parse_content(const std::vector<std::string> &content)
    -> std::vector<std::vector<int>> {
  std::vector<std::vector<int>> output = {};
  for (const auto &line : content) {
    auto ints = char_to_int_vec(split_to_char_vec(line));
  }
  return output;
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  read_file(filename);
  return result;
}

auto solutionV2(const std::string &filename) -> long {
  long result = 0;
  return result;
}
