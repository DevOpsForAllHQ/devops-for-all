#!/usr/bin/env bash
# Lab setup for the scripting videos. Run ONCE as root while the image is built
# (see the Dockerfile next to this file). Nothing here is shown in the video.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"

# the fixed, fictional web log (world-readable, owned by root)
install -d -m 755 /var/log/coffee
install -m 644 "$here/access.log" /var/log/coffee/access.log

# the demo API (start it yourself after docker run: see the README)
install -d -m 755 /opt/coffee
install -m 755 "$here/coffee_api.py" /opt/coffee/coffee_api.py

# Sara's copy of the coffee-shop site
install -d -o sara -g sara -m 775 /home/sara/site /home/sara/site/images
for f in index.html menu.txt hours.txt notes.txt style.css; do
  install -o sara -g sara -m 664 "$here/site/$f" "/home/sara/site/$f"
done
for f in logo.svg cup.svg; do
  install -o sara -g sara -m 664 "$here/site/images/$f" "/home/sara/site/images/$f"
done

# Keep a copy of the prepared homes. Only needed if you run the container with an empty
# --tmpfs /home (as the video did): then copy it back with  cp -a /opt/home.skel/. /home/
# (Sara's home keeps Ubuntu's default mode 750: she opens it herself, on screen, in chapter 10.)
cp -a /home /opt/home.skel
