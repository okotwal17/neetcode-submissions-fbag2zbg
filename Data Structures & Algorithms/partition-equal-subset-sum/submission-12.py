class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        subsets = set([0])
        half = sum(nums) / 2
        for num in nums:
            copy = subsets.copy()
            for item in copy:
                if item + num == half:
                    return True
                subsets.add(item + num)
        return False