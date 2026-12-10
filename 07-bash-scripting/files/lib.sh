#!/usr/bin/env bash
# lib.sh: helpers shared by Sara's scripts
log() {
  echo "$(date '+%F %T') $*"
}

die() {
  log "ERROR: $*" >&2
  exit 1
}
