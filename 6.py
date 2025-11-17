a = int(input())
b = int(input())
c = int(input())
if (a == b and c != a and c != b) or (a == c and b != a and b != c ) or (b == c and a != b and a != c):
    print(2)
elif a == b and b == c and c == a:
    print(3)
else:
    print(0)
