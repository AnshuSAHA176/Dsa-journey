class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        min_index=float("inf")
        for i in range(len(s)):
            if s[i]==s[len(s)-i-1]:
                min_index=min(min_index,i)

        return min_index if min_index!=float("inf") else -1