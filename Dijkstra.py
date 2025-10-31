INF = 10 ** 6
n, m, start = map(int, input().split())
dj = [[INF] * (n + 1) for _ in range(n+1)]
visited = set()
dis = [INF] * (n + 1)
dj[start][start] = 0
dis[start] = 0

for i in range(m):
    starter, ender, weight = map(int, input().split())
    dj[starter][ender] = min(weight, dj[starter][ender])

while len(visited) < n:
    visited.add(start)
    min_dis = INF

    for i in range(1, n+1):
        if dj[start][i] + dis[start] < dis[i] and i != start:
            dis[i] = dj[start][i] + dis[start]
        if i not in visited and dis[i] < min_dis:
            min_dis = dis[i]
            min_dis_index = i
    start = min_dis_index
if max(dis[1:]) == INF:
    print(2 ** 31 -1)
else:
    for i in range(1, n + 1):
        print(dis[i], end=" ")
