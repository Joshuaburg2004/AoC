#include "solution.h"

#include "src/filereader.h"
#include <cmath>
#include <print>
#include <vector>
auto solution(
    const std::string &filename,
    bool debug
) -> int {
  int running_total = 50;
  int num_zeroes = 0;
  std::vector<std::string> lines = read_file(filename);
  for (std::string &line : lines) {
    if (line.starts_with('R')) {
      running_total = (running_total + stol(line.substr(1))) % 100;
    } else if (line.starts_with('L')) {
      running_total =
          static_cast<int>(floor(running_total - stol(line.substr(1)))) % 100;
    }
    if (running_total == 0) {
      num_zeroes += 1;
    }
    if (debug) std::println(", {0}, ", running_total);
  }
  return num_zeroes;
}
