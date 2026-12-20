func subArrayRanges(nums []int) int64 {
    answer:=0
	n:=len(nums)
	for left:=0;left<n;left++{
		max_lenght:=math.MinInt
		min_lenght:=math.MaxInt

		for right:=left;right<n;right++{
			min_lenght=min(min_lenght,nums[right])
			max_lenght=max(max_lenght,nums[right])
			answer+=max_lenght-min_lenght
		}
	}
	return  int64(answer)
}