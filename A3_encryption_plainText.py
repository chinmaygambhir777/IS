# Simplified DES Demonstration using Plaintext and Key

# Initial Permutation Table
IP = [1, 5, 2, 0, 3, 7, 4, 6]

# Final Permutation Table
IP_INV = [3, 0, 2, 4, 6, 1, 7, 5]

# Expansion Permutation
EP = [3, 0, 1, 2, 1, 2, 3, 0]

# P4 Permutation
P4 = [1, 3, 2, 0]

# S-Boxes
S0 = [
    [1, 0, 3, 2],
    [3, 2, 1, 0],
    [0, 2, 1, 3],
    [3, 1, 3, 2]
]

S1 = [
    [0, 1, 2, 3],
    [2, 0, 1, 3],
    [3, 0, 1, 0],
    [2, 1, 0, 3]
]


# Convert Text to Binary
def text_to_binary(text):

    binary = ""

    for ch in text:
        binary += format(ord(ch), '08b')

    return binary


# Permutation Function
def permute(bits, table):
    return ''.join(bits[i] for i in table)


# XOR Function
def xor(a, b):

    result = ""

    for i in range(len(a)):
        result += str(int(a[i]) ^ int(b[i]))

    return result


# S-Box Lookup
def sbox_lookup(bits, sbox):

    row = int(bits[0] + bits[3], 2)
    col = int(bits[1] + bits[2], 2)

    value = sbox[row][col]

    return format(value, '02b')


# Feistel Function
def feistel(right, key):

    expanded = permute(right, EP)

    xored = xor(expanded, key)

    left = xored[:4]
    right_half = xored[4:]

    s0 = sbox_lookup(left, S0)
    s1 = sbox_lookup(right_half, S1)

    combined = s0 + s1

    return permute(combined, P4)


# Generate Round Keys
def generate_keys(master_key):

    keys = []

    for i in range(16):

        shifted = master_key[i:] + master_key[:i]

        keys.append(shifted[:8])

    return keys


# Encryption Function
def encrypt(plaintext, round_keys):

    bits = permute(plaintext, IP)

    left = bits[:4]
    right = bits[4:]

    for i in range(16):

        temp = feistel(right, round_keys[i])

        new_right = xor(left, temp)

        left = right
        right = new_right

    combined = right + left

    cipher = permute(combined, IP_INV)

    return cipher


# Main Program

plaintext_og = "ABCDEFGH"
key = "12345678"
enc = ""

print("Plain Text :", plaintext_og)
print("Key        :", key)

for plaintext in plaintext_og:
    
# Convert to binary
    plain_binary = text_to_binary(plaintext)
    key_binary = text_to_binary(key)
    print("\nCharacter :", plaintext)
    print("Binary Plain Text :",plain_binary)
    
    
    
    # Take first 8 bits for simplified DES block
    plain_block = plain_binary
    
    # Take first 10 bits for master key
    master_key = key_binary[:10]
    
    
    print("Master Key Used  :", master_key)
    
    # Generate Keys
    round_keys = generate_keys(master_key)
    
    # Encrypt
    cipher = encrypt(plain_block, round_keys)
    enc = enc + cipher
    print("\nEncrypted Text :", cipher)
    
print("\nEncrypted Text :", enc)