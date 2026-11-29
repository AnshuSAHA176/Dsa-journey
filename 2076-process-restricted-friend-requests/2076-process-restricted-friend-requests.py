
from collections import defaultdict

class Solution:
    def friendRequests(self, n, restrictions, requests):

        adj = defaultdict(set)
        friends = defaultdict(set)

        for u, v in restrictions:
            adj[u].add(v)
            adj[v].add(u)

        def get_group(node, visited):
            visited.add(node)

            for nei in friends[node]:
                if nei not in visited:
                    get_group(nei, visited)

            return visited

        result = []

        for u, v in requests:

            group_u = get_group(u, set())
            group_v = get_group(v, set())

            restricted = False

            for person in group_u:
                if adj[person] & group_v:
                    restricted = True
                    break

            if restricted:
                result.append(False)
                continue

            friends[u].add(v)
            friends[v].add(u)

            result.append(True)

        return result
