from collections import deque


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        if n <= 0:
            return []

        result: list[str] = []
        queue = deque([("", 0, 0)])

        while queue:
            current, open_cnt, close_cnt = queue.popleft()

            if len(current) == 2 * n:
                result.append(current)
                continue

            if open_cnt < n:
                queue.append((current + "(", open_cnt + 1, close_cnt))

            if close_cnt < open_cnt:
                queue.append((current + ")", open_cnt, close_cnt + 1))

        return result