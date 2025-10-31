width, k = map(int,input().split())
width = int(width) - 1
INF = 998244353
barrier = []

def mod_inv(a, p):
    # 快速幂算法计算 a^(p-2) mod p
    res = 1
    exp = p - 2
    while exp > 0:
        if exp % 2 == 1:
            res = res * a % p
        a = a * a % p
        exp //= 2
    return res

def combination(n, k, INF):
    if k > n or k < 0:
        return 0
    numerator = 1
    denominator = 1
    for i in range(k):
        numerator = numerator * (n - i) % INF
        denominator = denominator * (i + 1) % INF
    return numerator * mod_inv(denominator, INF) % INF

def calculate(n, m, widthx, widthy):
    return combination(widthx + widthy - n - m, widthx - n, INF)

summ = calculate(0, 0, width, width)

for i in range(int(k)):
    a, b = map(int, input().split())
    a -= 1
    b -= 1
    barrier.append([a, b])

barrier.sort()

dp = [0] * k
for i in range(k):
    x_i, y_i = barrier[i][0], barrier[i][1]
    dp[i] = calculate(0, 0, x_i, y_i)

    for j in range(i):
        x_j, y_j = barrier[j][0], barrier[j][1]
        if x_j <= x_i and y_j <= y_i:
            dp[i] = (dp[i] - dp[j] * calculate(x_j, y_j, x_i, y_i)) % INF

for i in range(k):
    x_i, y_i = barrier[i][0], barrier[i][1]
    summ = (summ - dp[i] * calculate(x_i, y_i, width, width)) % INF

print(summ)