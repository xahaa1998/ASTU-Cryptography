# Mission 02 - Hash Detective
# Verify a candidate against the supplied SHA-256 hash.
# Hashes are not decrypted; candidate inputs are hashed and compared.

import hashlib

target_hash = (
    "2cf24dba5fb0a30e26e83b2ac5b9e29e"
    "1b161e5c1fa7425e73043362938b9824"
)

candidate = input("Enter a candidate input: ")
candidate_hash = hashlib.sha256(candidate.encode("utf-8")).hexdigest()

print("Calculated SHA-256:", candidate_hash)

if candidate_hash == target_hash:
    print("Match found!")
    print("Recovered input:", candidate)
    print("Flag: astuEC{" + candidate + "}")
else:
    print("No match. Try another candidate.")
