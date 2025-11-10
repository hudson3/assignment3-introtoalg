from main import *

def test_MED():
    for S, T in test_cases:
        assert fast_MED(S, T) == MED(S, T)
                                 
def test_align():
    for i in range(len(test_cases)):
        S, T = test_cases[i]
        align_S, align_T = fast_align_MED(S, T)
        assert len(align_S) == len(align_T)
        expected_dist = fast_MED(S, T)
        actual_dist = sum(1 for a, b in zip(align_S, align_T) if a != b or a == '-' or b == '-')
        gaps_and_ops = sum(1 for a, b in zip(align_S, align_T) if (a == '-' and b != '-') or (a != '-' and b == '-'))
        assert gaps_and_ops == expected_dist

test_MED()
test_align()