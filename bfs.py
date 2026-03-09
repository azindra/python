#bfs
#v,adjacency list: graph ,e,startvertx
from collections import deque
v=int (input("enter vertex"))
graph={i:[] for i in range(v)}
e=int(input("enter edge "))
print("edges uv :")
for i in range(e):
    u,v1=map(int,input().split())
    graph[u].append(v1)
    graph[v1].append(u)

start=int(input("enter the starting vertex"))
visited =set()
queue=deque([start])
visited.add(start)
print("bfs traversal ")
while queue:
    node = queue.popleft()
    print(node , end =" ")
    for n in graph[node]:
        if n not in visited:
            visited.add(n)
            queue.append(n)



