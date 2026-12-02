class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        chars: list[str] = []

        while columnNumber > 0:
            columnNumber -= 1
            remainder = columnNumber % 26
            chars.append(chr(ord("A") + remainder))
            columnNumber //= 26

        chars.reverse()
        return "".join(chars)