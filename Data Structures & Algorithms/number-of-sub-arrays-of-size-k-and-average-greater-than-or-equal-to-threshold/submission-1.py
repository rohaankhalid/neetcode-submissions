class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        count = 0
        l, r = 0, k - 1
        curSum = sum(arr[:k - 1])

        while r < len(arr):
            curSum += arr[r]
            if curSum / k >= threshold:
                count += 1
                
            curSum -= arr[l]
            l += 1
            r += 1

        return count

            
            