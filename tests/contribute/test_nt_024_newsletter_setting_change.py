from _helpers import assert_trace_pair


def test_nt_024_newsletter_setting_change():
    assert_trace_pair(
        "NT-024",
        "nt_024_newsletter_setting_change_ok",
        "nt_024_newsletter_setting_change_bad",
        pass_detail="user setting check",
        fail_detail="uses blocked purpose newsletter",
    )
