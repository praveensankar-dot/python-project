#encryption program
import random
import string

chars=" "+string.punctuation+string.digits+string.ascii_letters
chars=list(chars)
key=chars.copy()
random.shuffle(key)
#print(f"chars: {chars}")
#print(f"key: {key}")
#encryption
plaintext=input("Enter the message to encrypt")
ciphertext=""
for c in plaintext:
    if c in chars:
        i=chars.index(c)
        ciphertext+=key[i]
print("original message:", plaintext)
print("encrypted message:", ciphertext) 
#decryption        
decryptedtext=""
for c in ciphertext:
    if c in key:
        i=key.index(c)
        decryptedtext+=chars[i]
print("decrypted message:", decryptedtext)
print("decryption successful:", decryptedtext==plaintext)
print("decryption failed:", decryptedtext!=plaintext)