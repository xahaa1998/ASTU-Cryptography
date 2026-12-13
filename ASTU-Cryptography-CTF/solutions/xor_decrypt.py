# Single-Byte XOR Decryption Tool
# Enter the key as a decimal number from 0 to 255.

key_text = input("Enter XOR key: ").strip()
ciphertext_hex = input("Enter ciphertext (HEX): ").strip()

try:
    key = int(key_text, 10)
    if not 0 <= key <= 255:
        raise ValueError("The XOR key must be between 0 and 255.")

    # Convert hexadecimal text into encrypted bytes.
    ciphertext = bytes.fromhex(ciphertext_hex)

    # XOR each encrypted byte with the same single-byte key.
    plaintext_bytes = bytes(byte ^ key for byte in ciphertext)

    # Convert the recovered bytes into readable UTF-8 text.
    plaintext = plaintext_bytes.decode("utf-8")
    print("\nDecrypted message:", plaintext)

except ValueError as error:
    print("Input error:", error)
except UnicodeDecodeError:
    print("Decryption produced bytes that are not valid UTF-8 text.")
