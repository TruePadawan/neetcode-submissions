class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        ans = 1
        while l <= r:
            mid = l + ((r-l)//2)
            left = -math.inf if mid - 1 < 0 else nums[mid - 1]
            right = -math.inf if mid + 1 >= len(nums) else nums[mid + 1]
            if nums[mid] < right:
                    l = mid + 1
            elif nums[mid] < left:
                    r = mid - 1
            else:
                ans = mid
                break

        return ans