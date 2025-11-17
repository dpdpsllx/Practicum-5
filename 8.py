k = int(input())
g = k // 493
k = k - g * 493
s = k // 29
k = k - s * 29
if g > 0:
    print(f'{g} галлеонов')
if s > 0:
    print(f'{s} сиклей')
if k > 0:
    print(f'{k} кнатов')
