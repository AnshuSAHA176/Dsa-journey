class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Calculate existing bulb coverage
        for i in range(n):
            if lights[i] == 0:
                continue

            left = max(0, i - lights[i])
            right = min(n - 1, i + lights[i])

            diff[left] += 1
            diff[right + 1] -= 1

        # Step 2: Build coverage array
        covered = [False] * n
        current = 0

        for i in range(n):
            current += diff[i]
            covered[i] = current > 0

        # Step 3: Install minimum additional bulbs
        number = 0
        position = 0

        while position < n:
            if covered[position]:
                position += 1
                continue

            number += 1
            position += 3

        return number