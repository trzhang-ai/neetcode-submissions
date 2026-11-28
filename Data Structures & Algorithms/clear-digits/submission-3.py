class Solution:
    def clearDigits(self, s: str) -> str:
        output = []
        i = 0
        while i < len(s):
            if s[i].isalpha():
                output.append(s[i])
            else:
                output.pop()
            i += 1
        return ''.join(output)

