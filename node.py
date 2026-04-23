import socket
import ssl
import json
import time
import random

# --- Configuration ---
SERVER_IP = '127.0.0.1'
TCP_PORT = 8081
UDP_PORT = 8080
NODE_NAME = "Node_beta" # Change for multiple instances 

def start_node():
    # 1. Secure Handshake (TCP/TLS) 
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    print(f"🚀 {NODE_NAME}: Attempting secure registration...")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            with context.wrap_socket(sock, server_hostname=SERVER_IP) as ssock:
                ssock.settimeout(5)
                ssock.connect((SERVER_IP, TCP_PORT))
                ssock.send(f"REGISTER:{NODE_NAME}".encode())
                if ssock.recv(1024) == b"AUTH_SUCCESS":
                    print("🔒 [AUTH] Handshake completed successfully.")
    except Exception as e:
        print(f"❌ [AUTH FAILED] {e}")
        return

    # 2. UDP Telemetry Stream 
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    # Start sequence at a random high number to test "Memory" on server
    seq_num = random.randint(1, 100) 
    print(f"📡 {NODE_NAME}: Telemetry active. (Starting Seq: {seq_num})")

    try:
        while True:
            cpu_val = round(random.uniform(70.0, 99.0), 2)
            
            # --- EDGE FILTERING  ---
            if cpu_val > 80.0:
                # SIMULATE PERIODIC LOSS (Every 10th alert, skip 5 numbers) [cite: 48]
                if seq_num % 10 == 0:
                    print("🎲 [SIMULATION] Skipping sequence to test loss detection...")
                    seq_num += 5

                payload = {
                    "node_id": NODE_NAME,
                    "seq_num": seq_num,
                    "value": cpu_val,
                    "timestamp": time.strftime("%H:%M:%S")
                }
                
                udp_sock.sendto(json.dumps(payload).encode(), (SERVER_IP, UDP_PORT))
                print(f"📤 Sent Alert #{seq_num}: {cpu_val}%")
                seq_num += 1
            
            time.sleep(0.5) # Performance testing delay [cite: 47]
            
    except KeyboardInterrupt:
        print("🛑 Node stopped.")
    finally:
        udp_sock.close()

if __name__ == "__main__":
    start_node()