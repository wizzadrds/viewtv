from pathlib import Path


def test_0061_script_requires_exact_phrase_and_stays_disabled():
    text=Path("scripts/viewtv_acl_apply_authorization_0061.ps1").read_text()
    assert "AUTORIZO APPLY ACL 0061" in text
    assert "explicit operator authorization missing" in text
    assert "change window not open" in text
    assert "Apply remains intentionally disabled" in text
    assert "DRYRUN ONLY - no ACL changes made" in text
    assert "/T" not in text
    assert "-Recurse" not in text
