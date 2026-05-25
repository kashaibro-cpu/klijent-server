import socket

klijent = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
klijent.connect(("127.0.0.1", 8005))

broj = input("Unesite broj od 1 do 10: ")
klijent.send(broj.encode("utf-8"))

odgovor = klijent.recv(1024).decode("utf-8")
print("Odgovor od servera:", odgovor)

klijent.close()