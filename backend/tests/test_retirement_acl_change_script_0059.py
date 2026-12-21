from pathlib import Path


def test_acl_script_is_non_recursive_and_fail_closed():
    text=Path("scripts/viewtv_acl_change_0059.ps1").read_text()
    assert "DRYRUN ONLY - no ACL changes made" in text
    assert "File ID drift" in text
    assert "explicit operator authorization missing" in text
    assert "/T" not in text
    assert "-Recurse" not in text
