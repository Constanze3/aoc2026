
with open("input8.txt", "r") as f:
    seed = f.readline().strip().split(" ")[1]
    start = int(f.readline().strip().split(" ")[2])
    length = int(f.readline().strip().split(" ")[2])

start += 100000000000000

rs = []
ds = []

d = 1
while True:
    rs.append(start)
    ds.append(d)

    l = len(seed)
    a = 0
    while l < start:
        a += 1
        l += a

    if a < length:
        break

    offset = l - start
    start = a + offset
    d *= -1

for i in reversed(range(len(rs))):
    r = rs[i]
    d = ds[i]

    print(f"r {r}")
    print(f"d {d}")

    start = r
    s = list(seed)
    i = 1

    while len(s) < start + length:
        sl = list(reversed(list(s[i-1:i-1+i])))
        s += sl
        i += 1

    print(f"start {s[start - 1]}")
    if 0 < d:
        print("".join(s[start - 1:start - 1 + length]))
    else:
        # print("".join(s[start - length:start]))
        print("".join(reversed(s[start - length:start])))
    print()

