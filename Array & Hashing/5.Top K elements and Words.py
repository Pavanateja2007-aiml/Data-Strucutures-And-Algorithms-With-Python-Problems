#Top K Frequent Elements
class Solution(object):
    def topKFrequent(self, nums, k):
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        return sorted(count, key=count.get, reverse=True)[:k]
#Top K Frequent WOrds
class Solution(object):
    def topKFrequent(self, words, k):
        count = {}
        for word in words:
            count[word] = count.get(word, 0) + 1
        return sorted(count, key=lambda x: (-count[x], x))[:k]