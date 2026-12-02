class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        _dict1 = dict()
        _dict2 = dict()
        for c in s:
            if c in _dict1:
                _dict1[c] = _dict1[c] + 1
            else:
                _dict1[c] = 1
        
        for c in t:
            if c in _dict2:
                _dict2[c] = _dict2[c] + 1
            else:
                _dict2[c] = 1
        
        return _dict1 == _dict2
        
    
