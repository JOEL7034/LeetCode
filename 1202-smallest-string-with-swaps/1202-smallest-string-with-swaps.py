from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj = defaultdict(list)
        for u, v in pairs:
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * n
        result = list(s)

        def dfs(node: int, component: list[int]) -> None:
            visited[node] = True
            component.append(node)
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs(neighbor, component)

        for i in range(n):
            if not visited[i]:
                indices = []
                dfs(i, indices)
                indices.sort()
                chars = sorted(s[idx] for idx in indices)
                for idx, ch in zip(indices, chars):
                    result[idx] = ch

        return "".join(result)