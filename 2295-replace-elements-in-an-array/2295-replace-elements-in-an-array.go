

func arrayChange(nums []int, operations [][]int) []int {
    position:=make(map[int]int,len(nums))
	for i,num := range nums{
		position[num]=i
	}
	for _,op := range operations{
		oldval,newval:=op[0],op[1]
		idx:=position[oldval]
		nums[idx]=newval
		position[newval]=idx
		delete(position,oldval)
	}
	return  nums

}