class Solution:
    def trap(self, height: List[int]) -> int:
        
        lenHeight = len(height) - 1
        infoDict = [[n, 0, 0] for n in height]
        # print(infoDict)
        infoDict[0][1], infoDict[lenHeight][2] = height[0], height[lenHeight]
        for i in range(1, len(height)):
            infoDict[i][1] = max(height[i], infoDict[i - 1][1])
        reversedInfoDict = infoDict[::-1]
        # print(reversedInfoDict)
        for i in range(1, len(height)):
            reversedInfoDict[i][2] = max(reversedInfoDict[i][0], reversedInfoDict[i - 1][2])
        infoDict = reversedInfoDict[::-1]
        # print(infoDict)
        totalRain = 0
        for sublist in infoDict:
            if sublist[0] >= sublist[1] or sublist[0] >= sublist[2]:
                continue
            totalRain += (min(sublist[1], sublist[2]) - sublist[0])
        # print(totalRain)
        return totalRain

            
