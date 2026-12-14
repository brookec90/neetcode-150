class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        seen = set()
        max_length = 0
        left = 0
        right = 0

        while right < len(s):

            # remove chars until the duplicate is gone
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            # add the current char
            seen.add(s[right])

            # calc current window length
            length = right - left + 1

            # update max length
            if length > max_length:
                max_length = length

            right += 1
            
        return max_length
            