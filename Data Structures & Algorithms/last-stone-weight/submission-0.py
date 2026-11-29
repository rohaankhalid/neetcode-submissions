class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1:
            return stones[0]

        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            x = heapq.heappop(stones)
            y = heapq.heappop(stones)
            if x != y:
                heapq.heappush(stones, x - y)

        return -stones[0] if stones else 0

'''
[2,2,3,4,6]

[2,2,3]
x=6 
y=4

[2,2,2,3]

[2,2]
x=3
y=2

[1,2,2]


'''
