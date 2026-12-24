class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # init vars
        count_1 = {}
        count_2 = {}

        left = 0
        right = 0
        
        # count char freq in s1
        for i in s1:
            if i in count_1:
                count_1[i] += 1
            else:
                count_1[i] = 1
        
        # iterate through s2
        while right < len(s2):
            # add rightmost char
            if s2[right] in count_2:
                count_2[s2[right]] += 1
            else:
                count_2[s2[right]] = 1

            window_len = right - left + 1

            # shrink window if too large
            if window_len > len(s1):
                count_2[s2[left]] -= 1

                # remove chars with no freq
                if count_2[s2[left]] == 0:
                    del count_2[s2[left]]
            
                # move pointer along by one 
                left += 1

            # check if dictionaries are equal in value
            if count_1 == count_2:
                return True
            
            # move pointer along by one
            right += 1

        return False

