import socket
import time

target = input("Entrez une IP ou un domaine : ")

print(f"\nScan en cours sur {target}...\n")

start_time = time.time()

for port in range(1, 101):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[+] Port {port} ouvert")

    sock.close()

end_time = time.time()

print(f"\nScan terminé en {end_time - start_time:.2f} secondes")