class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        prefix = [0] * (n + 1)
        suffix = [0] * (n + 1)

        # Find earliest matching positions
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                prefix[i + 1] = m + 1
            else:
                j += 1
                prefix[i + 1] = j

        # Already a subsequence
        if prefix[n] <= m:
            return True

        # Find latest matching positions
        j = m - 1
        suffix[n] = m

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                suffix[i] = -1
            else:
                suffix[i] = j
                j -= 1

        # Try replacing each character
        for i in range(n):
            if prefix[i] < suffix[i + 1]:
                return True

        return False