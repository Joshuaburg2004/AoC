#include "src/solution.h"

#include <print>

#pragma once
#include "src/filereader.h"
#include "src/strfunc.h"
#include <algorithm>
#include <string>
#include <utility>
#include <vector>
using namespace std;
auto handle_equation(
    const string &symbol,
    const vector<long> &argv

) -> long {
  long output;
  if (symbol == "*") {
    output = 1;
    for (auto l : argv) {
      output *= l;
    }
    return output;
  } else if (symbol == "+") {
    output = 0;
    for (auto l : argv) {
      output += l;
    }
    return output;
  } else {
    return -1;
  }
}

auto parse_content(const vector<string> &content) -> vector<vector<string>> {
  vector<vector<string>> output = {};
  for (auto &line : content) {
    auto vec = split_whitespace(line);
    output.push_back(vec);
  }
  return output;
}

auto parse_equation(const vector<vector<string>> &parsed_content)
    -> vector<pair<
        vector<long>,
        string>> {
  vector<pair<vector<long>, string>> to_return;
  for (int i = 0; cmp_less(i, parsed_content[0].size()); i++) {
    vector<string> nums = {};
    string sign;
    for (int j = 0; cmp_less(j, parsed_content.size()); j++) {
      if (j < 4) {
        nums.emplace_back(parsed_content[j][i]);
      } else {
        sign = parsed_content[j][i];
      }
    }
    string longest = *ranges::max_element(nums, {}, &string::size);
    vector<long> numbers = {};
    for (auto pos = static_cast<int>(longest.size()) - 1; pos >= 0; pos--) {
      string number;
      for (auto elem : nums) {
        if (elem == "*" || elem == "+") continue;
        if (cmp_less(pos, elem.size())) {
          number += elem[pos];
        }
      }
      strip(number);
      numbers.emplace_back(stol(number));
    }
    to_return.emplace_back(numbers, sign);
  }
  return to_return;
}

auto solution(const string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  for (int i = 0; cmp_less(i, parsed_content[0].size()); i++) {
    result += handle_equation(
        parsed_content[4][i], {
                                  stol(parsed_content[0][i]),
                                  stol(parsed_content[1][i]),
                                  stol(parsed_content[2][i]),
                                  stol(parsed_content[3][i]),
                              }
    );
  }
  return result;
}

auto solutionV2(const string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  auto parseder_content = parse_equation(parsed_content);
  for (const auto &c : parseder_content) {
    result += handle_equation(c.second, c.first);
  }
  return result;
}
