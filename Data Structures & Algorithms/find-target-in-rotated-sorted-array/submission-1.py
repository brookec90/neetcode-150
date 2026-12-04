class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # init search boundaries
        left = 0 
        right = len(nums) - 1

        while left <= right:
            # calc midpoint index
            mid = (left+right) // 2

            # check if target found
            if nums[mid] == target:
                return mid
            
            # left half sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1 
                
            # right half sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        
        # if target not found
        return -1