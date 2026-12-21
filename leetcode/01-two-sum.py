# LeetCode 1: Two Sum
# Approach: Use a hash map (dictionary) to store seen numbers and their indices for 0(1) lookup.
#Time Complexity: 0(n) | Space Complexity: 0(n)

class Solution:
  def twoSum(self, nums: List[int], target: int) -> List[int]:
             seen = {}
             for i, num in enumerate(nums):
               needed = target - num
               if needed in seen:
                 return [seen[needed], i]
                 seen[num] = i
