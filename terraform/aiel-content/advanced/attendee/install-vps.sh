#!/bin/bash
set -euo pipefail
umask 022
[[ $(id -u learner) == 1001 ]]
[[ $(id -Gn learner) == learner ]]
dnf -y install nano git
stage=$(mktemp -d)
trap 'rm -rf -- "$stage"' EXIT
archive=node-v24.24.0-linux-x64.tar.xz
curl -fsSL --retry 5 "https://nodejs.org/dist/v24.24.0/$archive" -o "$stage/$archive"
echo "e18f625c59096773a08eabc889e41a9b44a265478ca3ad36441b66f8216dde17  $stage/$archive" | sha256sum -c -
tar -xJf "$stage/$archive" -C /usr/local --strip-components=1 --no-same-owner
python3.12 -m venv /opt/trek
/opt/trek/bin/pip install --no-cache-dir -r /opt/asterion/requirements.txt
# Invoke the virtual environment by its real path so Python locates pyvenv.cfg.
cat > "$stage/python" <<'PYTHON'
#!/bin/sh
exec /opt/trek/bin/python "$@"
PYTHON
install -m 0755 "$stage/python" /usr/local/bin/python
restorecon -RF /usr/local /opt/trek

# Never run learner-writable code as root.
runuser -u learner -- bash -ec '
    umask 077
    cd /home/learner
    cp -R /opt/asterion asterion-launch
    cd asterion-launch
    mkdir -p state
    /usr/local/bin/oci --version
    /usr/local/bin/python tech-trek/test_review.py
    /usr/local/bin/node --test tech-trek/baseline.test.mjs tech-trek/economics.test.mjs
'
