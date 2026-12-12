class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        present = set()
        for n in nums:
            if n in present:
                return True
            present.add(n)
        return False

