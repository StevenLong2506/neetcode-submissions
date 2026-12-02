class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        _dict = dict()
        for i in range(len(nums)):
            _dict[nums[i]] = i
        
        for i in range(len(nums)):
            t = target - nums[i]
            if t in _dict:
                if i == _dict[t]:
                    continue
                return [i, _dict[t]]
