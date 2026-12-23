class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        def dfs(course):
            if course in visited:
                return False
            visited.add(course)

            if course in dep: 
                for preq in dep[course]:
                    if not dfs(preq):
                        return False

            if course in dep:
                dep[course] = {}
            visited.remove(course)
            return True

        dep = {}
        visited = set()

        for pair in prerequisites:
            course, preq = pair

            if course not in dep:
                dep[course] = {preq}
            else:
                dep[course].add(preq)
        
        for course in dep:
            if not dfs(course):
                return False 
        return True 