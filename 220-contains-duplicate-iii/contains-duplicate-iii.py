from sortedcontainers import SortedList


class Solution:

  def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
    window = SortedList()

    for i, num in enumerate(nums):
      
      pos = window.bisect_left(num - valueDiff)

      
      if pos < len(window) and window[pos] <= num + valueDiff:
        return True

     
      window.add(num)

     
      if i >= indexDiff:
        window.remove(nums[i - indexDiff])

    return False