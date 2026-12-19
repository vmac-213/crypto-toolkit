def gcd(a,b):
    while b!= 0:
        a, b = b, a % b
    return a

if __name__ == "__main__":
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    print(gcd(a, b))


