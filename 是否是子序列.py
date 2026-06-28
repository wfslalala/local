class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_index=0
        s_max=len(s)
        for key,val in enumerate(t):
            print(f"t_index:{key},val:{val}, s_index:{s_index},s_val:{s[s_index]}")
            if val==s[s_index]:
                s_index+=1
                print("success")
        print(f"s_index:{s_index},s_max:{s_max}")
        if s_index==s_max:
            return True

        else:
            return False

s = "axc"
t = "ahbgdc"

solution = Solution()
ans = solution.isSubsequence(s, t)
print(f"最终结果: {ans}")
