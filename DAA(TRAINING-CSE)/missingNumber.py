class Solution:
    def missingNumber(self, nums):
        n = len(nums)

        expected = n * (n + 1) // 2
        actual = sum(nums)

        return expected - actual
sol = Solution()
nums = [0,1,2]
print(sol.missingNumber(nums))
