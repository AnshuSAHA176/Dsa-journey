class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        min_diff = float('inf')
        min_idx = 0
        prefix=[0]*n
        prefix[0]=nums[0]
        for i in range(1,n):
            prefix[i]=prefix[i-1]+nums[i]
        for i in range(n):
            left=prefix[i]//(i+1)
            right = 0 if i == n-1 else (prefix[n-1]-prefix[i])//(n-i-1)
            avg=abs(left-right)
            print(avg)
            
            if avg < min_diff:
                min_diff = avg
                min_idx = i
        return min_idx