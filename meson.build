project(
  'AdventOfCode',
  'cpp',
  version : '0.1',
  meson_version : '>= 1.3.0',
  default_options : ['warning_level=3', 'cpp_std=c++23'],
)

dependencies = [
]

sources = [
  'src/main.cxx',
  'src/filereader.cxx', 
  'src/strfunc.cxx',
  'src/AOC2025/day1/solution.cxx',
  'src/AOC2025/day2/solution.cxx',
  'src/AOC2025/day3/solution.cxx',
]

exe = executable(
  'AdventOfCode',
  sources,
  install : true,
  dependencies : dependencies,
)

test('basic', exe)

configure_file(input : '.clang-format',
               output : '.clang-format',
	       copy: true)
run_target('format',
  command : ['clang-format','-i','-style=file',sources])

regex = '^((?!(third_party|tests|benchmarks|gtest|external|subprojects)).)*$'
# This adds clang tidy support
configure_file(input : '.clang-tidy',
               output : '.clang-tidy',
               copy : true)
run_target('tidy',
  command : ['run-clang-tidy','-fix', '-j' , '8', 'files', regex ,'-format', '-p='+ meson.project_build_root()])
