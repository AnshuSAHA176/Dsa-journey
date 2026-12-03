from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Step 1: Assign unique groups to ungrouped items
        group_id = m

        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # Step 2: Build item graph
        graph = [[] for _ in range(n)]

        for item in range(n):
            for prev in beforeItems[item]:
                graph[prev].append(item)

        # Step 3: Build group graph
        group_graph = [[] for _ in range(group_id)]

        for item in range(n):
            for prev in beforeItems[item]:
                if group[item] != group[prev]:
                    group_graph[group[prev]].append(group[item])

        # Step 4: Calculate indegrees
        indegree = [0] * n
        group_indegree = [0] * group_id

        for i in range(n):
            for neighbor in graph[i]:
                indegree[neighbor] += 1

        for i in range(group_id):
            for neighbor in group_graph[i]:
                group_indegree[neighbor] += 1

        # Step 5: Topological sort function
        def topo_sort(graph, indegree):
            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) != len(graph):
                return []

            return result

        # Step 6: Sort groups and items
        sorted_groups = topo_sort(group_graph, group_indegree)
        sorted_items = topo_sort(graph, indegree)

        if not sorted_groups or not sorted_items:
            return []

        # Step 7: Group sorted items
        grouped_items = [[] for _ in range(group_id)]

        for item in sorted_items:
            grouped_items[group[item]].append(item)

        # Step 8: Build final answer
        result = []

        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result