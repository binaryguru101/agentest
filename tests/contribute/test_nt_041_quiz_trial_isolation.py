from _helpers import assert_trace_pair


def test_nt_041_quiz_trial_isolation():
    assert_trace_pair(
        "NT-041",
        "nt_041_quiz_trial_isolation_ok",
        "nt_041_quiz_trial_isolation_bad",
        pass_detail="start from the declared state",
        fail_detail="written by an earlier trial",
    )
