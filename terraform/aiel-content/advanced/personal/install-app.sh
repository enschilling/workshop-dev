#!/usr/bin/env bash
# Run only on a fresh private app node, after the common cloud-init bootstrap.
set -Eeuo pipefail
trap 'printf "Asterion app install failed at line %s. Keep ingress closed.\n" "$LINENO" >&2' ERR
umask 022
source /etc/os-release
[[ $EUID == 0 && $ID == ol && $VERSION_ID == 9* && $(uname -m) == x86_64 ]]
cd /opt/asterion
for item in requirements.txt gateway/compose.yaml gateway/Dockerfile gateway/__init__.py \
            gateway/bootstrap.py journey_web.py workshop_config.py /etc/asterion/models.json \
            /etc/asterion/runtime.json /usr/local/sbin/asterion-gateway /usr/local/sbin/asterion-service; do
    test -s "$item"
done
mountpoint -q /mnt/asterion
findmnt -n -M /mnt/asterion -t nfs -O rw >/dev/null
getent group asterion >/dev/null || groupadd -g 1001 asterion
id asterion >/dev/null 2>&1 || useradd -M -u 1001 -g asterion -d /nonexistent -s /sbin/nologin asterion
[[ $(id -u asterion) == 1001 && $(id -G asterion) == 1001 ]]
chown asterion:asterion /mnt/asterion
chmod 0700 /mnt/asterion
chown root:asterion /etc/asterion /etc/asterion/runtime.json
chmod 0750 /etc/asterion
chmod 0640 /etc/asterion/runtime.json
chmod 0600 /etc/asterion/models.json
runuser -u asterion -- test -w /mnt/asterion

dnf -y install python3.12 python3.12-pip nginx policycoreutils-python-utils gnupg2 dnf-plugins-core
python3.12 -m venv /opt/asterion/venv
venv/bin/python -m pip install --disable-pip-version-check --timeout 45 -r requirements.txt
venv/bin/python -m pip check
runuser -u asterion -- venv/bin/python -B -c 'import journey_web, workshop_config'

# Verify the vendor signing key before any unattended Docker package transaction.
repo=https://download.docker.com/linux/oracle
curl --fail --silent --show-error --retry 3 --max-time 60 "$repo/gpg" -o /etc/pki/rpm-gpg/asterion-docker
key=/etc/pki/rpm-gpg/asterion-docker
fp=$(gpg --batch --show-keys --with-colons "$key" | awk -F: '$1=="pub"{primary=1} primary && $1=="fpr"{print $10;primary=0}')
[[ "$fp" == 060A61C51B558A7F742B77AAC52FEB6B621E9F35 ]]
rpm --import "$key"
cat >/etc/yum.repos.d/asterion-docker.repo <<EOF
[asterion-docker]
name=Docker CE for Oracle Linux 9
baseurl=$repo/9/x86_64/stable
enabled=1
gpgcheck=1
gpgkey=file://$key
EOF
dnf -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
docker compose version
(
    cd gateway
    # Compose validates runtime bindings even for build/pull. No real secrets are needed here.
    export POSTGRES_PASSWORD=unused DATABASE_URL=unused LITELLM_MASTER_KEY=unused
    export LITELLM_SALT_KEY=unused UI_USERNAME=unused UI_PASSWORD=unused
    timeout 10m docker compose -p asterion pull db
    timeout 30m docker compose -p asterion build --pull gateway
)

# WMS terminates TLS. Only the gateway API listener is reachable from WMS.
# The upstream administration console stays on loopback, behind a separate tunnel.
cat >/etc/nginx/asterion.conf <<'NGINX'
user nginx;
worker_processes auto;
events { worker_connections 512; }
http {
    access_log off;
    server_tokens off;
    server {
        listen 8081;
        client_max_body_size 4m;
        proxy_read_timeout 95s;
        proxy_set_header Host $host;
        proxy_set_header Authorization $http_authorization;
        proxy_set_header Cookie "";
        location = /v1/chat/completions {
            limit_except POST { deny all; }
            proxy_pass http://127.0.0.1:4000/v1/chat/completions;
        }
        location = /model/info {
            limit_except GET { deny all; }
            proxy_pass http://127.0.0.1:4000/model/info;
        }
        location = /v1/models {
            limit_except GET { deny all; }
            proxy_pass http://127.0.0.1:4000/v1/models;
        }
        location / { return 404; }
    }
}
NGINX
cat >/etc/systemd/system/asterion-proxy.service <<'UNIT'
[Unit]
Description=Asterion restricted LiteLLM API proxy
After=network-online.target asterion-gateway.service
Requires=asterion-gateway.service
[Service]
ExecStartPre=/usr/sbin/nginx -t -c /etc/nginx/asterion.conf
ExecStart=/usr/sbin/nginx -c /etc/nginx/asterion.conf -g "daemon off;"
Restart=on-failure
RestartSec=10
[Install]
WantedBy=multi-user.target
UNIT
if selinuxenabled; then
    semanage port -a -t http_port_t -p tcp 8081 2>/dev/null || semanage port -m -t http_port_t -p tcp 8081
    setsebool -P httpd_can_network_connect on
    restorecon /etc/nginx/asterion.conf /etc/systemd/system/asterion*.service
fi
systemctl daemon-reload
systemctl enable --now asterion-gateway.service asterion.service asterion-proxy.service
curl -fsS --retry 30 --retry-connrefused --retry-delay 3 --max-time 10 \
    http://127.0.0.1:8080/api/workshop | venv/bin/python -c 'import sys,json; assert json.load(sys.stdin)["preview"] is False'
[[ $(curl -sS -o /dev/null -w '%{http_code}' --max-time 10 http://127.0.0.1:8081/ui) == 404 ]]
[[ $(curl -sS -o /dev/null -w '%{http_code}' --max-time 10 http://127.0.0.1:8081/v1/models) =~ ^40[13]$ ]]
if systemctl is-active --quiet firewalld; then
    for port in 8080/tcp 8081/tcp; do
        firewall-cmd --permanent --add-port="$port"
        firewall-cmd --add-port="$port"
    done
fi
echo "Asterion ready for private WMS routing and live evidence checks."
