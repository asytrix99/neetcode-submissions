class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {i : [] for i in range(len(nums) + 1)} 
        element_dict = {n : 0 for n in list(set(nums))}

        for n in nums:
            element_dict[n] += 1
        for i, j in element_dict.items():
            freq[j].append(i)

        res = []
        pre_flattened = list(freq.values())
        flattened = [n for sublist in pre_flattened for n in sublist]
        
        for i in range(k):
            res.append(flattened[len(flattened) - i - 1])
        return res