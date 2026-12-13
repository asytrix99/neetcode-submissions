class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums)):
            # break if smallest number is already > 0
            if nums[i] > 0:
                break
            # skip duplicate value if any
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # no need to check 0 to i since relevant triples already considered during previous nums[i] iterations
            l, r = i + 1, len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # skip duplicates for checking next triple for nums[i]
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
            
        return res
        
        # # O(n^2) SPACE SOLUTION:
        #
        # if len(nums) >= 3 and len(set(nums)) == 1 and 0 in set(nums):
        #     return [[0,0,0]]

        # nums.sort()
        # res = []

        # for i in range(len(nums)):
        #     l, r = 0, len(nums) - 1
        #     if i != 0 and nums[i] == nums[i - 1]:
        #         continue

        #     while l < r:
        #         if l == i or nums[l] + nums[r] + nums[i] < 0:
        #             l += 1
        #         elif r == i or nums[l] + nums[r] + nums[i] > 0:
        #             r -= 1
        #         else:
        #             res.append([nums[l], nums[r], nums[i]])
        #             l += 1
        #             r -= 1
        # # prune duplicate triples
        # for i in range(len(res)):
        #     res[i] = tuple(sorted(res[i]))
        # return list(set(res))
        

