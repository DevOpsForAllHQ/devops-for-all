#!/usr/bin/env bash
# fn-local.sh: who can change a variable?
name="Sara"

change_local() {
  local name="Lina"
  echo "inside: $name"
}
change_global() {
  name="Max"
}

change_local
echo "after change_local: $name"
change_global
echo "after change_global: $name"
