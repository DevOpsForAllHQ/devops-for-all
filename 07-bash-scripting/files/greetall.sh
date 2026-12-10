#!/usr/bin/env bash
# greetall.sh: greet every argument
for name in "$@"; do
  echo "Hello, $name"
done
