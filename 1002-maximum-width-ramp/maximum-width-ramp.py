class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        stok = []
        for i, v in enumerate(nums):
            if not stok or nums[stok[-1]] > v:
                stok.append(i)
        ans = 0
        for i in range(len(nums) - 1, -1, -1):
            while stok and nums[stok[-1]] <= nums[i]:
                ans = max(ans, i - stok.pop())
            if not stok:
                break
        return ans