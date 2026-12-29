class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + str(len(s)) + "#" + s
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        num = ""
        i = 0
        while i < len(s):
            if s[i] != "#":
                num = num + s[i]
            if s[i] == "#":
                l = int(num)
                num = ""
                string = ""
                for n in range(1, l + 1, 1):
                    string = string + s[i + n]
                res.append(string)
                i +=  l
            i += 1
        return res

        