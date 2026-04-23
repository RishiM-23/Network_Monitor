\# Network Event Monitoring System 🛡️



\*\*Jackfruit Mini Project - Socket Programming\*\* \*\*PES University (RR Campus)\*\* | \*\*Department of Computer Science and Engineering (AI \& ML) - 4th Semester\*\* \*\*Author:\*\* Rishi Manjunath



\## 📌 Project Abstract

The Network Event Monitoring System is a secure, distributed application designed using low-level socket programming. It utilizes a Multi-Client / Central Server architecture where distributed edge nodes continuously monitor network metrics and report critical events (e.g., hardware failures, threshold breaches) to a centralized monitoring server. 



To ensure high-speed telemetry ingestion, the system is built entirely on native UDP sockets. Data privacy and integrity are guaranteed over this connectionless protocol using robust Symmetric Payload Encryption.



\## 🚀 Core Features

\* \*\*Direct Socket Implementation:\*\* Built using native `AF\_INET` and `SOCK\_DGRAM` UDP sockets with zero reliance on high-level networking frameworks.

\* \*\*Edge Filtering \& Classification:\*\* Nodes simulate network metrics and only transmit formatted JSON payloads when critical thresholds (e.g., CPU > 85%) are breached, preventing network congestion.

\* \*\*Packet Loss Tolerance:\*\* Features an application-level sequence tracking system to dynamically detect and log dropped packets inherent to UDP transmission.

\* \*\*Secure Communication:\*\* All control and data exchanges are symmetrically encrypted at the payload level using AES (via the `cryptography` library) before transmission.

\* \*\*Aggregated Visualization:\*\* The central server provides a real-time, aggregated terminal dashboard of incoming network events from multiple concurrent clients.



\## ⚙️ Prerequisites

\* Python 3.x

\* `cryptography` library



To install the required security dependencies, run:

`pip install cryptography`



\## 🛠️ Setup Instructions



\*\*1. Clone the repository:\*\*

`git clone https://github.com/RishiM-23/Network\_Monitor.git`

`cd Network\_Monitor`



\*\*2. Configure the Security Key:\*\*

Ensure that the `secret.key` file is present in the same directory as both the server and node scripts. All distributed components must share this exact key to successfully encrypt and decrypt the datagrams.



\*\*3. Network Configuration (For Distributed Multi-Machine Testing):\*\*

If running the nodes and server on different physical computers across a Local Area Network (LAN):

\* Find the IPv4 address of the computer acting as the Server.

\* Open `node.py`.

\* Update the `SERVER\_IP` variable from the loopback address (`127.0.0.1`) to the Server's actual local IP address.

\* \*Note: Ensure your firewall allows inbound UDP traffic on port 8080.\*



\## 💻 Usage



\*\*Start the Monitoring Server:\*\*

Run this command first on your central machine. The server will bind to port `8080` and begin listening for incoming, encrypted datagrams.

`python server.py`



\*\*Start the Edge Nodes:\*\*

Open separate terminal windows (or use separate physical machines) and launch the node script. You can edit the `start\_node("Node\_ID")` function call at the bottom of the script to give each node a unique identifier (e.g., Node\_Alpha, Node\_Beta).

`python node.py`



\## 🏗️ Architecture Design Choices

\* \*\*Protocol Choice (UDP vs. TCP):\*\* UDP was selected for this monitoring system to prioritize speed and low latency for high-frequency telemetry data. The overhead of a TCP connection handshake was deemed unnecessary, and inevitable packet loss is mitigated via custom sequence tracking.

\* \*\*Security Implementation:\*\* Because true DTLS (Datagram Transport Layer Security) requires heavy third-party abstractions that obscure low-level socket mechanics, security was implemented at the payload layer. Datagrams are AES-encrypted prior to network entry and decrypted post-arrival.

