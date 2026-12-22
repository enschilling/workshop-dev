#!/bin/bash
# cloud-init invokes this once, after creating the unprivileged learner (VPS only).
set -euo pipefail
umask 022
export PATH=/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
source /etc/os-release
[[ $(uname -m) == x86_64 && $ID == ol && $VERSION_ID == 9* ]]
dnf -y install python3.12 python3.12-pip nfs-utils tar xz
python3.12 -m venv /opt/oci-cli
/opt/oci-cli/bin/pip install --disable-pip-version-check --no-cache-dir oci-cli==3.99.0
ln -sfn /opt/oci-cli/bin/oci /usr/local/bin/oci

# Install the NFS client before trying the export. Persist its mount for service restarts.
mkdir -p /mnt/asterion
entry="$1 /mnt/asterion nfs nfsvers=3,hard,_netdev,nosuid,nodev,noexec,$2 0 0"
grep -Fqx "$entry" /etc/fstab || echo "$entry" >> /etc/fstab
systemctl daemon-reload
mountpoint -q /mnt/asterion || mount /mnt/asterion
[[ $(findmnt -n -o SOURCE -M /mnt/asterion) == "$1" ]]
findmnt -n -o OPTIONS -M /mnt/asterion | grep -Eq "(^|,)$2(,|$)"

stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
# A newly created dynamic group can take time to authorize the instance principal.
for attempt in {1..30}; do
    if oci os object get --auth instance_principal --region "$3" -ns "$4" -bn "$5" \
          --name "$6" --file "$stage/app.zip" --no-retry; then
        break
    fi
    sleep 20
done
echo "$7  $stage/app.zip" | sha256sum -c -
python3.12 -m zipfile -e "$stage/app.zip" "$stage"
test -f "$stage/asterion-launch/requirements.txt"
test -f "$stage/asterion-launch/tech-trek/trek.py"
test ! -e /opt/asterion
mv "$stage/asterion-launch" /opt/asterion
restorecon -RF /opt/asterion /usr/local/bin /usr/local/sbin
/usr/local/sbin/install-role
touch /etc/asterion/ready
