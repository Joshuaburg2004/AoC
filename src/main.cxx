#define PROJECT_NAME "AdventOfCode"
#include "solution.h"
#include <print>
int main() {
  string filename = "src/AOC2025/day8/test_input.txt";
  println("{0}", solution(filename));
  println("{0}", solutionV2(filename));
  return 0;
}
