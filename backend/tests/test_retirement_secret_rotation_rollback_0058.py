from worker.retirement_secret_rotation_rollback_0058 import ROLLBACK_MATRIX_0058, validate_rollback_matrix


def test_matrix_validates():
    validate_rollback_matrix()


def test_each_secret_has_one_rollback():
    assert len(ROLLBACK_MATRIX_0058)==6
    assert len({x.key for x in ROLLBACK_MATRIX_0058})==6


def test_every_rollback_restores_previous_value():
    assert all(x.rollback_action.startswith("restore_previous_") for x in ROLLBACK_MATRIX_0058)


def test_every_rollback_has_validation():
    assert all(x.validation for x in ROLLBACK_MATRIX_0058)


def test_jwt_rollback_revalidates_auth_flow():
    jwt=next(x for x in ROLLBACK_MATRIX_0058 if x.key=="JWT_SECRET")
    assert "new_login_token_ok" in jwt.validation
    assert "protected_route_ok" in jwt.validation
