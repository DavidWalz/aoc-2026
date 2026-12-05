# %%
with open("input.txt") as fin:
    codes = fin.read().splitlines()

# %%
"""
Part 1 - examples:

rgbrgbrgbr --> rbg
?rv --> vrv
o??v???y --> ovyvo
??bg?v?? --> bvbg
??b????? --> b
??? --> r
"""


def shortest_pattern(code):
    """
    For each possible pattern length p:
    Loop over the offsets i (place in the pattern): 
    - Collect all colors that this place in the pattern hits (p + i, 2p + i, 3p + i ...)
    - If there is more than 1 color in it, it's not a pattern and we can skip to the next pattern length
    
    If all offsets check out, there exists a valid pattern of that length
    """
    for pattern_length in range(1, len(code) + 1):
        for offset in range(pattern_length):
            colors = code[offset::pattern_length]
            if len(set(colors) - set("?")) > 1:
                break
        else:
            return pattern_length


# %%
# part 1
print(sum(shortest_pattern(code) for code in codes))

# %%
# part 2
shortest_pattern("".join(code for code in codes))

# %%
