class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        freqs = defaultdict(int)
        for val in nums: 
            freqs[val] += 1
        
        buckets = [[] for _ in range(len(nums) + 1)]


        for num, freq in freqs.items():
            buckets[freq].append(num)


        output = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                output.append(num)
                if len(output) == k:
                    return output
                    
        return output


