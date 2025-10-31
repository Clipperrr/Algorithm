import heapq  # Python 的优先队列（小顶堆）

INF = 10**6  # 表示无穷大的值

# 输入 n（节点数），m（边数），start（起点）
n, m, start = map(int, input().split())

# 构建邻接表：graph[u] 存储 (v, w)，表示 u 到 v 的边权重为 w
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))

# 初始化最短距离数组 dis，所有节点初始距离为无穷大
dis = [INF] * (n + 1)
dis[start] = 0  # 起点的距离为 0

# 优先队列（小顶堆），存储 (当前距离, 节点)
pq = []
heapq.heappush(pq, (0, start))  # 将起点加入堆中，初始距离为 0

# Dijkstra 主循环
while pq:
    d, u = heapq.heappop(pq)  # 弹出距离最小的节点 u

    # 如果当前距离大于最短距离，跳过（避免重复计算）
    # if d > dis[u]:
    #     continue

    # 遍历节点 u 的所有相邻节点 v
    for v, w in graph[u]:
        if dis[v] > dis[u] + w:  # 如果从 u 到 v 的距离更短
            dis[v] = dis[u] + w  # 更新最短距离
            heapq.heappush(pq, (dis[v], v))  # 将更新后的 (距离, 节点) 加入堆中

# 输出结果
for i in range(1, n + 1):
    if dis[i] == INF:  # 如果某节点不可达，输出无穷大
        print((1 << 31) - 1, end=" ")  # 输出 2^31 - 1（相当于 C++ 的 INT_MAX）
    else:
        print(dis[i], end=" ")
print()