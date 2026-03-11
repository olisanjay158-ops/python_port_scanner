# Python Port Scanner V2

A Python-based port scanner created in a Kali Linux lab environment to identify open TCP ports and basic services on a target host.

---

## Features

- Scans ports 1 to 5000
- Uses Python socket programming
- Faster scanning with multithreading
- Basic service detection
- Saves results to `scan_results.txt`

---

## Lab Environment

- Attacker Machine: Kali Linux
- Target: OWASP Juice Shop
- Purpose: Practice reconnaissance and port scanning in a safe local lab

---

## Example Usage

```bash
python3 scanner.py
```

Example target:

```text
127.0.0.1
```

---

## Example Output

```text
[OPEN] Port 3000 | HTTP
```
---

## Output File

The scanner also saves results into:

```text
scan_results.txt
```
---

## Learning Outcome

This project helped me practice:

- Python scripting
- socket programming
- basic service detection
- multithreaded scanning
- reconnaissance in a cybersecurity lab

---

## Demo

Example scan against OWASP Juice Shop running locally.

![Scanner Demo](scanner-demo.png)

--- 

## Author

Sanjay Oli  
Cybersecurity Student


