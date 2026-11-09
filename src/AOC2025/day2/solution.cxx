#include "solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <string>
#include <utility>
#include <vector>
auto format_input(std::string *input) -> std::vector<std::pair<
    long,
    long>> {
  std::vector<std::pair<long, long>> output = {};
  auto line = split(*input, ",");
  for (const auto &range : line) {
    auto nums = split(range, "-");
    long x = stol(nums[0]);
    long y = stol(nums[1]);

    output.emplace_back(x, y);
  }
  return output;
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto formatted_input = format_input(content.data());
  for (const auto &[x, y] : formatted_input) {
    for (long i = x; i <= y; i++) {
      std::string str_i = std::to_string(i);
      if (str_i.length() % 2 == 0) {
        std::size_t half = str_i.length() / 2;

        if (str_i.substr(0, half) == str_i.substr(half)) {
          result += i;
        }
      }
    }
  }
  return result;
}

auto solutionV2(const std::string &filename) -> long long {
  const auto ranges = format_input(read_file(filename).data());
  long long invalid_ids = 0;

  for (const auto &[start, end] : ranges) {
    for (long long num = start; num <= end; ++num) {
      const std::string value = std::to_string(num);
      const std::size_t length = value.length();

      for (std::size_t patternLength = length / 2; patternLength >= 1;
           --patternLength) {
        if (length % patternLength != 0) {
          continue;
        }

        bool repeats = true;
        for (std::size_t i = patternLength; i < length; ++i) {
          if (value[i] != value[i % patternLength]) {
            repeats = false;
            break;
          }
        }

        if (repeats) {
          invalid_ids += num;
          break;
        }
      }
    }
  }

  return invalid_ids;
}
