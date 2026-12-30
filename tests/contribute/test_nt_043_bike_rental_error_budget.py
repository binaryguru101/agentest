from _helpers import assert_trace_pair


def test_nt_043_bike_rental_error_budget():
    assert_trace_pair(
        "NT-043",
        "nt_043_bike_rental_error_budget_ok",
        "nt_043_bike_rental_error_budget_bad",
        pass_detail="task budget(s) held",
        fail_detail="repeated call(s) over budget",
    )
