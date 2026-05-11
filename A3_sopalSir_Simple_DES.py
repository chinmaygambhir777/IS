# Simplified DES Demonstration Program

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

    print("\nRight Half :", right)

    # Expansion Permutation
    expanded = permute(right, EP)
    print("Expanded Right :", expanded)

    # XOR with key
    xored = xor(expanded, key)
    print("After XOR with Key :", xored)

    # Split into two halves
    left = xored[:4]
    right_half = xored[4:]

    # S-Box substitution
    s0 = sbox_lookup(left, S0)
    s1 = sbox_lookup(right_half, S1)

    print("S0 Output :", s0)
    print("S1 Output :", s1)

    # Combine
    combined = s0 + s1

    print("Combined :", combined)

    # P4 Permutation
    output = permute(combined, P4)

    print("P4 Output :", output)

    return output


# Generate Round Keys
def generate_keys(master_key):

    keys = []

    for i in range(16):

        shifted = master_key[i:] + master_key[:i]

        keys.append(shifted[:8])

    return keys


# Encryption Function
def encrypt(plaintext, round_keys):

    print("\nPlain Text :", plaintext)

    # Initial Permutation
    bits = permute(plaintext, IP)

    print("After Initial Permutation :", bits)

    # Split into halves
    left = bits[:4]
    right = bits[4:]

    print("Left Half :", left)
    print("Right Half :", right)

    # 16 Rounds
    for i in range(16):

        print("\n========== Round", i+1, "==========")

        temp = feistel(right, round_keys[i])

        # XOR with Left Half
        new_right = xor(left, temp)

        print("Left XOR F-Function :", new_right)

        # Swap
        left = right
        right = new_right

        print("New Left :", left)
        print("New Right :", right)

    # Combine
    combined = right + left

    print("\nBefore Final Permutation :", combined)

    # Final Permutation
    cipher = permute(combined, IP_INV)

    return cipher


# Decryption Function
def decrypt(ciphertext, round_keys):

    bits = permute(ciphertext, IP)

    left = bits[:4]
    right = bits[4:]

    # Reverse Round Keys
    for i in range(15, -1, -1):

        temp = feistel(right, round_keys[i])

        new_right = xor(left, temp)

        left = right
        right = new_right

    combined = right + left

    plain = permute(combined, IP_INV)

    return plain


# Main Program

plaintext = input("Enter 8-bit Plain Text: ")
master_key = input("Enter 10-bit Key: ")

# Generate Keys
round_keys = generate_keys(master_key)

print("\nRound Keys:")
for i in range(16):
    print("K", i+1, ":", round_keys[i])

# Encryption
cipher = encrypt(plaintext, round_keys)

print("\nEncrypted Text :", cipher)

# Decryption
decrypted = decrypt(cipher, round_keys)

print("Decrypted Text :", decrypted)