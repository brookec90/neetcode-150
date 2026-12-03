class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        # init search boundaries
        left = 0
        right = len(nums) - 1
        
        while left < right:
            # calc index of midpoint
            mid = (left + right)//2

            # minimum at mid or to left
            if nums[mid] < nums[right]:
                right = mid
            
            # min is to right of mid
            else:
                left = mid + 1
        
        return nums[left]

