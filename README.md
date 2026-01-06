# PyReverseShell-Basic

A basic, educational implementation of a TCP Reverse Shell written in Python.
This project demonstrates the fundamentals of network sockets, process management, and remote command execution.

**Intended for:** Cybersecurity portfolios, educational research, and isolated lab testing.

## Project Summary

**PyReverseShell-Basic** is an educational project that implements a simple reverse shell using Python. Its goal is to teach the fundamentals of network communication (sockets), process management, and remote command execution.

The project is divided into two main scripts:
1.  `attackerListener.py`: The server that runs on the "attacker's" machine to listen for connections and send commands.
2.  `victimPayload.py`: The client that runs on the "victim" machine, connects back to the attacker, and executes the received commands.

**Key Points:**

*   **Educational Purpose:** It is designed for cybersecurity portfolios and for learning how reverse shells work.
*   **Legal Disclaimer:** It should only be used in controlled environments and with explicit permission. The author is not responsible for its misuse.
*   **Usage:** To make it work, you must configure the attacker's IP address in the `victimPayload.py` script, start the listener, and then execute the payload on the target machine.
*   **Detection (Blue Team):** The `README` explains how this tool can be detected, either by analyzing network traffic (which is not encrypted) or through security solutions that monitor the creation of suspicious processes.
*   **Future Improvements:** There are plans to add encryption, persistence (to survive reboots), and better error handling.

In summary, it is a basic tool to demonstrate an offensive cybersecurity concept and, at the same time, explain how to defend against it.

## LEGAL DISCLAIMER

**PLEASE READ BEFORE USING:**

This software is provided for educational and research purposes only.
The code within this repository is intended to help security professionals and students understand how reverse shells function and how to detect them.

- Do not use this code on systems you do not own or do not have explicit permission to test.
- Do not use this code on public networks.
- The author accepts no liability for any misuse or damage caused by this software.
- Always execute this project in a controlled, isolated environment (for example: VirtualBox, VMWare, or a home lab).

## PROJECT STRUCTURE

- `src/attackerListener.py`
  - **Server side.** Runs on the attacker's machine. Listens on a specific port and sends commands.

- `src/victimPayload.py`
  - **Client side.** Runs on the target machine. Connects back to the attacker and executes commands using `subprocess`.

## GETTING STARTED

### Prerequisites

- Python 3.x installed on both machines.
- Two machines (or virtual machines) connected to the same network (NAT or Bridged).

### Configuration

1.  Open `src/victimPayload.py` in a text editor.

2.  Locate the `ATTACKER_IP` variable.

3.  Replace it with the IP address of the machine that will run the listener.

**Example configuration:**

`src/victimPayload.py`
```python
ATTACKER_IP = "192.168.1.50" 
PORT = 5000
```

## USAGE INSTRUCTIONS

### 1. Start the Listener (Attacker)

On the machine acting as the command center, run the listener script.
It will wait for an incoming connection.

**Command:**
```bash
python src/attackerListener.py
```

**Expected output:**
```
[*] Listening on port 5000...
[*] Waiting for incoming connections...
```

### 2. Execute the Payload (Target)

On the target machine (the "victim"), execute the payload script.

**Command:**
```bash
python src/victimPayload.py
```

### 3. Remote Control

Once the connection is established, you will see a prompt on the listener machine.
You can now execute system commands remotely.

**Example session:**
```
[+] Connection established from: ('192.168.1.15', 49321)!
[*] Type 'exit' to close the connection.
Shell> whoami
desktop-user
Shell> ipconfig
```

## BLUE TEAM ANALYSIS AND MITIGATION

As part of this project, this section explains how the attack works and how it can be detected and mitigated from a Blue Team perspective.

### Network Detection
Since this script uses raw TCP sockets without encryption, network traffic can be inspected.
- **Traffic Analysis:** Tools such as Wireshark or Snort can capture TCP traffic on port 5000. Commands and responses are visible in clear text.
- **Firewall Rules:** Egress filtering can prevent outbound connections to non-standard ports like 5000.

### Host-Based Detection (EDR / Antivirus)
- **Behavioral Analysis:** Security solutions may detect Python spawning system shells (`cmd.exe`, `powershell.exe`, `/bin/sh`) via `subprocess`. This parent-child process relationship is a common Indicator of Compromise.
- **Static Analysis:** The combination of `socket`, `subprocess`, and `os` imports in a small script may be flagged as suspicious.

## FUTURE IMPROVEMENTS

- **Encryption:** Implement SSL/TLS using Python’s `ssl` module.
- **Persistence:** Add mechanisms to maintain access after reboot (registry keys, cron jobs, systemd).
- **Error Handling:** Improve retry logic and reconnection handling.

## LICENSE

This project is licensed under the MIT License.
See the `LICENSE.md` file for details.