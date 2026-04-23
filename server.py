import socket
import ssl
import json
import threading
import time
import csv
import os

# --- Configuration ---
TCP_PORT = 8081  # Secure Control Channel 
UDP_PORT = 8080  # Data Channel [cite: 26, 41]
CERT_FILE = "server.crt" # 
KEY_FILE = "server.key"  # 
LOG_FILE = "telemetry_logs.csv" # 

# Shared state for sequence tracking and loss statistics [cite: 8]
node_stats = {}  
stats_lock = threading.Lock() # 

# Initialize CSV for Aggregated Visualization requirement 
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Node_ID", "CPU_Value", "Status"])

def handle_secure_registration():
    """Requirement: SSL/TLS-based secure communication """
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=CERT_FILE, keyfile=KEY_FILE)
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_sock:
        server_sock.bind(('0.0.0.0', TCP_PORT))
        server_sock.listen(10) # Support concurrent clients 
        print(f"🔒 [CONTROL] Secure TLS listener active on port {TCP_PORT}")
        
        with context.wrap_socket(server_sock, server_side=True) as ssock:
            while True:
                conn, addr = ssock.accept()
                try:
                    data = conn.recv(1024).decode()
                    if data.startswith("REGISTER:"):
                        node_id = data.split(":")[1]
                        with stats_lock:
                            # FIX: Persistent memory for sequence numbers to detect loss after restart [cite: 48]
                            if node_id not in node_stats:
                                node_stats[node_id] = {"last_seq": 0, "lost_packets": 0, "total": 0}
                                print(f"✅ [AUTH] New Node '{node_id}' registered from {addr}")
                            else:
                                print(f"🔄 [AUTH] Node '{node_id}' re-authenticated.")
                        
                        conn.send(b"AUTH_SUCCESS")
                except Exception as e:
                    print(f"❌ [AUTH ERROR] {e}")
                finally:
                    conn.close()

def handle_udp_telemetry():
    """Requirement: UDP-based telemetry with loss statistics """
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # [cite: 41]
    udp_sock.bind(('0.0.0.0', UDP_PORT))
    print(f"📡 [DATA] UDP Telemetry listener active on port {UDP_PORT}")

    while True:
        try:
            data, addr = udp_sock.recvfrom(4096)
            payload = json.loads(data.decode())
            node_id = payload["node_id"]
            seq_num = payload["seq_num"]
            val = payload["value"]
            ts = payload["timestamp"]

            with stats_lock:
                if node_id in node_stats:
                    stats = node_stats[node_id]
                    stats["total"] += 1
                    
                    # Packet loss detection logic 
                    if stats["last_seq"] != 0:
                        expected = stats["last_seq"] + 1
                        if seq_num > expected:
                            lost = seq_num - expected
                            stats["lost_packets"] += lost
                            print(f"⚠️  [LOSS] {node_id}: Missed {lost} packet(s). Expected {expected}, got {seq_num}")
                    
                    stats["last_seq"] = seq_num
                    
                    # Log to CSV for visualization 
                    with open(LOG_FILE, 'a', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow([ts, node_id, val, "HIGH_CPU_ALERT"])

            print(f"📊 [{ts}] {node_id} -> {val}% (Seq: {seq_num})")
            
        except Exception as e:
            print(f"❌ [DATA ERROR] {e}")

if __name__ == "__main__":
    # Concurrency: Handle auth and data in parallel [cite: 42, 47]
    threading.Thread(target=handle_secure_registration, daemon=True).start()
    handle_udp_telemetry()