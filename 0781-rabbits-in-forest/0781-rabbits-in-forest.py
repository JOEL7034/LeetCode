class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        open_slots: dict[int, int] = {}
        total = 0

        for ans in answers:
            if ans == 0:
                total += 1
            elif open_slots.get(ans, 0) == 0:
                total += ans + 1
                open_slots[ans] = ans
            else:
                open_slots[ans] -= 1

        return total