#!/usr/bin/env bash
# need.sh: a required argument, an optional setting
target="${1:?Usage: need.sh TARGET}"
keep="${KEEP:-7}"
echo "Backing up $target, keeping $keep copies"
