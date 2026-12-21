class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        list1 = []
        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            n = nums[i]
            if i > 0 and nums[i-1] == nums[i]:
                continue
            while l < r:
                if n + nums[l] + nums[r] < 0:
                    l += 1
                elif n + nums[l] + nums[r] > 0:
                    r -= 1
                else:
                    list1.append([n, nums[l], nums[r]])
                    l += 1
                    while nums[l-1] == nums[l] and l < r:
                        l += 1
        return list1
