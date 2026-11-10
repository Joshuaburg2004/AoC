#include "solution.h"

#include "src/filereader.h"
#include "src/strfunc.h"
#include <string>
#include <utility>
#include <vector>

auto handle_equation(
    const std::string &symbol,
    const std::vector<long> &argv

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

auto parse_content(const std::vector<std::string> &content)
    -> std::vector<std::vector<std::string>> {
  std::vector<std::vector<std::string>> output = {};
  for (auto &line : content) {
    auto vec = split_whitespace(line);
    output.push_back(vec);
  }
  return output;
}

auto solution(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  auto parsed_content = parse_content(content);
  for (int i = 0; std::cmp_less(i, parsed_content[0].size()); i++) {
    result += handle_equation(
        parsed_content[4][i], {
                                  std::stol(parsed_content[0][i]),
                                  std::stol(parsed_content[1][i]),
                                  std::stol(parsed_content[2][i]),
                                  std::stol(parsed_content[3][i]),
                              }

    );
  }
  return result;
}

auto solutionV2(const std::string &filename) -> long {
  long result = 0;
  auto content = read_file(filename);
  // auto parsed_content = parse_content(content);
  return result;
}
