class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for edge in edges:
            n1, n2 = edge
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        visited = set()
        stk = [(0, None)]

        while stk:
            cur, parent = stk.pop()
            visited.add(cur)

            for neigh in adj[cur]:
                if neigh != parent:
                    if neigh in visited:
                        return False
                    stk.append((neigh, cur))
        return len(visited) == n


