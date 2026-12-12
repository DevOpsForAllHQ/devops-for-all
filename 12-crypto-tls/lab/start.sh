#!/bin/sh
# Container entry: devbox runs nginx; the laptop runs the login loop.
if [ "$(hostname)" = laptop ]; then exec /usr/local/bin/laptop.sh; fi
nginx
exec sleep infinity
