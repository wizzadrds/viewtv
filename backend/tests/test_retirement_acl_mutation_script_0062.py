from pathlib import Path


def test_0062_script_is_exact_target_non_recursive_and_transactional():
    text=Path("scripts/viewtv_acl_mutation_0062.ps1").read_text()
    assert "AUTORIZO APPLY ACL 0061" in text
    assert "SetAccessRuleProtection($true, $true)" in text
    assert "RemoveAccessRuleSpecific" in text
    assert "Restore-BackupAcl" in text
    assert "rolling back" in text
    assert "DRYRUN ONLY - no ACL changes made" in text
    assert "/T" not in text
    assert "-Recurse" not in text
