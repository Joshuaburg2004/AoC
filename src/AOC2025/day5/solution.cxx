#include "solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <string>
#include <utility>
#include <vector>

auto parse_content(const std::vector<std::string> &content) -> std::pair<
    std::vector<std::pair<
        int,
        int>>,
    std::vector<int>> {
  bool ints = false;
  std::vector<std::pair<int, int>> ranges = {};
  std::vector<int> ingredients = {};
  for (auto &line : content) {
    if (line.empty()) {
      ints = true;
      continue;
    }
    if (!ints) {
      auto range = split(line, "-");
      auto x = stol(range[0]);
      auto y = stol(range[1]);
      ranges.emplace_back(x, y);
    } else {
      auto num = stol(line);
      ingredients.emplace_back(num);
    }
  }
  return {ranges, ingredients};
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  // auto parsed_content = parse_content(content);
  return result;
}

auto solutionV2(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  // auto parsed_content = parse_content(content);
  return result;
}
