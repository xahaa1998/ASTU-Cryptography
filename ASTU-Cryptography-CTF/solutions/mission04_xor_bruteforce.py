# Mission 04 - XOR: The Missing Key
# Try all possible single-byte keys (0 through 255).

ciphertext_hex = (
    "4b595e5f6f695152455875444f4f4e59"
    "754b75414f5357"
)
ciphertext = bytes.fromhex(ciphertext_hex)

for key in range(256):
    plaintext_bytes = bytes(byte ^ key for byte in ciphertext)

    try:
        plaintext = plaintext_bytes.decode("utf-8")
    except UnicodeDecodeError:
        continue

    # The expected flag format helps identify the correct candidate.
    if plaintext.startswith("astuEC{") and plaintext.endswith("}"):
        print("Key (decimal):", key)
        print("Key (hex):", hex(key))
        print("Recovered plaintext:", plaintext)
        print("Flag:", plaintext)
        break
else:
    print("No matching flag found.")
