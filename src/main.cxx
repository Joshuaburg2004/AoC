#define PROJECT_NAME "AdventOfCode"
#include "solution.h"
#include <print>
int main() {
  string filename = "src/AOC2026/day1/test_input.txt";
  println("{0}", solution(filename));
  println("{0}", solutionV2(filename));
  return 0;
}
