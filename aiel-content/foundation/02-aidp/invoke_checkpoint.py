"""Invoke the deployed AIDP Chat endpoint in a private Foundation checkpoint."""

import argparse
import json
import sys
import uuid
from pathlib import Path
from urllib.parse import urlsplit


QUESTION = (
    "For Asterion Design B, which bracket and physical checks should we plan "
    "for, and which document defines the checks? Cite the document."
)


def load_endpoint(checkpoint):
    endpoint = json.loads(checkpoint.read_text(encoding="utf-8-sig"))["foundation"]["endpoint"]
    if not isinstance(endpoint, str):
        raise ValueError("The checkpoint endpoint must be a string.")
    url = urlsplit(endpoint)
    host = url.hostname or ""
    if (
        url.scheme != "https"
        or not host.endswith(".oraclecloud.com")
        or not url.path
        or url.username
        or url.password
        or url.port not in (None, 443)
        or url.query
        or url.fragment
    ):
        raise ValueError("Save the unsigned Oracle Cloud HTTPS Chat URL from Workbench Details.")
    return endpoint


def make_request_body():
    return {
        "isStreamEnabled": False,
        "sessionKey": str(uuid.uuid4()),
        "trace": False,
        "input": [{"role": "User", "content": [{"type": "INPUT_TEXT", "text": QUESTION}]}],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--profile", required=True, help="Assigned OCI config profile name")
    parser.add_argument("--auth", choices=("security_token", "api_key"), default="security_token")
    args = parser.parse_args()

    try:
        endpoint = load_endpoint(args.checkpoint)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"Could not use the saved endpoint ({type(error).__name__}).\n")

    try:
        import oci
        import requests
    except ImportError:
        parser.exit(2, "The authenticated client requires the oci and requests packages.\n")

    try:
        config = oci.config.from_file(profile_name=args.profile)
        if args.auth == "security_token":
            token = Path(config["security_token_file"]).expanduser().read_text().strip()
            key = oci.signer.load_private_key_from_file(
                config["key_file"], pass_phrase=config.get("pass_phrase")
            )
            signer = oci.auth.signers.SecurityTokenSigner(token, key)
        else:
            signer = oci.signer.Signer(
                config["tenancy"],
                config["user"],
                config["fingerprint"],
                private_key_file_location=config["key_file"],
                pass_phrase=config.get("pass_phrase"),
            )
    except (KeyError, OSError, ValueError, oci.exceptions.ConfigFileNotFound,
            oci.exceptions.ProfileNotFound, oci.exceptions.InvalidPrivateKey) as error:
        parser.exit(2, f"Could not load assigned OCI authentication ({type(error).__name__}).\n")

    try:
        response = requests.post(
            endpoint, json=make_request_body(), auth=signer, timeout=(10, 120),
            allow_redirects=False,
        )
    except requests.RequestException as error:
        parser.exit(1, f"Endpoint transport failed ({type(error).__name__}).\n")

    print(f"HTTP {response.status_code}", file=sys.stderr)
    request_id = response.headers.get("opc-request-id")
    if request_id:
        print(f"OCI request ID {request_id}", file=sys.stderr)
    if not 200 <= response.status_code < 300:
        return 1
    print(response.text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
