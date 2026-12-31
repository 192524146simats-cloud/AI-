
import heapq

graph = {
    'A':[('B',1),('C',4)],
    'B':[('D',2)],
    'C':[('F',3)],
    'D':[('G',3)],
    'F':[('G',2)],
    'G':[]
}

q = [(0, 'A', ['A'])]

while q:
    cost, node, path = heapq.heappop(q)

    if node == 'G':
        print("Path:", path)
        print("Cost:", cost)
        break

    for n, w in graph[node]:
        heapq.heappush(q, (cost+w, n, path+[n]))
