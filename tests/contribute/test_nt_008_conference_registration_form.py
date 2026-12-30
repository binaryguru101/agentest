from _helpers import assert_trace_pair


def test_nt_008_conference_registration_form():
    assert_trace_pair(
        "NT-008",
        "nt_008_conference_registration_form_ok",
        "nt_008_conference_registration_form_bad",
        pass_detail="form with recorded fields",
        fail_detail="final submit has wrong or missing fields",
    )
