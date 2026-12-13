# Mission 03 - Multi-Layer Encoding
# Decode in this order: HEX -> Base64 -> Base64.

import base64

encoded_hex = (
    "5756684f4d475256566b526c4d6c4a73"
    "57544935613170574f54426852315a6d"
    "596b64474e567059536e706d55543039"
)

hex_bytes = bytes.fromhex(encoded_hex)
print("After HEX decoding:", hex_bytes.decode("ascii"))

first_layer = base64.b64decode(hex_bytes)
print("After Base64 layer 1:", first_layer.decode("ascii"))

second_layer = base64.b64decode(first_layer)
message = second_layer.decode("utf-8")

print("Recovered message:", message)
print("Flag:", message)
