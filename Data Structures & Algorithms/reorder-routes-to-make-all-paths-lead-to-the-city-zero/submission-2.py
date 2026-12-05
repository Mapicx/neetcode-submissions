class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]        
        for u, v in connections:
            adj[u].append((v, 1))
            adj[v].append((u, 0))
        
        visit = [False] * n
        queue = deque([0])
        visit[0] = True
        changes = 0

        while queue:
            node = queue.popleft()
            for nei, isforward in adj[node]:
                if visit[nei] == False:
                    visit[nei] = True
                    queue.append(nei)
                    changes += isforward
        return changes


