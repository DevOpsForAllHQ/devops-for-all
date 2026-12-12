#!/bin/sh
# The "laptop": another machine on the network that logs in to shop.example every few seconds,
# once over plain HTTP and once over HTTPS. Fake user and fake password (lab only).
while :; do
  curl -s -o /dev/null -d 'user=sara&password=Sunflower-42' http://shop.example/login
  sleep 1
  curl -s -o /dev/null -d 'user=sara&password=Sunflower-42' https://shop.example/login
  sleep 2
done
