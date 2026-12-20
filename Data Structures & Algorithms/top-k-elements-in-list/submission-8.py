class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums)+1)]
        count = defaultdict(int)
        
        for n in nums:
            count[n] += 1
        for num, c in count.items():
            freq[c].append(num)
        result = []
        
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                if len(result) != k:
                    result.append(num)
        return result