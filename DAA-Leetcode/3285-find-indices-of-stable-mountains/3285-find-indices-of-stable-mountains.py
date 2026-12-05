class Solution:
    def stableMountains(self, height: List[int], threshold: int) -> List[int]:
        stableMountain=[]

        for i in range(len(height)):
            for j in range(i+1,len(height)):
                if height[i]>threshold:
                    stableMountain.append(j)
                    break
        return stableMountain        
        