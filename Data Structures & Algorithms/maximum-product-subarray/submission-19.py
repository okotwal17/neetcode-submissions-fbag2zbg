class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minProduct, maxProduct, maxResult = 1, 1, max(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                maxProduct, minProduct = 1, 1
            temp = maxProduct
            maxProduct = max(minProduct * nums[i], maxProduct * nums[i], nums[i])
            minProduct = min(temp * nums[i], minProduct * nums[i], nums[i])
            maxResult = max(maxProduct, minProduct, maxResult)
        return maxResult