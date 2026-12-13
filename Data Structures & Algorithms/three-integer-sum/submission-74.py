class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # if len(set(nums)) == 1 and 0 in set(nums):
        #     return [[0,0,0]]

        nums = sorted(nums) # [-4,-1,-1,0,1,2]
        print(nums)
        res = []
        for i in range(len(nums)):
            l, r = 0, len(nums) - 1
            if i != 0 and nums[i] == nums[i - 1]:
                continue
            # print(nums[l],nums[r],nums[i])
            while l < r:
                if nums[l] + nums[r] + nums[i] < 0 or l == i:
                    l += 1
                elif nums[l] + nums[r] + nums[i] > 0 or r == i:
                    r -= 1
                else:
                    res.append([nums[l], nums[r], nums[i]])
                    l += 1
                    r -= 1
            # print(l, r, res)
        for i in range(len(res)):
            res[i] = tuple(sorted(res[i]))
        return list(set(res))
        

