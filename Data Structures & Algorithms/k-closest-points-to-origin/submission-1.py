class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def dist(x, y):
            return math.sqrt(x ** 2 + y ** 2)
            
        heap = []

        for x, y in points:
            d = dist(x, y)  
            obj = [-d, [x, y]]

            heapq.heappush(heap, obj)

            if len(heap) > k:
                heapq.heappop(heap)
            
        return [val[1] for val in heap]