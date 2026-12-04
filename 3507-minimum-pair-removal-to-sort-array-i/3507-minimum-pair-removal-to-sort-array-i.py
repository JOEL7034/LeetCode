class Solution:

    def minimumPairRemoval(self, nums: list[int]) -> int:
        arr = list(nums)
        ops = 0

        def is_non_decreasing(a: list[int]) -> bool:
            return all(a[i - 1] <= a[i] for i in range(1, len(a)))

        while not is_non_decreasing(arr):
            best_idx = 0
            best_sum = arr[0] + arr[1]

            for i in range(1, len(arr) - 1):
                pair_sum = arr[i] + arr[i + 1]
                if pair_sum < best_sum:
                    best_sum = pair_sum
                    best_idx = i

            arr[best_idx : best_idx + 2] = [best_sum]
            ops += 1

        return ops