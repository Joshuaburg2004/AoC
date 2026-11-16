#include "src/solution.h"

#include "src/filereader.h"
#include <algorithm>
#include <numeric>
#include <string>
#include <utility>
#include <vector>

auto splitter(const vector<string> &content) -> int {
  vector<int> lines_pos = {};
  vector<int> split_pos = {};
  int splits = 0;
  vector<int> beams = {};
  for (auto _ : content[0]) {
    beams.emplace_back(0);
  }
  for (auto &line : content) {
    if (line.contains('S')) {
      auto p = line.find('S');
      lines_pos.emplace_back(p);
      beams[p] += 1;
    } else {
      long pos = -1;
      while (cmp_not_equal((pos = line.find('^', pos + 1)), string::npos) &&
             cmp_not_equal(pos, -1)) {
        if (ranges::find(lines_pos, pos) != lines_pos.end()) {
          split_pos.emplace_back(pos);
          lines_pos.erase(ranges::find(lines_pos, pos));
        }
      }
      if (!split_pos.empty()) {
        auto old_lines_pos = lines_pos;
        for (auto position : split_pos) {
          lines_pos.emplace_back(position - 1);
          lines_pos.emplace_back(position + 1);
          beams[position - 1] += 1;
          beams[position + 1] += 1;
        }
        splits += split_pos.size();
      }
      split_pos.clear();
    }
  }
  return reduce(beams.begin(), beams.end());
}

auto parse_content(const vector<string> &content) -> int {
  return splitter(content);
}

auto solution(const string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  result = parsed_content;
  return result;
}

auto solutionV2(const string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  result = parse_content(content);
  return result;
}
