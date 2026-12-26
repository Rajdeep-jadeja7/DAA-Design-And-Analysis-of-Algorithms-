class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        off=[]
        for i in bulbs:
            if i not in count:
                count[i]=1
            else:
                count[i]+=1
        for  k,v in count.items():
            if v%2!=0:
                off.append(k)
        off.sort()        
        return off      

            