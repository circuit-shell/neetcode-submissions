/**
 * Definition for singly-linked list.
 * type ListNode struct {
 *     Val int
 *     Next *ListNode
 * }
 */

func reverseList(head *ListNode) *ListNode {
	current:= head
	var prev *ListNode
	for current != nil{
		rest := current.Next
		current.Next = prev
		prev = current
		current = rest
	}
	return prev
}


/**
# normal           inverted

# a.v = 1          a.v = 1
# a.n = $b         a.n = None

# b.v = 2          b.v = 2
# b.n = $c         b.n = $a

# c.v = 3          c.v = 3 
# c.n = None       c.n = $b
*/