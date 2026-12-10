func calPoints(operations []string) int {
	count:=0

	scores := []int{}

	for i,op:=range operations{
		switch op{
			case "+":
				scores =append(scores,scores[len(scores)-1]+scores[len(scores)-2])
			case "D":
				scores =append(scores, scores[len(scores)-1]*2)
			case "C":
				scores=scores[:len(scores)-1]	
			default:
			    integer, err := strconv.Atoi(op)
				if err != nil {
				continue
				}
				scores =append(scores,integer)

		}
		fmt.Println(i,op,scores)
	}



	for _,score := range scores{
		count+=score
	}

	return count

}
