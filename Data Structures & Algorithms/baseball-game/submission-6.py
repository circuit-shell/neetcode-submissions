class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for op in operations:
            if op == "+":
                peek1 = score.pop()
                peek2 = score.pop()
                peek3 = peek1+peek2
                score.append(peek2)
                score.append(peek1)
                score.append(peek3)
            elif op == "D":
                peek = score.pop()
                score.append(peek)
                score.append(2*peek)
            elif op == "C":
                score.pop()
            else: 
                score.append(int(op))

        output = 0
        for i in score:
            output += i
            
        return output