#!/usr/bin/env bash
# fn-return.sh: a status, and a result
has_menu() {
  [[ -f "$HOME/site/menu.txt" ]]
}
count_lines() {
  wc -l < "$1"
}

if has_menu; then
  lines=$(count_lines "$HOME/site/menu.txt")
  echo "The menu has $lines lines"
else
  echo "No menu found" >&2
  exit 1
fi
