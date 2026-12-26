class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen={}
        answer=[]
        for bulb in bulbs:
            if bulb in seen:
                seen[bulb]+=1
            else:
                seen[bulb]=1
        for key,val in seen.items():
            if val%2!=0:
                answer.append(key)
            else:
                continue
        return sorted(answer)