class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        from collections import defaultdict, Counter

        graph = defaultdict(list)
        indegree = Counter()
        outdegree = Counter()
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1
        print(graph)
        start = pairs[0][0]
        print(f"outgoing:- {outdegree}")
        print(f"incoming:- {indegree}")
        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break
        print(start)
        result = []

        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)
            result.append(node)

        print(f"result {result}")
        dfs(start)

        result.reverse()

        answer = []
        for i in range(len(result) - 1):
            answer.append([result[i], result[i + 1]])
        return answer
