class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        num = list(range(26))
        num_set = dict.fromkeys(num, 0)
        for c in s:
            num_set[ord(c) - ord('a')] += 1
        for c in t:
            num_set[ord(c) - ord('a')] -= 1
        if num_set == dict.fromkeys(num, 0):
            return True
        return False