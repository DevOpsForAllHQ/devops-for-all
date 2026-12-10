#!/usr/bin/env bash
# template.sh: one line that says what this script does
set -euo pipefail

usage() {
  echo "Usage: $0 TARGET" >&2
  exit 2
}
log() {
  echo "$(date '+%F %T') $*"
}

main() {
  [[ $# -eq 1 ]] || usage
  local target="$1"
  log "working on $target"
}
main "$@"
