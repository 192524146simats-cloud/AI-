
# Experiment 1: 8-Puzzle Problem

from collections import deque

start = (1,2,3,4,0,6,7,5,8)
goal = (1,2,3,4,5,6,7,8,0)

q = deque([(start, [])])
visited = set()

while q:
    state, path = q.popleft()

    if state == goal:
        print("Solution:", path + [state])
        break

    if state not in visited:
        visited.add(state)
        i = state.index(0)

        for j in [i-3, i+3, i-1, i+1]:
            if 0 <= j < 9 and abs(i//3-j//3) + abs(i%3-j%3) == 1:
                s = list(state)
                s[i], s[j] = s[j], s[i]
                q.append((tuple(s), path + [state]))
