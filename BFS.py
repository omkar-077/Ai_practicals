from collections import deque 
 
def bfs_recursive(queue, visited, graph): 
                                    # Base case: Stop when the queue is empty 
    if not queue: 
        return 
 
                                           # Dequeue the front element of the queue 
    node = queue.popleft() 
    print(node, end=" ")  # Process the current node 
 
                                             # Explore the neighbors of the current node 
    for neighbor in graph[node]: 
        if neighbor not in visited: 
            visited.add(neighbor)       # Mark the neighbor as visited 
            queue.append(neighbor)          # Enqueue the neighbor for future exploration 
 
                                            # Recursive call to process the next element in the queue 
    bfs_recursive(queue, visited, graph) 
 
                             # Graph represented as an adjacency list 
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
# Initialization 
start_node = 'A' 
visited = set()                     # To keep track of visited nodes 
queue = deque([start_node])      # Initialize the queue with the starting node 
visited.add(start_node)     # Mark the starting node as visited 
 
# Call the recursive BFS function 
print("BFS Traversal:") 
bfs_recursive(queue, visited, graph)