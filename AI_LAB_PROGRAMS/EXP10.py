
# A* Search Algorithm

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3)],
    'C': [('G', 5)],
    'D': [('G', 2)],
    'G': []
}

h = {'A': 5, 'B': 4, 'C': 3, 'D': 2, 'G': 0}

def astar(start, goal):
    path = [start]
    cost = 0

    while path[-1] != goal:
        node = path[-1]
        next_node, weight = min(
            graph[node],
            key=lambda x: x[1] + h[x[0]]
        )
        path.append(next_node)
        cost += weight

    return path, cost

path, cost = astar('A', 'G')
print("Path:", path)
print("Cost:", cost)
