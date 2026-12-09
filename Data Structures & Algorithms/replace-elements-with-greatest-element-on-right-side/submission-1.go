
func replaceElements(arr []int) []int {

	if len(arr)==1{
		arr[0]=-1
		return arr
	}

	i := len(arr) - 2
	greatElement := arr[len(arr)-1]
	arr[len(arr)-1]=-1

	for i >= 0 {
		fmt.Println(arr[i], i)
		number := arr[i]
		arr[i]=greatElement
		if number > greatElement{
			greatElement = number
		}
		i--
	}
	return arr
}
