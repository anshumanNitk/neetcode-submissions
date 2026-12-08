class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        valid_combo = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        trace = []
        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                trace.append(s[i])
            elif s[i] in valid_combo:
                if trace and trace[-1] == valid_combo[s[i]]:
                    trace.pop()
                else:
                    return False
        return len(trace) == 0