# Mission 01 - Binary Code
# Convert each 8-bit binary value into its ASCII character.

binary_message = """
01100001 01110011 01110100 01110101
01000101 01000011 01111011 01100010
01101001 01110100 01110011 01011111
01101101 01100001 01101011 01100101
01011111 01100010 01111001 01110100
01100101 01110011 01111101
"""

binary_values = binary_message.split()
decoded_message = "".join(chr(int(value, 2)) for value in binary_values)

print("Recovered message:", decoded_message)
print("Flag:", decoded_message)
