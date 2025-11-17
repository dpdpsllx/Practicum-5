n, k, m = map(int, input().split())
forward = (m - k - 1) % n
backward = (k - m - 1) % n
print(min(forward, backward))
