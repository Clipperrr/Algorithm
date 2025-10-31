open_days = set()
cargo_info = set()
ships = int(input())

for i in range(ships):
    input_data = input().strip()
    ld, rd, days = map(int, input_data.split())
    cargo_info.add((ld, rd, days))

cargo_info_sorted = sorted(cargo_info, key=lambda d: (d[1], d[0]))

print(cargo_info_sorted)
for key in cargo_info_sorted:
    load_time = key[2]

    for j in range(key[0], key[1] + 1):
        if j in open_days:
            load_time -= 1
            if load_time == 0:
                break

    for j in range(key[1], key[0] - 1, -1):
        if load_time == 0:
            break
        if j not in open_days:
            open_days.add(j)
            load_time -= 1

#print(len(open_days),open_days)
print(len(open_days))


