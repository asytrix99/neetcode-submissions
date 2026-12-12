class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lenNums = len(nums)
        prefix, suffix = [1 for _ in range(lenNums)], [1 for _ in range(lenNums)]

        for i in range(lenNums - 1):
            prefix[i + 1] = prefix[i] * nums[i] 

        reversedNums = nums[::-1]
        for i in range(lenNums - 1):
            suffix[i + 1] = suffix[i] * reversedNums[i]

        res = [1 for _ in range(lenNums)]   
        suffix = suffix[::-1]
        for i in range(lenNums):
            res[i] = suffix[i] * prefix[i]
        return(res)



            