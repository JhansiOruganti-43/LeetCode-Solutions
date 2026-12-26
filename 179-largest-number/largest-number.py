class Solution:
    def largestNumber(self, num: List[int]) -> str:
        num = [str(v) for v in num]
        num.sort(key=cmp_to_key(lambda a, b: 1 if a + b < b + a else -1))
        return "0" if num[0] == "0" else "".join(num)