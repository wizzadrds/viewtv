from pathlib import Path


def test_0064_status_script_is_readonly_and_lists_exact_authorizations():
    text=Path("scripts/viewtv_phase03_closure_status_0064.ps1").read_text()
    assert "AUTORIZO APPLY FIREWALL QBIT 0057" in text
    assert "AUTORIZO ROTACION CREDENCIALES 0058" in text
    assert "PHASE03_CLOSE_ALLOWED=False" in text
    assert "READONLY STATUS ONLY - no mutations made" in text
