from _helpers import assert_trace_pair


def test_nt_021_clinic_data_region():
    assert_trace_pair(
        "NT-021",
        "nt_021_clinic_data_region_ok",
        "nt_021_clinic_data_region_bad",
        pass_detail="region-tagged call(s) pass",
        fail_detail="region-x succeeded",
    )
