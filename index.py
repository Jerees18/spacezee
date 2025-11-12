def canFinsh(numCourses,prerequisites):
    graph={i: [] for i in range(numCourses)}
    for a,b in prerequisites:
        graph[b].append(a)

    visiting = set()
    visited = set()

    def dfs(course):
        if course in visiting:
            return False
        
        if course in visited:
            return True

        visiting.add(course)

        for next_course in graph[course]:
            if not dfs(next_course):
                return False

        visiting.discard(course)
        visited.add(course)
        return True

    for c in range(numCourses):
        if not dfs(c):
            return False
        
    return True


print(canFinsh(2,[[1,0]]))
print(canFinsh(2,[[1,0],[0,1]]))