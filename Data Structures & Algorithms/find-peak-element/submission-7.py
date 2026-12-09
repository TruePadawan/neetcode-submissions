class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # Do 2 binary search, where you either favor the left or right

        # Favor left
        l, r = 0, len(nums) - 1
        mid = (l+r) // 2
        while l <= r:
            mid = (l+r) // 2
            left = -math.inf if mid - 1 < 0 else nums[mid - 1]
            right = -math.inf if mid + 1 >= len(nums) else nums[mid + 1]
            if nums[mid] < right:
                    l = mid + 1
            elif nums[mid] < left:
                    r = mid - 1
            else:
                break
                
        return mid

