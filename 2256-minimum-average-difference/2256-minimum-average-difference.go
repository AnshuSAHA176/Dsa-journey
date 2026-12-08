import "math"


func minimumAverageDifference(nums []int) int {
	n:=len(nums)
	min_avg:=math.MaxInt
	min_idx:=0
	prefix:=make([]int,n)

	prefix[0]=nums[0]
	for i:=1;i<n;i++{
		prefix[i]=prefix[i-1]+nums[i]
	}
	for i:=0;i<n;i++{
		left:=prefix[i]/(i+1)
		
		right:=0
		if i<n-1{
			right=(prefix[n-1]-prefix[i])/(n-i-1)
		}
		avg:=math.Abs(float64(left)-float64(right))
		if min_avg>int(avg){
			min_avg=int(avg)
			min_idx=i
		}

		
		
	}
	return  min_idx
}