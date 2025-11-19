# string to number converter 


Write the function string2num() which takes a string and returns the corresponding number as an integer. number are bewteen 1 - 99 


def string2num(s): 
    if len(s) == 1: 
        return ord(s[0]) - ord('0') 
    else: 
        return (ord(s[0]) - ord('0')) * 10 + (ord(s[1]) - ord('0')) 

        