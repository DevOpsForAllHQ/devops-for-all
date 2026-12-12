# Un-multiply n by trying every number
n = 3233
for p in range(2, n):
    if n % p == 0:
        print("found:", p, "x", n // p)
        break
