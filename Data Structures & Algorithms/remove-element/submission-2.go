
func removeElement(nums []int, val int) int {
	j := 0
	i := 0
	for j < len(nums) {
		if nums[j] != val {
			nums[i] = nums[j]
			i++
		}
		j++
	}
	return i
}