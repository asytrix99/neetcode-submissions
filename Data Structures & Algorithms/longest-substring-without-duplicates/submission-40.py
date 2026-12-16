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
                seen.remove(s[l])
                l += 1

        return maxL            

