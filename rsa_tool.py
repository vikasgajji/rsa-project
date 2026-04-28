from math import gcd

p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

e = 17

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

msg = int(input("Enter number: "))

cipher = (msg ** e) % n
print("Encrypted:", cipher)

decrypted = (cipher ** d) % n
print("Decrypted:", decrypted)