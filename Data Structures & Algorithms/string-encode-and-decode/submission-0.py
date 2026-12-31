class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s):04d}{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        out, i = [], 0
        while i < len(s):
            n = int(s[i:i+4])
            out.append(s[i+4 : i+4+n])
            i += 4 + n
        return out
