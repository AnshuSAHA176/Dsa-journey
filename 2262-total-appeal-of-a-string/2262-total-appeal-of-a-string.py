class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        total_lenght = 0
        last = {}
        for i, chr in enumerate(s):
            prev = last.get(chr, -1)
            total_lenght += (i - prev) * (n - i)
            last[chr] = i

        return total_lenght