class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        # we have two strings s and t  consisting of only smallcase english letter
        # return the minimum number of character and of s so that t become subsequence of s

    # what is subsequence : - it is basically a string which can be derived from the other string by removing some or no charcters without changing the order



        s_ptr, t_ptr = 0, 0
        matched_char = 0

        while t_ptr  < len(t) and s_ptr<len(s):
            # what i will do is i will traverse both the strings parallely and while traversing the string parally i need to comapare if the respective chars are matching or not. if it is a match, then increase the pointer, if it is not the match, then just increase the pointer
            if s[s_ptr] == t[t_ptr]:
                t_ptr+=1
                matched_char+=1
                print(matched_char)
            s_ptr+=1
            
    
        return len(t) - matched_char

