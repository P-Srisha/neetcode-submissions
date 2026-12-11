class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = collections.defaultdict(list)
        tickets.sort()
        for src, dst in tickets[::-1]:
            adj[src].append(dst)

        res = []

        def hierholzer(node):
            while adj[node]:
                nextNode = adj[node].pop()
                hierholzer(nextNode)
            res.append(node)

        hierholzer("JFK")
        return res[::-1]