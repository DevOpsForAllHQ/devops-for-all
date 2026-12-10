#!/usr/bin/env bash
# uselib.sh: use the shared helpers
source "$HOME/scripts/lib.sh"

log "starting"
[[ -d "$HOME/site" ]] || die "site folder is missing"
log "site folder found"
[[ -d "$HOME/shop" ]] || die "shop folder is missing"
log "this line never runs"
