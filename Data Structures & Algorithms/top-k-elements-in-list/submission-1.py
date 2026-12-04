import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = count.get(n,0) +1
        heap = []
        for n, c in count.items():
            heapq.heappush(heap,(c,n))
            if len(heap) > k:
                heapq.heappop(heap)
        return [n for c, n in heap]