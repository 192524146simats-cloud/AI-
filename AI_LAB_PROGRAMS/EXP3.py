
# Experiment 3: Water Jug Problem

from collections import deque

q = deque([(0, 0)])
visited = set()

while q:
    a, b = q.popleft()

    if (a, b) in visited:
        continue
    visited.add((a, b))

    print(a, b)

    if a == 2 or b == 2:
        print("Goal Reached")
        break

    q.extend([
        (4, b), (a, 3), (0, b), (a, 0),
        (a-min(a, 3-b), b+min(a, 3-b)),
        (a+min(b, 4-a), b-min(b, 4-a))
    ])
