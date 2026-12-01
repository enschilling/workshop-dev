# Lab 1: Prepare and Inspect the Environment

## Introduction

Your LiveLabs reservation provides a prepared VM and a personal app login. Connect from your computer, verify the runtime and find the controls you will use in Lab 2.

**Estimated Time:** 10 minutes

### Objectives

- Sign in to your assigned VM using its SSH private key.
- Verify the prepared services and locate the app controls.

### Prerequisites

- A ready LiveLabs reservation, a browser and an OpenSSH client on your computer.

## Task 1: Retrieve your key and connect to the VM

1. Open your reservation in LiveLabs. When the environment is ready, open its environment details. Keep that page open alongside the lab.
1. Find the SSH username, VM address and private key for your reservation. Use the provided download link to save the private key to your Downloads folder. If your reservation supplies the key as text, copy the entire block, including the BEGIN and END lines, into a plain-text file. Save it as `workshop.key`. In Windows Notepad select **All files** when saving so the name ends in `.key`. Keep this file on your computer.
1. Open **Windows Terminal** and select **PowerShell** on Windows. On macOS open **Terminal** from Applications → Utilities. On Linux open your terminal application. Run `ssh -V`. You should see an OpenSSH version.
1. In that **local terminal**, set the key path and restrict access to your account. Substitute the filename you downloaded. On macOS or Linux, run:

    ```bash
    KEY="$HOME/Downloads/workshop.key"
    chmod 600 "$KEY"
    ```

    On Windows, run these PowerShell commands:

    ```powershell
    $key = (Resolve-Path "$env:USERPROFILE\Downloads\workshop.key").Path
    $account = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
    icacls.exe "$key" /inheritance:r /grant:r "${account}:(R)"
    ```

1. Check the app access method in your environment details. For a supplied HTTPS app URL, use the first command below. For access through an SSH tunnel, use the second. Both work in PowerShell and in macOS/Linux terminals after the previous step (use `$KEY` in macOS/Linux). Replace `vm-user@vm-host` with the supplied username and address. Follow the reservation's command if it specifies a different port or forwarding destination.

    ```text
    ssh -o IdentitiesOnly=yes -i "$KEY" vm-user@vm-host
    ```

    ```text
    ssh -o IdentitiesOnly=yes -o ExitOnForwardFailure=yes -i "$KEY" -L 127.0.0.1:8080:127.0.0.1:8080 vm-user@vm-host
    ```

1. On the first connection, SSH displays the VM host-key fingerprint. Match it with the fingerprint in the reservation before typing `yes`. If it is missing or differs, confirm it with the workshop host.
1. At the remote prompt, run `whoami` and `hostname`. Check the username and VM against your assignment. Leave this terminal open through Lab 6. Run the following Linux commands **inside this SSH session**.

## Task 2: Check the prepared runtime

1. In the SSH session, run:

    ```bash
    <copy>
    uname -m
    podman --version
    podman compose version
    </copy>
    ```

    **Expected result:** The architecture matches the supplied image, and Podman plus Compose are available. Ask your instructor if a required command is missing.

1. In the following commands, replace the two example paths with the absolute paths in your reservation. Run them in the same SSH session:

    ```bash
    <copy>
    RETAIL_BUNDLE='/replace/with/deployment-bundle-directory'
    RETAIL_EVENT_ENV='/replace/with/environment-file'
    ls -l -- "$RETAIL_BUNDLE/compose.yaml" "$RETAIL_EVENT_ENV"
    </copy>
    ```

    **Expected result:** Both filenames appear. If either path is missing, correct it before checking the services. From the VM, check the app and gateway on their local ports. If your reservation specifies different service ports, use those values.

    ```bash
    <copy>
    curl -fsS --max-time 5 http://127.0.0.1:8080/health/live && echo
    curl -fsS --max-time 5 http://127.0.0.1:4000/health/live && echo
    </copy>
    ```

    Both responses should contain `"status":"alive"`. The second should also identify the embedded LiteLLM Router. Keep this shell open so Lab 2 can reuse the two path variables.

## Task 3: Locate the application controls

1. In a browser on your computer, open the HTTPS app URL from LiveLabs or, for the tunnel above, `http://127.0.0.1:8080`. Sign in with the app credentials from your reservation.

1. Locate **Scenario**, **Routing policy**, **Use approved retail tools** and **Run request →**. Confirm the three routing choices are available.

1. Choose **Environment** in the header. Read the evidence origin, retrieval backend, identity type and revision. This workshop's prepared data backend is `fixture-lexical`.

    ![Example application environment panel](images/environment-panel.jpg)

1. Explain the two identities: your login authorizes app access; the gateway's VM instance principal signs OCI model requests. An identity label describes configuration; the signed-request confirmation in Lab 2 verifies its use.

## Troubleshooting

- **Permission denied (publickey)** — Check the VM username, key filename and reservation together. The SSH client needs the private key. The companion `.pub` file is for the server.
- **Connection timed out** — Check that the reservation is ready and use its current SSH address and port.
- **Address already in use** — In the tunnel command change only the first `8080` to `8081`, then open `http://127.0.0.1:8081`.
- **App unavailable** — Check the tunnel is open and both services report healthy. If the handoff is incomplete, return to the reservation details or contact the workshop host.

## Completion checkpoint and recap

Record the revision, available policies and cleanup owner in **Learner Worksheet**. Keep connection details and credentials private. Continue to Lab 2.
