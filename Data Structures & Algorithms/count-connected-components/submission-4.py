class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def dfs(node):
            stk = [node]

            while stk:
                node = stk.pop()
                for neigh in dep[node]:
                    if visited[neigh] == -1:
                        visited[neigh] = connected
                        stk.append(neigh)

        dep = defaultdict(list)
        for edge in edges:
            A, B = edge

            dep[A].append(B)
            dep[B].append(A)
        
        visited = [-1] * n
        connected = 0

        for i in range(n):
            if visited[i] == -1:
                connected += 1
                visited[i] = connected
                dfs(i)
        
        return connected