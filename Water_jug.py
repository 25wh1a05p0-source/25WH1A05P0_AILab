A = int(input("Enter Jug 1 capacity: "))
B = int(input("Enter Jug 2 capacity: "))
target = int(input("Enter target amount: "))
stack = [(0, 0)]
visited = set()
while stack:
    x, y = stack.pop()
    if (x, y) in visited:
        continue
    visited.add((x, y))
    print("Jug 1:", x, "Jug 2:", y)
    if x == target or y == target:
        print("Target reached!")
        break
    # Fill Jug 1
    if (A, y) not in visited:
        stack.append((A, y))
    # Fill Jug 2
    if (x, B) not in visited:
        stack.append((x, B))
    # Empty Jug 1
    if (0, y) not in visited:
        stack.append((0, y))
    # Empty Jug 2
    if (x, 0) not in visited:
        stack.append((x, 0))
    # Pour Jug 1 into Jug 2
    pour = min(x, B - y)
    if (x - pour, y + pour) not in visited:
        stack.append((x - pour, y + pour))
    # Pour Jug 2 into Jug 1
    pour = min(y, A - x)
    if (x + pour, y - pour) not in visited:
        stack.append((x + pour, y - pour))
else:
    print("Target cannot be reached")