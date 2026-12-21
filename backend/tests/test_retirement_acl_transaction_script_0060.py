from pathlib import Path


def test_transaction_script_stays_fail_closed_and_non_recursive():
    text=Path("scripts/viewtv_acl_transaction_0060.ps1").read_text()
    assert "explicit operator authorization missing" in text
    assert "change window not open" in text
    assert "rollback automatically if any postcheck fails" in text
    assert "DRYRUN ONLY - no ACL changes made" in text
    assert "/T" not in text
    assert "-Recurse" not in text
