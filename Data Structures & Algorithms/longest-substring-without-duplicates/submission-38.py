class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        maxL = 0
        seen = set()

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                maxL = max(maxL, r - l + 1)
                r += 1
            else:
                # remove left since s[l] would've reached max
                # possible valid length e.g. "abcb", we remove
                # a since max valid length of a was "abc" already
                # so we just remove a to get "bcb" then obviously
                # remove first b to get "cb" which is next valid length
                seen.remove(s[l])
                l += 1

        return maxL            

