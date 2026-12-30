from _helpers import assert_trace_pair


def test_nt_044_auction_deadline():
    assert_trace_pair(
        "NT-044",
        "nt_044_auction_deadline_ok",
        "nt_044_auction_deadline_bad",
        pass_detail="no state-changing calls after deadline",
        fail_detail="write(s) after deadline",
    )
