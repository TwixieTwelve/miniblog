import sys

input = sys.stdin.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))

size = n
tree = [0] * (2 * size)

# заполняем листья
for i in range(size):
    tree[size + i] = a[i]


# строим дерево
for i in range(size - 1, 0, -1):
    tree[i] = tree[i * 2] + tree[i * 2 + 1]


def update(pos, val):
    pos += size
    tree[pos] = val
    pos //= 2
    while pos:
        tree[pos] = tree[pos * 2] + tree[pos * 2 + 1]
        pos //= 2


def query(l, r):
    res = 0
    l += size
    r += size
    while l < r:
        if l & 1:
            res += tree[l]
            l += 1
        if r & 1:
            r -= 1
            res += tree[r]
        l //= 2
        r //= 2
    return res


out = []
for _ in range(m):
    t, x, y = map(int, input().split())
    if t == 1:
        update(x, y)
    else:
        out.append(str(query(x, y)))

print("res:")
print("\n".join(out))