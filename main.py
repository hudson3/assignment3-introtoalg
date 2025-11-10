import math, queue
from collections import Counter

####### Problem 3 #######

test_cases = [('book', 'back'), ('kookaburra', 'kookybird'), ('elephant', 'relevant'), ('AAAGAATTCA', 'AAATCA')]
alignments = [('b--ook', 'bac--k'), ('kook-ab-urr-a', 'kooky-bi-r-d-'), ('relev--ant','-ele-phant'), ('AAAGAATTCA', 'AAA---T-CA')]

def MED(S, T):
    # TO DO - modify to account for insertions, deletions and substitutions
    if (S == ""):
        return(len(T))
    elif (T == ""):
        return(len(S))
    else:
        if (S[0] == T[0]):
            return(MED(S[1:], T[1:]))
        else:
            return(1 + min(MED(S, T[1:]), MED(S[1:], T)))

def med_top_down(S, T, MED={}):
    ## look up the memory
    if (S, T) in MED:
        return MED[(S, T)]
    ## base cases
    if (S == ""):
        return(len(T))
    elif (T == ""):
        return(len(S))
    ## recursive cases
    if S[0] == T[0]:  # If first characters are the same, move to the next
        MED[(S, T)] = med_top_down(S[1:], T[1:], MED)
    else:
        insert = med_top_down(S, T[1:], MED) + 1  # Insert a character
        delete = med_top_down(S[1:], T, MED) + 1  # Delete a character
        MED[(S, T)] = min(insert, delete)
    
    return MED[(S, T)]
    
def fast_MED(S, T):
    m = len(S)
    n = len(T)
    
    # create dp table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # fill table bottom-up
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if S[i-1] == T[j-1]:
                # character match no operation needed
                dp[i][j] = dp[i-1][j-1]
            else:
                # choose minimum of insert delete
                insert = dp[i][j-1] + 1
                delete = dp[i-1][j] + 1
                dp[i][j] = min(insert, delete)
    
    return dp[m][n]

def fast_align_MED(S, T):
    m = len(S)
    n = len(T)
    
    # create dp table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # fill table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if S[i-1] == T[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                insert = dp[i][j-1] + 1
                delete = dp[i-1][j] + 1
                dp[i][j] = min(insert, delete)
    
    align_S = []
    align_T = []
    i, j = m, n
    
    while i > 0 or j > 0:
        if i == 0:
            # only insertions left
            align_S.append('-')
            align_T.append(T[j-1])
            j -= 1
        elif j == 0:
            # only deletions left
            align_S.append(S[i-1])
            align_T.append('-')
            i -= 1
        elif S[i-1] == T[j-1]:
            # charactrs match
            align_S.append(S[i-1])
            align_T.append(T[j-1])
            i -= 1
            j -= 1
        else:
            if dp[i][j] == dp[i-1][j] + 1:
                # deletion
                align_S.append(S[i-1])
                align_T.append('-')
                i -= 1
            else:
                # insertion
                align_S.append('-')
                align_T.append(T[j-1])
                j -= 1
    
    # reverse since we built backwards
    align_S = ''.join(reversed(align_S))
    align_T = ''.join(reversed(align_T))
    
    return align_S, align_T

