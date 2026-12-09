
func replaceElements(arr []int) []int {
	i := len(arr) - 1
	greatElement := -1
	for i >= 0 {
		number := arr[i]
		arr[i]=greatElement
		if number > greatElement{
			greatElement = number
		}
		i--
	}
	return arr
}
