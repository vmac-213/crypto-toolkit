#counter
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
text = input("Enter the text: ")
A = 0
B = 0
C = 0
D = 0
E = 0
F = 0
G = 0
H = 0
I = 0
J = 0
K = 0
L = 0
M = 0
N = 0
O = 0
P = 0
Q = 0
R = 0
S = 0
T = 0
U = 0
V = 0
W = 0
X = 0
Y = 0
Z = 0

for i in range(len(text)):
    letter = text.upper()[i] 
    if letter == 'A':
        A += 1
    elif letter == 'B':
        B += 1
    elif letter == 'C':
        C += 1
    elif letter == 'D':
        D += 1
    elif letter == 'E':
        E += 1
    elif letter == 'F':
        F += 1
    elif letter == 'G':
        G += 1
    elif letter == 'H':
        H += 1
    elif letter == 'I':
        I += 1
    elif letter == 'J':
        J += 1
    elif letter == 'K':
        K += 1
    elif letter == 'L':
        L += 1
    elif letter == 'M':
        M += 1
    elif letter == 'N':
        N += 1
    elif letter == 'O':
        O += 1
    elif letter == 'P':
        P += 1
    elif letter == 'Q':
        Q += 1
    elif letter == 'R':
        R += 1
    elif letter == 'S':
        S += 1
    elif letter == 'T':
        T += 1
    elif letter == 'U':
        U += 1
    elif letter == 'V':
        V += 1
    elif letter == 'W':
        W += 1
    elif letter == 'X':
        X += 1
    elif letter == 'Y':
        Y += 1
    elif letter == 'Z':
        Z += 1

print("Frequency of each letter:")
print("A:", A)
print("B:", B)
print("C:", C)
print("D:", D)
print("E:", E)
print("F:", F)
print("G:", G)
print("H:", H)
print("I:", I)
print("J:", J)
print("K:", K)
print("L:", L)
print("M:", M)
print("N:", N)
print("O:", O)
print("P:", P)
print("Q:", Q)
print("R:", R)
print("S:", S)
print("T:", T)
print("U:", U)
print("V:", V)
print("W:", W)
print("X:", X)
print("Y:", Y)
print("Z:", Z)

