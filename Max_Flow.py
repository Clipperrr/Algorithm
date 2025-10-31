def dfs(u, t, parent):
    # 如果找到汇点，返回 True
    if u == t:
        return True

    for v in range(len(capacity)):
        # 只有剩余容量大于 0 且未访问过的节点才能作为增广路径的一部分
        if capacity[u][v] - flow[u][v] > 0 and parent[v] == -1:
            parent[v] = u
            # 如果找到了汇点，返回 True
            if dfs(v, t, parent):
                return True
    return False


def ford_fulkerson(source, sink):
    # 初始化流量矩阵为 0
    global flow
    flow = [[0] * MAX_N for _ in range(MAX_N)]

    max_flow = 0
    parent = [-1] * MAX_N

    # 不断寻找增广路径并更新流量
    while True:
        # 每次都重新设置 parent 数组
        parent = [-1] * MAX_N

        # 使用 DFS 寻找增广路径
        if not dfs(source, sink, parent):
            # 如果没有找到增广路径，则结束
            break

        # 找到增广路径后，更新流量
        path_flow = float('inf')
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v] - flow[u][v])
            v = u

        # 更新流量矩阵
        v = sink
        while v != source:
            u = parent[v]
            flow[u][v] += path_flow
            flow[v][u] -= path_flow  # 反向边减去流量
            v = u

        # 增加到达当前流量的总流量
        max_flow += path_flow

    return max_flow


def calculate_sink_flows():
    source_contributions = {sink: [] for sink in range(1, k + 1)}  # 记录每个汇点的流入源节点

    # 统计每个汇节点的流入情况
    for sink in range(-k - 1, -1):
        for source in range(1, n + 1):
            if flow[source][sink] > 0:
                source_contributions[k + 2 + sink].append(source)

    return source_contributions


k, n = map(int, input().split())
MAX_N = n + 2 + k
# 初始化
capacity = [[0] * MAX_N for _ in range(MAX_N)]
flow = [[0] * MAX_N for _ in range(MAX_N)]
requirements = list(map(int, input().split()))
for i in range(-k - 1, -1):
    capacity[i][-1] = requirements[k + 1 + i]
for i in range(1, n + 1):
    capacity[0][i] = 1
    resource_pool = list(map(int, input().split()))
    for j in range(1, resource_pool[0] + 1):
        capacity[i][-k + resource_pool[j] - 2] = 1


if ford_fulkerson(0, MAX_N - 1) == sum(requirements):
    allocation = calculate_sink_flows()
    for key, resources in allocation.items():
        print(f"{key}: {' '.join(map(str, resources))}")
else:
    print("No Solution!")

