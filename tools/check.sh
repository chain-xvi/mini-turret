#!/bin/sh
set -eu
python3 -m unittest discover -s tests
python3 site/build.py
testbin=$(mktemp)
trap 'rm -f "$testbin"' EXIT
c++ -std=c++11 -Wall -Wextra -Werror tests/tracker.cpp -o "$testbin"
"$testbin"
node tests/worker.mjs
