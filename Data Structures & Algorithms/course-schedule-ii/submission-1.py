class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = {i : 0 for i in range(numCourses)}
        preqs = collections.defaultdict(list)

        for course in prerequisites:
            indegrees[course[0]] += 1
            preqs[course[1]].append(course[0])

        q = collections.deque([i for i in indegrees if indegrees[i] == 0])

        result = []
        count = 0

        while q:
            c = q.popleft()
            result.append(c)
            count += 1

            for preq in preqs[c]:
                indegrees[preq] -= 1
                if indegrees[preq] == 0:
                    q.append(preq)

        return result if count == numCourses else []