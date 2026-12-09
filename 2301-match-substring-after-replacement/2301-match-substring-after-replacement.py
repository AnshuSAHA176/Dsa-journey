from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        hash_map = defaultdict(set)

        for a, b in mappings:
            hash_map[a].add(b)
        print(hash_map)
        m = len(sub)
        n = len(s)

        for i in range(n - m + 1):
            matched = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in hash_map[sub[j]]:
                    matched = False
                    break

            if matched:
                return True

        return False
