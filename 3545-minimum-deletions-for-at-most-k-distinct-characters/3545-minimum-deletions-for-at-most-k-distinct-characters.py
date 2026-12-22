class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        frequency={}
        for chr in s:
            print(chr)
            if chr in frequency:
                
                frequency[chr]+=1
            else:
                frequency[chr]=1
        if len(frequency) <= k:
            return 0
        frequencies = sorted(frequency.values())
        print(frequencies)
        i=0
        deletions = 0
        remove=len(frequency)-k
        for i in range(remove):
            deletions+=frequencies[i]
        return deletions