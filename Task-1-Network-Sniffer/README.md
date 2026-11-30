CodeAlpha Cyber Security Internship – Task 1

Basic Network Sniffer Using Python

Project Overview

The Basic Network Sniffer is a Python-based project developed to capture and analyze network traffic packets. It uses the Scapy library to capture packets and display important network information.

Objectives

- Capture network traffic packets.
- Identify source and destination IP addresses.
- Detect network protocols such as TCP, UDP and ICMP.
- Display source and destination port numbers.
- Display packet size and timestamp.
- Understand basic network communication and packet structure.

Technologies Used

- Python 3.11
- Scapy Library
- Npcap
- Visual Studio Code
- Wireshark
- Windows 11

Features

- Lists available network interfaces.
- Allows users to select a network interface.
- Captures up to 20 packets or runs for 30 seconds.
- Displays source IP and destination IP.
- Identifies TCP, UDP, ICMP and other protocols.
- Displays port numbers and packet size.

Installation

Install the Scapy library:

python -m pip install scapy

Install Npcap on Windows to enable packet capturing.

How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

python network_sniffer.py

5. Select the required network interface.
6. The program will start capturing packets and display their details.

Project Structure

Basic-Network-Sniffer/
│
├── network_sniffer.py
├── CodeAlpha_Task1_Final_Report.pdf
├── README.md
│
└── screenshots/
    ├── 01_terminal_capture.png
    ├── 02_terminal_packet_details.png
    ├── 03_wireshark_dns.png
    ├── 04_wireshark_udp.png
    ├── 05_wireshark_tcp.png
    └── 06_wireshark_tcp_handshake.png

Results

The project successfully demonstrated network packet capturing and analysis. It displayed packet information such as IP addresses, protocols, port numbers and packet sizes.

Wireshark was also used to inspect DNS, TCP and UDP traffic.

Learning Outcomes

- Understanding network packets.
- Learning basic networking protocols.
- Practical experience with Python and Scapy.
- Understanding packet capturing and analysis.
- Using Wireshark for network traffic inspection.

Safety and Ethical Considerations

This tool should only be used on networks and devices that you own or have permission to monitor. Private network communications should not be accessed or shared without authorization.

Conclusion

This project helped me understand how network traffic works and how Python can be used to capture and analyze packets. It improved my practical knowledge of networking and cybersecurity concepts.

Internship Details

Organization: CodeAlpha
Internship Domain: Cyber Security
Task: Task 1 – Basic Network Sniffer
Submitted by: Kasturi Mane
