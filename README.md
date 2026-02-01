# CodeAlpha Basic Network Sniffer

## 📌 Overview
This project is a **Python-based network packet sniffer** developed using the **Scapy** library.
It captures live network traffic and analyzes packets to extract useful information such as
source and destination IP addresses, protocols, port numbers, and payload data.

The project was created as part of an **internship task** to understand how data flows through
a network and to learn the basics of common networking protocols.

---

## 🎯 Objectives
- Capture live network packets
- Analyze packet structure and content
- Understand how data flows through a network
- Learn basics of TCP, UDP, ICMP, and DNS protocols
- Gain hands-on experience with Python networking

---

## 🛠 Tools & Technologies
- **Python 3**
- **Scapy**
- **Kali Linux**
- **Git & GitHub**

---

## ⚙️ Features
- Captures live network traffic
- Identifies protocols such as TCP, UDP, and ICMP
- Displays source and destination IP addresses
- Displays source and destination ports
- Shows packet payload (raw data)
- Demonstrates DNS and HTTPS traffic analysis

---

## ▶️ How to Run

### 1️⃣ Install Scapy
On Kali Linux:
```bash
sudo apt install python3-scapy
Or using virtual environment:

bash
Copy code
pip install scapy
2️⃣ Run the packet sniffer (root required)
bash
Copy code
sudo python3 packet_sniffer.py
Packet sniffing requires root privileges.

📊 Sample Output
yaml
Copy code
Source IP      : 103.199.160.80
Destination IP : 192.168.1.10
Protocol       : UDP
Source Port    : 53
Destination Port: 59142
Payload        : contile.services.mozilla.com
🧠 Learning Outcomes
Practical understanding of packet-based communication

Hands-on experience with live traffic analysis

Knowledge of how DNS and HTTPS communication works

Improved understanding of networking fundamentals

⚠️ Disclaimer
This project is intended for educational purposes only.
Do not use this tool on networks without proper authorization.
