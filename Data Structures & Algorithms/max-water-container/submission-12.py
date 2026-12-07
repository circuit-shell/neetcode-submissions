class Solution:
    def maxArea(self, h: List[int]) -> int:
        l = 0
        r = len(h) - 1 
        max_area = float("-inf")

        while l < r:
            curr_area = (r-l)*min(h[l],h[r])
            if curr_area > max_area:
                max_area = curr_area 
            if h[r] > h[l]:
                l+=1
            else:
                r-=1
        return max_area
        
