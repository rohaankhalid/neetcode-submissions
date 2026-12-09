class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while r >= l:
            mid = (r + l) // 2

            hours = 0
            for pile in piles:
                hours += math.ceil(pile / mid)

            if hours <= h:
                res = min(res, mid)
                r = mid - 1

            if hours > h:
                l = mid + 1

        return res

