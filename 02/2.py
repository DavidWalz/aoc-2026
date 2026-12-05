# %%
# This is the program
with open("input.txt") as fin:
    P0 = fin.read().strip()

# The waypoints are a repeating pattern of "roygbv" so convert the program to ints
# for easier calculation of the distance from one waypoint to the next
mapping = {
   "r": 0,
   "o": 1,
   "y": 2,
   "g": 3,
   "b": 4,
   "v": 5,
}
M = [0] + [mapping[letter] for letter in P0]

# %%
# Now we traverse the string and look at each pair of ints to calculate the distance
def distance(M):
    dist = 0
    for i in range(len(M) - 1):
        a, b = M[i], M[i + 1]
        dist += b + 6 * (a >= b) - a
    return dist

print(distance(M))

# ---------------------------------------------------------------------------------
# Part 2: rearange the program to result in the longest distance
# - rybryb could be rearranged into rrbbyy, giving a total distance of 32.
# - vrvbvg could be rearranged into rvvvbg, a total distance of 33.
# - groovyyoyo could be rearranged for a total distance of 55.
# - roygbvroygbvroygbv could be rearranged for a total distance of 103.
# %%
# repeating pattern "roygbv"

P1 = "rybryb"  # --> rrbbyy
P2 = "vrvbvg"  # --> rvvvbg
P3 = "groovyyoyo"
P4 = "roygbvroygbvroygbv"

def rearanged(P):
    n0 = P.count("r")
    n1 = P.count("o")
    n2 = P.count("y")
    n3 = P.count("g")
    n4 = P.count("b")
    n5 = P.count("v")
    _M = [0] + [0,]*n0 + [5,]*n5 + [4,]*n4  + [3,]*n3 + [2,]*n2 + [1,]*n1
    return _M


for P in (P1, P2, P3, P4):
    print(rearanged(P))
    print(distance(rearanged(P)))


# %%
print(distance(rearanged(P0)))
# %%
