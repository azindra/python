v = int (input("enter  no of vertex :"))
graph ={ i:[] for i  in range (v)}
e = int (input ("enter the edges: "))
print ("enter the edges u v :")
for i in range(e):
    u,v1=map(int,input().split())
    graph[u].append(v1)
    graph[v1].append(u)

start=int(input("enter the start vertex"))
visited = set()
def dfs(node):
    visited.add(node)
    print(node,end= " ")
    for n in graph[node]:
       if n not in visited:
           dfs(n)
print("dfs traversal :")
dfs(start)
          
          
