class Solution:
    def maxSum(self, nums: List[int]) -> int:
        # Get unique positive elements
        positive = set(x for x in nums if x > 0)
        if positive:
            return sum(positive)
        # If no positive, return maximum element (including 0 or least negative)
        return max(nums)