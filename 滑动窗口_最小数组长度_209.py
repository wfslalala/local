from typing import List

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        ans = n + 1  # 也可以写 inf, ans是最小长度，初始化为n+1
        s = left = 0  #子数组和,左端点

        # 枚举加入子数组右端点进入子数组,增加子数组和
        for right, x in enumerate(nums):  # 枚举子数组右端点
            s += x
            print(f"扩展右边界到索引 {right}，当前右端点元素为 {x}，窗口和为 {s}")
            while s >= target:  # 直到子数组满足要求大于=target
                ans = min(ans, right - left + 1)
                print(f"满足条件子数组>target，当前窗口为 {nums[left:right+1]}，长度为 {right - left + 1}")
                s -= nums[left]#开始尝试缩小子数组,循环到最短满足要求的子数组,然后退出循环移动右端点
                left += 1  # 左端点右移
                print(f"--求最小子数组,收缩左边界到索引 {left}，窗口和为 {s}")
        return ans if ans <= n else 0

target = 7
nums = [2, 3, 1, 2, 4, 3]
solution = Solution()
ans = solution.minSubArrayLen(target, nums)
print(f"最终结果: {ans}")
