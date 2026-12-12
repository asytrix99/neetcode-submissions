class Solution:
    def longestConsecutive(self, nums: List[int]) -> int: 
        if not nums:
            return 0
            
        longest = 1
        hashSet = set(nums)

        for n in hashSet:
            # only start counting if start of sequence
            if n - 1 not in hashSet:
                count = 1
                while n + count in hashSet:
                    count += 1
                if count > longest:
                    longest = count
        return longest
