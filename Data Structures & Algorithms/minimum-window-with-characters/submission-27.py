class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""    

        def getIdx(char: str) -> int: # consider upper char too extend to 52 slots
            return ord(char) - ord('A') + 26 if char.isupper() else ord(char) - ord('a')

        t_freq, window_freq = 52 * [0], 52 * [0]

        t_mask = 0
        for i in range(len(t)):
            idx = getIdx(t[i])
            t_freq[idx] += 1
            t_mask |= 1 << idx # set bit idx to 1 to the t_mask

        window_mask = 0
        l = 0
        best_len = float("inf")
        best_start = 0

        for r, ch in enumerate(s):
            idx = getIdx(ch)
            window_freq[idx] += 1

            # flip bit idx ON exact moment window satisfies t_freq[idx]
            if t_freq[idx] > 0 and window_freq[idx] == t_freq[idx]:
                window_mask |= 1 << idx

            # while bit_mask check passes, check for shorter valid substring
            while (window_mask & t_mask) == t_mask:
                if (r - l + 1) < best_len:
                    best_len = r - l + 1
                    best_start = l
                
                left_idx = getIdx(s[l])
                window_freq[left_idx] -= 1

                # flip bit idx OFF exact moment window drops below t_freq[idx]
                if t_freq[left_idx] > 0 and window_freq[left_idx] < t_freq[left_idx]:
                    window_mask &= ~(1 << left_idx)
                l += 1      
    
        return "" if best_len == float("inf") else s[best_start : best_start + best_len]
