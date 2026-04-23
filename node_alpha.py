import socket
import json
import time
import random
from cryptography.fernet import Fernet


SERVER_IP = '10.61.201.65'

PORT = 8080


# 1. Load the shared encryption key
with open( "secret.key", "rb" ) as key_file:
    
    encryption_key = key_file.read()
    
cipher_suite = Fernet( encryption_key )


def start_node( node_id ):
    
    node_socket = socket.socket( socket.AF_INET, socket.SOCK_DGRAM )
    
    sequence_number = 51
    
    print( f"Secure Node {node_id} started...\n" )
    
    
    while True:
        
        cpu_usage = random.uniform( 10.0, 99.0 )
        
        
        if cpu_usage > 85.0:
            
            event_payload = {
                "node_id": node_id,
                "seq_num": sequence_number,
                "event_type": "HIGH_CPU_WARNING",
                "value": round( cpu_usage, 2 ),
                "timestamp": time.time()
            }
            
            
            message = json.dumps( event_payload )
            
            
            # 2. Encrypt the payload before sending
            encrypted_message = cipher_suite.encrypt( message.encode( 'utf-8' ) )
            
            
            node_socket.sendto( encrypted_message, ( SERVER_IP, PORT ) )
            
            print( f"Encrypted and sent sequence {sequence_number}." )
            
            
            sequence_number += 1
            
        
        time.sleep( 1 )


if __name__ == "__main__":
    
    start_node( "Node_Alpha" )