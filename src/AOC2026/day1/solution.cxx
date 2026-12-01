#include "src/solution.h"
#include "src/strfunc.h"
#include <algorithm>
#include <map>
#include <print>

auto cmp(pair<int, int> &a, pair<int, int> &b) -> bool {
  return a.second < b.second;
}

auto sorted(map<int, int> input) -> vector<pair<int, int>> {
  vector<pair<int, int>> A;
  A.reserve(input.size());
  for (auto &it : input) {
    A.emplace_back(it);
  }

  ranges::sort(A, cmp);
  return A;
}

auto solution(const string &filename) -> long {
  auto content = read_file(filename);
  auto input = str_to_int_vec(content);
  map<int, int> counters;
  for (auto i : input) {
    ++counters[i];
  }
  auto sorted_counters = sorted(counters);
  println("{0}, {1}, {2}", sorted_counters[0].first, sorted_counters[1].first,
          sorted_counters[2].first);
  return sorted_counters[0].first * sorted_counters[1].first *
         sorted_counters[2].first;
}

auto solutionV2(const string &filename) -> long { return 0; }
