n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]

# Please write your code here.

hang = [[] for _ in range(n+1)]
visited = [1]
count = 0

for k,l in edges:
    hang[k].append(l)
    hang[l].append(k)

def dfs(u):
    global count
    for curr_v in hang[u]:
        if not curr_v in visited:
            count +=1
            visited.append(curr_v)
            dfs(curr_v)

dfs(1)
print(count)