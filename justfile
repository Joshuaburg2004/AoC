run *argv:
    ./builddir/AdventOfCode {{ argv }}
build:
    meson compile -C builddir
setup:
    meson setup --reconfigure builddir
map: (run "visualisation")
messages: (run "messages")
debug: (run "messages debug")
test target='all':
    meson test -C builddir --setup={{ target }}
performance: (test "performance")
unit: (test "unit")
