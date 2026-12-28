# Alice and Bob each created one problem for HackerRank. A reviewer rates the two challenges, awarding points on a scale from
#  1 to 100 for three categories: problem clarity, originality, and difficulty.

# The rating for Alice's challenge is the triplet a = (a[0], a[1], a[2]), and the rating for Bob's challenge is the 
# triplet b = (b[0], b[1], b[2]).

# The task is to calculate their comparison points by comparing each category:

# If a[i] > b[i], then Alice is awarded 1 point.
# If a[i] < b[i], then Bob is awarded 1 point.
# If a[i] = b[i], then neither person receives a point.

def compareTriplets(a, b):
    # Write your code here
    l1 = []
    alice = 0
    bob = 0
    for i in range(len(a)):
        for j in range(i+1):
            if i == j:
                if a[i] > b[j]:
                    alice = alice + 1
                elif b[j] > a[i]:
                    bob = bob + 1
    l1.append(alice)
    l1.append(bob)
    return l1 

print(compareTriplets([ [1, 2, 3],[3, 2, 1]]))