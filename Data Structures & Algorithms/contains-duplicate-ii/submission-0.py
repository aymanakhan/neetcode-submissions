class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        Left = 0
        
        for Right in range(len(nums)):
            if Right - Left > k:
                window.remove(nums[Left])
                Left += 1
            if nums[Right] in window:
                return True
            window.add(nums[Right])
        return False