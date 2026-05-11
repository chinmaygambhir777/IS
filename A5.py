# RSA Algorithm using User Input and GCD Function

# Function to find GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# Input prime numbers
p = int(input("Enter prime number p: "))
q = int(input("Enter prime number q: "))

# Calculate n and phi
n = p * q
phi = (p - 1) * (q - 1)

# Find e using GCD
for i in range(2, phi):
    if gcd(i, phi) == 1:
        e = i
        break

# Find d
for i in range(1, phi):
    if (e * i) % phi == 1:
        d = i
        break

# Input message
msg = int(input("Enter message (as an integer): "))
cipher = (msg ** e) % n
# msg = input("Enter message: ")
# cipher = []
# # Encryption
# for ch in msg:
#     cipher.append((ord(ch) ** e) % n)


# Decryption

decrypt = (cipher ** d) % n


# decrypt = ""
# for ch in cipher:
#     m = (ch ** d) % n
#     decrypt += chr(m)   

# Output
print("\nValue of n =", n)
print("Value of phi =", phi)

print("\nPublic Key (e,n) =", (e, n))
print("Private Key (d,n) =", (d, n))

print("\nEncrypted Message =", cipher)
print("Decrypted Message =", decrypt)