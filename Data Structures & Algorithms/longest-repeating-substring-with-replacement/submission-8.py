class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = res = 0
        freq = {}
        maxF = 0

        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            # freq[s[r]] grabbed here is already updated
            # so ensures maxF is always updated for every character
            maxF = max(maxF, freq[s[r]])

            # though maxF can be stale, we have already been tracking
            # the most frequent letter long the way
            while (r - l + 1) - maxF > k:
                freq[s[l]] -= 1
                l += 1
            
            # update the max substring after maximum replacements
            res = max(res, r - l + 1)

        return res
        
        