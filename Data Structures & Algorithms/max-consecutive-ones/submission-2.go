func findMaxConsecutiveOnes(nums []int) int {
	count :=0
	currentMax:=0
	for _,v:=range nums {
		if v==1{
			count += 1
			if count > currentMax{
				currentMax=count
			}
		} else{
			count = 0
		}
	}
	return currentMax
}
