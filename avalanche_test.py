from Crypto.Cipher import AES

def count_changed_bits(a, b):
    count = 0

    for x, y in zip(a, b):
        count += bin(x ^ y).count('1')

    return count


key = b'1234567890123456'

plaintext1 = bytearray(b'abcdefghijklmnop')

plaintext2 = bytearray(plaintext1)

plaintext2[0] ^= 1

cipher = AES.new(key, AES.MODE_ECB)

c1 = cipher.encrypt(bytes(plaintext1))
c2 = cipher.encrypt(bytes(plaintext2))

changed_bits = count_changed_bits(c1, c2)

print("Changed Bits:", changed_bits)

print("Avalanche Percentage:",
      (changed_bits / 128) * 100)