#!/usr/bin/env bash
# setup.sh: turn a fresh Ubuntu server into a ready one
set -euo pipefail

APP=myapp
APP_PORT=8080
DEPLOY_USER=deploy

if [[ $EUID -ne 0 ]]; then
  echo "Run as root: sudo $0" >&2
  exit 1
fi

log() { echo "==> $*"; }

# 1. Deploy user
log "Creating user $DEPLOY_USER"
id "$DEPLOY_USER" &>/dev/null || useradd -m -s /bin/bash "$DEPLOY_USER"

# 2. Packages (a fresh VM may still be updating: retry, then wait)
log "Installing packages"
export DEBIAN_FRONTEND=noninteractive
for i in {1..24}; do
  apt-get update -q && break
  [[ $i -eq 24 ]] && exit 1
  sleep 5
done
apt-get -o DPkg::Lock::Timeout=120 install -y -q \
  curl ufw fail2ban python3 python3-systemd

# 3. Firewall + fail2ban
log "Configuring firewall"
ufw default deny incoming
ufw default allow outgoing
ufw limit OpenSSH
ufw allow "$APP_PORT/tcp"
ufw --force enable

cat > /etc/fail2ban/jail.local <<'EOF'
[sshd]
enabled  = true
backend  = systemd
maxretry = 5
findtime = 10m
bantime  = 1h
EOF
systemctl restart fail2ban

# 4. App + systemd service
log "Installing $APP service"
id "$APP" &>/dev/null || useradd --system --no-create-home --shell /usr/sbin/nologin "$APP"
mkdir -p "/srv/$APP"
echo "<h1>$APP is running</h1>" > "/srv/$APP/index.html"

cat > "/etc/systemd/system/$APP.service" <<EOF
[Unit]
Description=$APP web server
Wants=network-online.target
After=network-online.target

[Service]
User=$APP
ExecStart=/usr/bin/python3 -m http.server $APP_PORT --directory /srv/$APP
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable "$APP"
systemctl restart "$APP"

# 5. Health check every 5 minutes
log "Adding health check"
cat > /usr/local/bin/healthcheck.sh <<'EOF'
#!/usr/bin/env bash
# usage: healthcheck.sh SERVICE PORT
if ! curl -fsS --max-time 5 "http://localhost:$2/" > /dev/null; then
  echo "$(date -Is) $1 is down, restarting"
  systemctl restart "$1"
fi
EOF
chmod +x /usr/local/bin/healthcheck.sh
echo "*/5 * * * * root /usr/local/bin/healthcheck.sh $APP $APP_PORT >> /var/log/healthcheck.log 2>&1" > "/etc/cron.d/$APP-health"
chmod 644 "/etc/cron.d/$APP-health"

log "Done. Try: curl http://localhost:$APP_PORT"
