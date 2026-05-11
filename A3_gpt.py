# Simple DES Demonstration with User Input

# Function to convert text to binary
def text_to_binary(text):
    binary = ""

    for ch in text:
        binary += format(ord(ch), '08b')

    return binary


# User Input
plain_text = input("Enter Plain Text: ")
key_text = input("Enter Key (1 character): ")

# Convert to binary
plain = text_to_binary(plain_text)
key = text_to_binary(key_text)

print("\nBinary Plain Text :", plain)
print("Binary Key        :", key)

# Take first 16 bits from plaintext
plain = plain[:16]

# Take first 8 bits from key
key = key[:8]

# Split into Left and Right halves
mid = len(plain) // 2

L = plain[:mid]
R = plain[mid:]

print("\nLeft Half  :", L)
print("Right Half :", R)

# DES Function F(R,K)
# XOR Right half with Key

f_result = ""

for i in range(len(key)):
    if R[i] == key[i]:
        f_result += "0"
    else:
        f_result += "1"

print("\nF(R,K) XOR Result :", f_result)

# New Right = Left XOR F result

new_right = ""

for i in range(len(L)):
    if L[i] == f_result[i]:
        new_right += "0"
    else:
        new_right += "1"

# New Left = Old Right
new_left = R

print("\nAfter 1 Round:")
print("New Left  :", new_left)
print("New Right :", new_right)

# Cipher Text
cipher = new_left + new_right

print("\nCipher Text :", cipher)