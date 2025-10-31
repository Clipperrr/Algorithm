def resource_allocation(k, n, requirements, resource_pool):

    required = [0] + requirements
    resources = [[] for _ in range(k + 1)]

    for resource in resource_pool:
        types = resource[1:]
        for t in types:
            resources[t].append(resource[0])

    for t in range(1, k + 1):
        resources[t].sort()

    used = set()
    result = [[] for _ in range(k + 1)]

    def backtrack(type_id):
        if type_id > k:
            return True
        if len(result[type_id]) >= required[type_id]:
            return backtrack(type_id + 1)
        for res in resources[type_id]:
            if res not in used:
                used.add(res)
                result[type_id].append(res)
                if backtrack(type_id):
                    return True
                used.remove(res)
                result[type_id].pop()
        return False


    if backtrack(1):
        output = []
        for i in range(1, k + 1):
            output.append(f"{i}: {' '.join(map(str, sorted(result[i])))}")
        return "\n".join(output)
    else:
        return "No Solution!"


k, n = map(int, input().split())
requirements = list(map(int, input().split()))
resource_pool = [list(map(int, input().split())) for _ in range(n)]

print(resource_allocation(k, n, requirements, resource_pool))
