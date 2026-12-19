class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # impossible case
        if len(s1) > len(s2):
            return False
        
        l, r = 0, len(s1) - 1
        s1Freq = 26 * [0]
        windowFreq = 26 * [0]

        for i in range(len(s1)):
            s1Freq[ord(s1[i]) - ord('a')] += 1
        for i in range(len(s1)):
            windowFreq[ord(s2[i]) - ord('a')] += 1


        # maintain window as a slide across
        while r < len(s2) - 1:
            if s1Freq == windowFreq:
                return True
            windowFreq[ord(s2[l]) - ord('a')] -= 1
            l += 1
            r += 1
            windowFreq[ord(s2[r]) - ord('a')] += 1
            # print(windowFreq)
        
        # check again at end of while loop
        return s1Freq == windowFreq 

