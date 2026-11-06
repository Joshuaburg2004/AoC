#include <fstream>
#include <iostream>
#include <stdlib.h>
#include <string>
#include <unistd.h>
#include <vector>

auto read_file(const std::string &filename) -> std::vector<std::string> {
  std::ifstream f(filename);

  if (!f) {
    std::println(std::cerr, "File could not be opened: {0}", filename);
    return {};
  }

  std::vector<std::string> lines;
  std::string line;

  while (getline(f, line)) {
    lines.push_back(line);
  }

  return lines;
}
