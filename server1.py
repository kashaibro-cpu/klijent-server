import socket
import random

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 8005))
server.listen()

print("Server is listening on port 8005...")
konekcija, adresa = server.accept()
print(f"Konekcija prihvacena od:", adresa)

tajni_broj = random.randint(1, 10)

data = konekcija.recv(1024).decode("utf-8")
broj = int(data)
if broj == tajni_broj:
    odgovor = f"Pogodili ste tajni broj! Broj je bio {tajni_broj}."
else:
    odgovor = f"Niste pogodili tajni broj. Broj je bio {tajni_broj}."
konekcija.send(odgovor.encode("utf-8"))

konekcija.close()
server.close()