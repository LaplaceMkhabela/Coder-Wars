from collections import Counter

def first_non_repeating_letter(s):
    new_s = s.lower()
    count = dict(Counter(new_s))
    unique_chars = [char for char in s if ((count[char.lower()] == 1))]
    
    if len(unique_chars) == 0:
        return ""
    
    return unique_chars[0]