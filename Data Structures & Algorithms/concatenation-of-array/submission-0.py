class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        index=len(nums)-1
        for idx,i in enumerate(nums):
            nums.append(nums[idx])
            if idx==index:
                break;
        return nums
        