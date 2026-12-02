class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        _set = set()
        for num in nums:
            _set.add(num)
        return False if len(_set) == len(nums) else True
        