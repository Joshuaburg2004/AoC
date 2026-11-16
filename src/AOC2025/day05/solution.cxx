#include "src/solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <algorithm>
#include <string>
#include <utility>
#include <vector>

auto parse_content(const std::vector<std::string> &content) -> std::pair<
    std::vector<std::pair<
        long,
        long>>,
    std::vector<long>> {
  bool ints = false;
  std::vector<std::pair<long, long>> ranges = {};
  std::vector<long> ingredients = {};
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
  std::ranges::sort(ranges);
  return {ranges, ingredients};
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto [ranges, ingredients] = parse_content(content);
  for (auto ingredient : ingredients) {
    if (std::ranges::any_of(ranges, [ingredient](const auto &range) {
          return (ingredient >= range.first && ingredient <= range.second);
        }))
      result++;
  }
  return result;
}

auto solutionV2(const std::string &filename) -> long {
  auto content = read_file(filename);
  auto [ranges, ingredients] = parse_content(content);

  for (auto &[start, end] : ranges) {
    if (start > end) std::swap(start, end);
  }

  std::ranges::sort(ranges);

  long total = 0;
  long start = ranges[0].first;
  long end = ranges[0].second;

  for (std::size_t i = 1; i < ranges.size(); ++i) {
    auto [nextStart, nextEnd] = ranges[i];

    if (nextStart <= end) {
      // Overlapping range: extend the current range if needed.
      end = std::max(end, nextEnd);
    } else {
      total += end - start + 1;
      start = nextStart;
      end = nextEnd;
    }
  }

  total += end - start + 1;
  return total;
}
