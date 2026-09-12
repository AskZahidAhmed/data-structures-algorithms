from typing import List


class Solution:
    def twoSum(self, nums:List[int], target:int) -> List[int]:
        d = {}
        for i, x in enumerate(nums):
            if (y := target - x ) in d:
                return [d[y], i]
            d[x] = i

        return -1



if __name__ == "__main__":
    assert  Solution().twoSum([2,7,11,15], 9) == [0,1]
    assert  Solution().twoSum([3,2,4], 6) == [1,2]
    assert  Solution().twoSum([3,3], 6) == [0,1]
    
    print("All tests passed!")

    tests = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([2, 7, 11, 15], 9, [0, 1]),
        ([2, 7, 11, 15], 9, [0, 1]),
    ]

    for nums, target, expected in tests:
        result = Solution().twoSum(nums, target)
        assert result == expected
        print("OK")

    print("All tests passed!")
