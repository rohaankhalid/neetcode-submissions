class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l, total, res = 0, 0, 0
        count = {}

        for r in range(len(fruits)):
            count[fruits[r]] = 1 + count.get(fruits[r], 0)
            total += 1

            while len(count) > 2:
                f = fruits[l]
                total -= 1
                count[f] -= 1
                l += 1

                if not count[f]:
                    count.pop(f)

            res = max(res, total)

        return res