class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        arr = []
        l = len(nums)

        for i in range(0, l):
            if nums[i] % 2 == 0:
                arr.append(0)
            else:
                arr.append(1)

        return sorted(arr)