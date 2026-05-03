graph = { 
    'A': ['B', 'C', 'D'], 
    'B': ['E', 'F'], 
    'C': ['G'], 
    'D': ['H'], 
    'E': [], 
    'F': [], 
    'G': [], 
    'H': [] 
} 

# Initializing empty set

visited = set()

def dfs(visited, graph, node):
    if node not in visited:
        print(node)
        visited.add(node)
        for neighbor in graph[node]:
            dfs(visited, graph, neighbor)

# output

print("DFS Traversal :")
dfs(visited, graph, "A")