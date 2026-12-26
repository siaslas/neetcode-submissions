class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        res = []

        def dfs(source):
            if source in visited:
                return False
            if source in completed:
                return True

            visited.add(source)

            for neigh in dep.get(source, []):
                if not dfs(neigh):
                    return False

            visited.remove(source)
            completed.add(source)
            res.append(source)
            return True  

        dep = defaultdict(list) 
        visited, completed = set(), set()

        for preq in prerequisites:
            source, neigh = preq
            dep[source].append(neigh)

        for source in dep:
            if not dfs(source):
                return []
        res.extend(set(range(numCourses)) - set(res))
        return res
        
        

