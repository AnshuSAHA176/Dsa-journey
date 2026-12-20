class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 0
        
        for left in range(n):
            min_lenght = float("inf")
            max_lenght = float("-inf")
            for right in range(left, n):
                
                min_lenght = min(min_lenght, nums[right])
                max_lenght = max(max_lenght, nums[right])
                answer += max_lenght - min_lenght
              
       
        return answer