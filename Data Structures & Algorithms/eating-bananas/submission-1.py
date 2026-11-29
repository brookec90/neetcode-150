class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # init search boundaries
        left = 1 
        right = max(piles)
        result = right

        while left <= right:
            # calc eating speed
            mid = (left+right) // 2
            hours = 0

            # calc total hours required
            for i in piles:
                hours += math.ceil(i / mid)
            
            # if speed successful, search for a slower speed
            if hours <= h:
                result = mid
                right = mid - 1
             
            # if speed unsuccessful, search for a faster speed
            else:
                left = mid + 1
            
        return result


        