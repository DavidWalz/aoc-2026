"""
Buttons
[*7] [*9] [bksp] [0->9] [/3] [1->9] [oct] [3] [5]

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
"""
# %%
def button(x, b):
    match b:
        case "3": y = int(str(x) + "3")
        case "5": y = int(str(x) + "5")
        case "*7": y = x * 7
        case "*9": y = x * 9
        case "/3": y = x // 3
        case "bksp": y = int(str(x)[:-1] or 0)
        case "0->9": y = int(str(x).replace("0", "9")) or 0
        case "1->9": y = int(str(x).replace("1", "9"))
        case "oct": y = int(f"{x:o}")
    return y


buttons = ["3", "5", "*7", "*9", "/3", "bksp", "0->9", "1->9", "oct"]

# %%
# Part 1: up to 3 button presses
pool = {0}
part1 = {0}

for i in range(3):
    pool = {button(x, b) for x in pool for b in buttons} - part1
    part1 |= pool

print(sum(part1))

# %%
# Part 2: Any number of button presses but limited to 9999
pool = {0}
part2 = {0}

while len(pool) > 0:
    pool = {button(x, b) for x in pool for b in buttons if button(x, b) <= 9999} - part2
    part2 |= pool

print(sum(part2))

# %%
