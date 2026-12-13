# ASTU Cryptography CTF – Solutions

Solutions and a Python utility for the four ASTU Excellence Club Cybersecurity Bootcamp cryptography challenges.

## Repository contents

```text
ASTU-Cryptography-CTF/
├── README.md
├── solutions/
│   ├── mission01_binary.py
│   ├── mission02_hash.py
│   ├── mission03_multilayer.py
│   ├── mission04_xor_bruteforce.py
│   └── xor_decrypt.py
└── screenshots/
    └── Add your own evidence screenshots here
```

## Requirements

- Python 3
- No third-party packages are required.

## How to run

From the repository folder, run:

```bash
python3 solutions/mission01_binary.py
python3 solutions/mission02_hash.py
python3 solutions/mission03_multilayer.py
python3 solutions/mission04_xor_bruteforce.py
python3 solutions/xor_decrypt.py
```

For Mission 02, enter `hello` to verify the supplied SHA-256 digest.

## Recovered flags

| Mission | Concept | Flag |
|---|---|---|
| 01 – Binary Code | Binary to ASCII | `astuEC{bits_make_bytes}` |
| 02 – Hash Detective | SHA-256 verification | `astuEC{hello}` |
| 03 – Multi-Layer Encoding | HEX and Base64 | `astuEC{decode_the_layers}` |
| 04 – XOR: The Missing Key | Single-byte XOR | `astuEC{xor_needs_a_key}` |

## Concepts

### Mission 01 – Binary Code
Each 8-bit binary group is converted to an integer using base 2. Python's `chr()` converts that integer into its ASCII character.

### Mission 02 – Hash Detective
The supplied value is a 64-character hexadecimal SHA-256 digest. Hashing is one-way, so it is not decrypted. Instead, candidate inputs are hashed and compared with the target. The candidate `hello` produces the supplied digest.

### Mission 03 – Multi-Layer Encoding
The message is decoded in this order: hexadecimal to bytes, first Base64 layer, then second Base64 layer.

### Mission 04 – XOR: The Missing Key
The script tries all 256 possible single-byte keys. The recovered key is decimal `42` (hexadecimal `0x2a`).

XOR can be reversed using the same key:

```text
(plaintext XOR key) XOR key = plaintext
```

## XOR decryption tool

Run:

```bash
python3 solutions/xor_decrypt.py
```

Enter a decimal key between 0 and 255 and the ciphertext in hexadecimal format.

### Test 1

```text
Enter XOR key: 42
Enter ciphertext (HEX): 424f464645

Decrypted message: hello
```

### Test 2

```text
Enter XOR key: 7
Enter ciphertext (HEX): 46545352

Decrypted message: ASTU
```

## Screenshots

Add your own screenshots of the challenge-solving steps and successful program tests to the `screenshots/` folder. Use genuine screenshots from your own terminal; do not present sample output as screenshot evidence.

## Author

Taha

## Language

Python 3
