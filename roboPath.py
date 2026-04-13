import utils.session
from collections import deque
import heapq

grid = [
    ["S", "R", "L"],
    ["W", "T", "R"],
    ["L", "W", "R"]
]

def describe(cell):
    mapping = {
        "S": "Start Position ",
        "R": "Rocks ",
        "L": "Leaves ",
        "W": "Water ",
        "T": "Treasure "
    }
    return mapping.get(cell, "Unknown")

def find_by_dfs(x, y, visited):
    n = len(grid)

    if x < 0 or y < 0 or x >= n or y >= n or (x, y) in visited:
        return False

    visited.add((x, y))

    print(f"Robot at ({x},{y}) → {describe(grid[x][y])}")

    if grid[x][y] == "T":
        print("Treasure Found!")
        return True

    return (
        find_by_dfs(x + 1, y, visited) or
        find_by_dfs(x - 1, y, visited) or
        find_by_dfs(x, y + 1, visited) or
        find_by_dfs(x, y - 1, visited)
    )

def find_by_bfs(grid):
    n = len(grid)
    queue = deque([(0, 0)])
    visited = set([(0, 0)])

    while queue:
        x, y = queue.popleft()

        print(f"Robot at ({x},{y}) → {describe(grid[x][y])}")

        if grid[x][y] == "T":
            print("Treasure Found!")
            return True

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny))

    return False

def heuristic(x, y, tx, ty):
    return abs(x - tx) + abs(y - ty)

def find_by_astar(grid):
    n = len(grid)

    tx = ty = -1
    for i in range(n):
        for j in range(n):
            if grid[i][j] == "T":
                tx, ty = i, j

    pq = []
    heapq.heappush(pq, (0, 0, 0, 0))

    visited = set()

    while pq:
        f, g, x, y = heapq.heappop(pq)

        if (x, y) in visited:
            continue

        visited.add((x, y))

        print(f"Robot at ({x},{y}) → {describe(grid[x][y])}")

        if grid[x][y] == "T":
            print("Treasure Found!")
            return True

        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in visited:
                g_new = g + 1
                h = heuristic(nx, ny, tx, ty)
                f_new = g_new + h

                heapq.heappush(pq, (f_new, g_new, nx, ny))

    return False

def find_treasure(grid):
    print("\nChoose method:")
    print("1) DFS")
    print("2) BFS")
    print("3) A*")
    print("4) Exit")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return find_treasure(grid)  # recursive retry

    if choice == 1:
        result = find_by_dfs(0, 0, set())
    elif choice == 2:
        result = find_by_bfs(grid)
    elif choice == 3:
        result = find_by_astar(grid)
    elif choice == 4:
        print("Exiting program...")
        return
    else:
        print("Invalid choice!")
        return find_treasure(grid)

    if not result:
        print("Treasure Not Found")

    return find_treasure(grid)


find_treasure(grid)