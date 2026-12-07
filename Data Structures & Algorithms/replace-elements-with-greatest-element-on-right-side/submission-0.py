class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        

        j = len(arr) - 1
        great = arr[j]
        arr[j] = -1 
        while j > 0: 
            j-=1
            curVal = arr[j]
            arr[j] = great
            if curVal > great:
                great = curVal

        return arr