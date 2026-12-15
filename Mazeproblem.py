from collections import deque
maze = [
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [1, 1, 0, 0],
    [0, 0, 0, 0]
]
start = (0, 0)
goal = (3, 3)
queue = deque([start])
visited = [start]
parent = {start: None}
directions = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)

]
while queue:
    x, y = queue.popleft()
    if (x, y) == goal:
        break
    for fx, fy in directions:
        nx = x + fx
        ny = y + fy

        if (0 <= nx < 4 and
            0 <= ny < 4 and
            maze[nx][ny] == 0 and
            (nx, ny) not in visited):

            queue.append((nx, ny))
            visited.append((nx, ny))
            parent[(nx, ny)] = (x, y)

else:
    print("Goal not reachable")
    exit()

# Find the shortest path

path = []
current = goal

while current is not None:
    path.append(current)
    current = parent[current]

path.reverse()

print("Path:", path)

# Calculate shortest path cost
cost = len(path) - 1

print("Minimum cost:", cost)
