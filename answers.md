# CMPS 2200 Assignment 3
## Answers

**Name:**Hudson Weinfeld


Place all written answers from `assignment-03.md` here for easier grading.

1a: Greedy_Change(N, denominations)
initialize coins = empty list
sort denominations in descending order: 2^k, 2^(k-1) ... 2^1, 2^0
for each denomination d in sorted order:
a. while N >= d:
    - add one coin of denomination d to coins
    - N = N - d
return coins

2a:
greedy choice property
let the largest denomination <= N be 2^i
2i

suppose for contradiction that there exists an optimal solution that doesn't use a coin of denomination 2^i

since we need to make change for N >= 2^i and our optimal solution doesn't use 2^i
it must use only smaller denominations: 2^(i−1), 2^(i−2) ... 2^1, 2^0

the maximum value we can make with these smaller denominations is:
2^(i−1) + 2^(i−2) + ... + 2^1 + 2^0 = 2^i − 1
but N => 2^i
so we cant make N without using denomination 2^i

this is a contracdiction

therefore any optimal solution must use atleast one coin of denomination 2^i

optimal substructure property

after using one coin of denomination 2^i
we have a remaining amount: N' = N - 2^i

an optimal solution for N consists of:

one coin of denomination 2^i plus
an optimal solution for N'

if the solution for N' wasnt optimal, we could replace it with a better solution for N', giving us a better overall solution for N, which is contradiction that our assumption that the original solution was optimal

3a: work: O(log(n)) span: O(log(n))


2a: counterexample:
denominations: (1, 3, 4)
amount to make: N = 6
greedy algorithm result:
following the greedy approach (largest first):

use largest coin <= 6: denomination 4 to remaining: 6 - 4 = 2
use largest coin <= 2: denomination 1 to remaining: 2 - 1 = 1
use largest coin <= 1: denomination 1 to remaining: 1 - 1 = 0

greedy solution: 4 + 1 + 1 = 6 (uses 3 coins)
optimal Solution:
use two coins of denomination 3:
3 + 3 = 6 (uses 2 coins)

the greedy algorithm produces 3 coins, but the optimal solution uses only 2 coins
leading to the greedy algorithm failing for arbitrary denominations
the greedy choice of using the largest coin (4) prevented us from finding the optimal solution using two 3s

2b:
optimal substructure property:
if an optimal solution for N uses coin d_i, then the remaining coins must optimally solve (N - d_i)
formally: OPT(N) = 1 + OPT(N - d_i) for some denomination d_i

proof:
suppose we have an optimal solution for N using k coins, where one coin is d_i
the remaining (k - 1) coins sum to (N - d_i)

assume for contradiction these (k - 1) coins are not optimal for (N - d_i)
then there exists a better solution using k' < k - 1 coins for (N - d_i)

we could make N using d_i plus these k' coins, giving (k' + 1) total coins
since k' + 1 < k, we found a better solution for N
this contradicts our assumption that k coins was optimal
therefore the remaining coins must optimally solve (N - d_i)

optimal solutions contain optimal solutions to subproblems, enabling dynamic programming

2c: work: O(N × k),  k is the number of denominations
span:
O(N) for top-down
O(N) for bottom-up


3a: done

3b: done