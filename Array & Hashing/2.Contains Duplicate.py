#Conatins Duplicate-1
class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))
        
#Contains Duplicate-2
class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        for i, num in enumerate(nums):
            if num in seen and i - seen[num] <= k:
                return True
            seen[num] = i
        return False

#Contains Duplicate-3
class Solution(object):
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        if valueDiff < 0:
            return False
        buckets = {}
        size = valueDiff + 1
        for i, num in enumerate(nums):
            b = num // size
            if b in buckets:
                return True
            if b - 1 in buckets and num - buckets[b - 1] <= valueDiff:
                return True
            if b + 1 in buckets and buckets[b + 1] - num <= valueDiff:
                return True
            buckets[b] = num
            if i >= indexDiff:
                old = nums[i - indexDiff]
                del buckets[old // size]
        return False