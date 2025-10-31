n, m = map(int, input().split())
cost_map = [[10001 for _ in range(n + 1)] for _ in range(n + 1)]
path_cost = [10001 for i in range(n + 1)]
path_cost[1] = 0
visited = set()
for i in range(m):
    a, b, cost = map(int, input().split())
    if a != b:
        cost_map[a][b] = cost_map[b][a] = min(cost_map[a][b], cost)
for _ in range(n):
    min_cost = 10001
    current_node = -1
    for i in range(1, n + 1):
        if i not in visited and min_cost > path_cost[i]:
            min_cost = path_cost[i]
            current_node = i

    if current_node == -1:
        print("Can't build the MST")
        exit()

    visited.add(current_node)
    for i in range(1, n + 1):
        if i not in visited and path_cost[i] > cost_map[current_node][i]:
            path_cost[i] = cost_map[current_node][i]

if len(visited) == n:
    print(sum(path_cost[1:]))
else:
    print("Can't build the MST")