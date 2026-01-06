import socket

def start_listener():
    HOST = '0.0.0.0' 
    PORT = 5000

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        s.bind((HOST, PORT))
        s.listen(1)
        
        print(f"[*] Listening on port {PORT}...")
        print(f"[*] Waiting for incoming connections...")
        
        conn, addr = s.accept()
        print(f"\n[+] Connection established from: {addr}!")
        print("[*] Type 'exit' to close the connection.\n")

        while True:
            command = input("Shell> ")
            
            if 'exit' in command.lower():
                conn.send('exit'.encode())
                conn.close()
                break
            
            if command.strip() == "": continue
            
            conn.send(command.encode())
            
            response = conn.recv(4096).decode('utf-8', errors='ignore')
            print(response)
            
    except Exception as e:
        print(f"[-] An error occurred: {e}")
    finally:
        s.close()

if __name__ == "__main__":
    start_listener()