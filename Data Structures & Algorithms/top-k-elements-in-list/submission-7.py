class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        key = sorted(count, key = count.get, reverse = True)
        list1 = []
        for i in range(k):
            list1.append(key[i])
        return list1