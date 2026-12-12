class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for s in strs:
            alphabet = [0] * 26
            for i in range(len(s)):
                alphabet[ord(s[i]) - ord('a')] += 1
            alphabet = tuple(alphabet)
            if alphabet in seen:
                seen[alphabet].append(s)
            else:
                seen[alphabet] = [s]
        res = []
        for l in list(seen.values()):
            res.append(l)
        return res