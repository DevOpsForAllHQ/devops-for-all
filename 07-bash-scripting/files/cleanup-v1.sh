#!/usr/bin/env bash
# cleanup.sh: delete temporary files from the cache
cd "$HOME/cache"
echo "Cleaning in: $(pwd)"
rm -f ./*.tmp
echo "Done"
