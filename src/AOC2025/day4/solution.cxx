#include "solution.h"

#include "src/filereader.h"
#include <string>
#include <utility>
#include <vector>

auto parse_content(const std::vector<std::string> &content)
    -> std::vector<std::vector<char>> {
  std::vector<std::vector<char>> output = {};
  for (const std::string &s : content) {
    std::vector<char> cs = {};
    for (char c : s) {
      cs.emplace_back(c);
    }
    output.emplace_back(cs);
  }
  return output;
}

auto check_around(
    const std::vector<std::vector<char>> &papers,
    int y,
    int x
) -> bool {
  // Bounds of the box to check. Adjusted based on papers.
  // Papers should be a 2D array-ish vector thing, so this works.
  // I would prefer it be an actual array to guarantee it, but
  // C++ doesn't play super nice with arrays in params/returns.
  int count = 0;
  int startX = x - 1;
  int startY = y - 1;
  int endX = x + 1;
  int endY = y + 1;
  if (y == 0) startY += 1;
  if (std::cmp_equal(y, papers.size() - 1)) endY -= 1;
  if (x == 0) startX += 1;
  if (std::cmp_equal(x, papers.size() - 1)) endX -= 1;
  for (int j = startY; j <= endY; j++) {
    for (int i = startX; i <= endX; i++) {
      if (i == x && j == y) continue;
      if (papers[j][i] == '@') count++;
    }
  }
  return count < 4;
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  for (int i = 0; std::cmp_less(i, parsed_content.size()); i++) {
    const std::vector<char> &chars = parsed_content[i];
    for (int j = 0; std::cmp_less(j, chars.size()); j++) {
      if (parsed_content[i][j] == '.') continue;
      if (check_around(parsed_content, i, j)) result++;
    }
  }
  return result;
}

auto solutionV2(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  int removed = -1;
  do {
    std::vector<std::pair<int, int>> to_remove = {};
    if (removed == 0) break;
    removed = 0;
    for (int i = 0; std::cmp_less(i, parsed_content.size()); i++) {
      const std::vector<char> &chars = parsed_content[i];
      for (int j = 0; std::cmp_less(j, chars.size()); j++) {
        if (parsed_content[i][j] == '.' || parsed_content[i][j] == 'x')
          continue;
        if (check_around(parsed_content, i, j)) {
          result++;
          removed++;
          to_remove.emplace_back(i, j);
        }
      }
    }
    for (auto p : to_remove) {
      parsed_content[p.first][p.second] = 'x';
    }
  } while (true);

  return result;
}
