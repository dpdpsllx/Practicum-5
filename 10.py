c = 0
a = int(input())
if a >= 1000 and a <= 9999:
    c += 1
a = str(a)
if a[0] != a[1] and a[0] != a[2] and a[0] != a[3] and a[1] != a[2] and a[1] != a[3] and a[2] != a[3]:
    c += 1
a = int(a)
if not(1900 <= a <= 2050):
    c += 1
if c == 3:
    print('OK')
else:
    print('ERROR')
