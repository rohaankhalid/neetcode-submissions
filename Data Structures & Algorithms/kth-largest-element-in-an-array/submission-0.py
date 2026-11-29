class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        negNums = [-num for num in nums]
        heapq.heapify(negNums)

        while k > 1:
            heapq.heappop(negNums)
            k -= 1

        return -heapq.heappop(negNums)

'''
[2,3,1,5,4]
-2,-3,-1,-5,-4

-5,-4,-3,-2,-1
'''