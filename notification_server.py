import socket

HOST = "127.0.0.1" # [cite: 74]
PORT = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # [cite: 75]
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT)) # [cite: 74]
server.listen() # [cite: 74]

print(f"[*] Notification Server is active on {HOST}:{PORT}") # [cite: 72]
print("[*] Waiting for notifications...\n")

while True:
    client_socket, address = server.accept() # [cite: 75]
    try:
        message = client_socket.recv(1024).decode('utf-8') # [cite: 77]
        if message and "|" in message:
            # فصل البيانات المستلمة لعرض المستخدم والرسالة
            user_email, status = message.split("|")
            print(f"[NEW ALERT] User: {user_email}")
            print(f"    Message: {status}") # [cite: 81]
            print("-" * 30)
        elif message:
            print(f"[RAW NOTIFICATION]: {message}") # [cite: 81]
    except Exception as e:
        print(f"[Error]: {e}")
    finally:
        client_socket.close() # [cite: 86]