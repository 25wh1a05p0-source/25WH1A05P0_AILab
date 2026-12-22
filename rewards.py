graph={
    'A': ['B', 'C'],
    'B': ['D'],
    'C':['A'],
    'D':['B']
}
reward={
    'A':0,
    'B':5,
    'C':3,
    'D':10
}
stack = ['A']
visited = set()
total_reward = 0

while stack:
    node = stack.pop()

    if node not in visited:
        visited.add(node)

        

        total_reward += reward[node]
    

        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)
print("Visited nodes:", visited)
print("reward values:", [reward[node] for node in visited]
)
print("Total reward:", total_reward)
    