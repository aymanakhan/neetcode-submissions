class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashSet = set()

        for n in nums:
            if n in hashSet:
                return True
            hashSet.add(n)
        return False
        
        # hashSet = {}

        # for i, n in enumerate(nums):
        #     if n in hashSet:
        #         return True
        #     hashSet[n] = i
        # return False