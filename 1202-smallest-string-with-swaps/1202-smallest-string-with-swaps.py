
from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> None:
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_b] = root_a

        # Connect the indices
        for a, b in pairs:
            union(a, b)

        # Collect connected groups
        groups = defaultdict(list)

        for i in range(len(s)):
            root = find(i)
            groups[root].append(i)

        # Sort characters within each group
        result = list(s)

        for indexes in groups.values():
            chars = sorted(s[i] for i in indexes)

            for i, char in zip(sorted(indexes), chars):
                result[i] = char

        return "".join(result)
