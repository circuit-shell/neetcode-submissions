func findMaxConsecutiveOnes(nums []int) int {
	count :=0
	currentMax:=0
	for _,v:=range nums {
		if v==1{
			count++
		} else{
			count = 0
		}
		if count > currentMax{
			currentMax=count
		}
	}
	return currentMax
}
