def gcd(a,b):
    while b!= 0:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    if gcd(a, m) == 1:
        for i in range(1, m):
            r = a * i % m
            if r == 1:
                return i
    return None

def mod_pow(base, exp, mod):
    r = 1
    for i in range(0, exp):
        r = (r*base) % mod
    return r



if __name__ == "__main__":
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    print(gcd(a, b))
    m = int(input("Enter the modulus: "))
    print(mod_inverse(a, m))
