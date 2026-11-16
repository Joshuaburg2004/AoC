#include "src/solution.h"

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

auto solutionV2(
    const std::string &filename,
    bool debug
) -> int {
  long long curr = 50;
  long long ans = 0;

  std::vector<std::string> lines = read_file(filename);
  for (std::string command : lines) {
    long long num = stoll(command.substr(1));
    if (command[0] == 'L') {
      int cost = (curr == 0 ? 100 : curr);
      if (num >= cost) {
        ans++;
        num -= cost;
        curr = ((-num % 100) + 100) % 100;
        ans += num / 100;
      } else {
        curr = (curr - num + 100) % 100;
      }
    } else {
      int next = (curr + num) % 100;
      int rest = 100 - curr;
      if (num >= rest) {
        ans++;
        num -= rest;
        ans += num / 100;
      }
      curr = next;
    }
  }
  return ans;
}
