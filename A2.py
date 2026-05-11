import math

def encrypt(plain, key):
    col = len(key)

    # Find number of rows
    row = math.ceil(len(plain) / col)

    # Fill matrix row-wise
    matrix = [[' ' for _ in range(col)] for _ in range(row)]

    k = 0
    for i in range(row):
        
        for j in range(col):
            if k < len(plain):
                matrix[i][j] = plain[k]
                k += 1


    print("Matrix:")
    for r in matrix:
        print(r)

    # Arrange key order alphabetically
    order = sorted(list(key))

    cipher = ""

    # Read column according to sorted key
    for ch in order:
        col_index = key.index(ch)

        for r in range(row):
            cipher += matrix[r][col_index]

    return cipher

def decrypt(cipher, key):
    col = len(key)
    row = math.ceil(len(cipher) / col)

    order = sorted(list(key))
    decrypt_matrix = [['' for j in range(col)] for i in range(row)]

    k = 0

    # Fill columns according to sorted key
    for ch in order:
        col_index = key.index(ch)

        for r in range(row):
            decrypt_matrix[r][col_index] = cipher[k]
            k += 1

    print("\nDecryption Matrix:")
    for r in decrypt_matrix:
        print(r)

    # Read row-wise
    decrypted = ""

    for i in range(row):
        for j in range(col):
            decrypted += decrypt_matrix[i][j]
            
    return decrypted


plain = input("Enter the plain text: ")
key = input("Enter the key: ")
cipher = encrypt(plain, key)
decrypted = decrypt(cipher, key)
print("\nEncrypted Text:", cipher)
print("\nDecrypted Text:", decrypted.replace('_', ''))
