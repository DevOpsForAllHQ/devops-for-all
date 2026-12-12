# Toy RSA with tiny primes. NEVER use numbers this small!
p, q = 61, 53              # the two secret primes
n = p * q                  # public: 3233
phi = (p - 1) * (q - 1)    # needs p and q
e = 17                     # public exponent
d = pow(e, -1, phi)        # the private key
print("public key  n, e:", n, e)
print("private key d:", d)

m = 65                     # the message, as a number
c = pow(m, e, n)           # lock with the public key
print("encrypted:", c)
print("decrypted:", pow(c, d, n))

s = pow(m, d, n)           # sign with the private key
print("signature:", s, "-> check:", pow(s, e, n))
