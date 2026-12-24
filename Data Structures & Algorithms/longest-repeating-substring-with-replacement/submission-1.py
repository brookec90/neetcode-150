class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # initialise vars
        count = {}
        left = 0
        right = 0 
        max_len = 0

        while right < len(s):

            if s[right] in count:
                count[s[right]] += 1
            else:
                count[s[right]] = 1

            # find highest max frequency
            max_freq = max(count.values())

            # calc current window len
            window_len = right - left + 1

            # calc required replacements
            replacements = window_len - max_freq

            # if replacements larger than k, then shrink window
            while replacements > k: 
                count[s[left]] -= 1 
                left += 1
                
                # calc window stats again
                max_freq = max(count.values())
                window_len = right - left + 1
                replacements = window_len - max_freq

            #update max valid window len
            if window_len > max_len:
                max_len = window_len

            right += 1

        return max_len
