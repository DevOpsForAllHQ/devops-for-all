#!/usr/bin/env bash
# envinfo.sh: one answer per environment
case "$1" in
  prod|production)
    echo "production: be careful"
    ;;
  staging)
    echo "staging: safe to test"
    ;;
  dev*)
    echo "development: break things"
    ;;
  *)
    echo "Usage: $0 prod|staging|dev" >&2
    exit 1
    ;;
esac
