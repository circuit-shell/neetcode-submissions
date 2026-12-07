class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = defaultdict(int)
        for n in nums: 
            dic[n] += 1

        out = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))
        return list(out.keys())[:k]

