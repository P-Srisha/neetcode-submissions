class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        indegrees = defaultdict(int)
        preqs = defaultdict(set)

        n = len(words)

        for word in words:
            for c in word:
                indegrees[c] = 0

        for i in range(n):
            for j in range(i + 1, n):

                l1, l2 = len(words[i]), len(words[j])
                p1, p2 = 0, 0   
                
                while p1 < l1 and p2 < l2 and words[i][p1] == words[j][p2]:
                    p1 += 1
                    p2 += 1

                if p1 == l1 or p2 == l2: 
                    if l1 > l2:
                        return ""
                    continue

                c1 = words[i][p1]
                c2 = words[j][p2]
                if c2 not in preqs[c1]:
                    indegrees[c2] += 1
                    preqs[c1].add(c2)

        print(preqs)
        print(indegrees)

        def topSort():
            q = collections.deque([i for i in indegrees if indegrees[i] == 0])
            print(q)

            res = ""
            while q:
                c = q.popleft()
                res += c

                for nei in preqs[c]:
                    indegrees[nei] -= 1
                    if indegrees[nei] == 0:
                        q.append(nei)

            return res if len(res) == len(indegrees) else ""

        return topSort()