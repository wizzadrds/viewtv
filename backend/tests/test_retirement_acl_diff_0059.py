from worker.retirement_acl_diff_0059 import acl_diff_0059,validate_minimal_diff


def test_diff_only_removes_broad_modify():
    assert acl_diff_0059()=={"AuthenticatedUsers":("Modify",None)}


def test_minimal_diff_validates():
    validate_minimal_diff()
