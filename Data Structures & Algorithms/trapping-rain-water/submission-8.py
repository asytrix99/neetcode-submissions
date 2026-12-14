class Solution:
    def trap(self, height: List[int]) -> int:
        # concept: we find out how much water EACH COLUMN can hold
        # by setting up prefix and suffix array sums
        lenHeight = len(height) - 1

        # [height, maxLeft, maxRight]
        infoDict = [[n, 0, 0] for n in height]
        infoDict[0][1], infoDict[lenHeight][2] = height[0], height[lenHeight]
        
        # populate prefix maximum array, my maxLeft is the previous' maxLeft
        for i in range(1, len(height)):
            infoDict[i][1] = max(height[i], infoDict[i - 1][1])

        # python slicing creates a shallow copy
        # infoDict and reversedInfoDict share the same array
        # no need to reverse back
        reversedInfoDict = infoDict[::-1]

        # exact same logic as prefix, just reverse
        # populate suffix maximum array, my maxRight is the previous' maxRight
        for i in range(1, len(height)):
            reversedInfoDict[i][2] = max(reversedInfoDict[i][0], reversedInfoDict[i - 1][2])

        totalRain = 0
        # find how much rain cells each column can hold
        # maxLeft AND maxRight have to be taller than current column's height 
        for sublist in infoDict:
            if sublist[0] >= sublist[1] or sublist[0] >= sublist[2]:
                continue
            totalRain += ((min(sublist[1], sublist[2]) - sublist[0]))

        return totalRain

