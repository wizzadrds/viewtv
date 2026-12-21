from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RotationRollback0058:
    key: str
    rollback_action: str
    validation: tuple[str, ...]


ROLLBACK_MATRIX_0058 = (
    RotationRollback0058("QBITTORRENT_PASSWORD", "restore_previous_qbit_password", ("qbit_auth_ok", "viewtv_qbit_requests_ok")),
    RotationRollback0058("QBITTORRENT_API_KEY", "restore_previous_qbit_api_key", ("qbit_api_key_path_ok", "viewtv_qbit_requests_ok")),
    RotationRollback0058("JACKETT_API_KEY", "restore_previous_jackett_api_key", ("jackett_query_ok",)),
    RotationRollback0058("JELLYFIN_API_KEY", "restore_previous_jellyfin_api_key", ("jellyfin_catalog_ok",)),
    RotationRollback0058("TMDB_API_KEY", "restore_previous_tmdb_api_key", ("tmdb_lookup_ok", "catalog_rows_ok")),
    RotationRollback0058("JWT_SECRET", "restore_previous_jwt_secret", ("new_login_token_ok", "protected_route_ok")),
)


def validate_rollback_matrix(items: tuple[RotationRollback0058, ...] = ROLLBACK_MATRIX_0058) -> None:
    expected={
        "QBITTORRENT_PASSWORD","QBITTORRENT_API_KEY","JACKETT_API_KEY",
        "JELLYFIN_API_KEY","TMDB_API_KEY","JWT_SECRET"
    }
    keys=[x.key for x in items]
    if set(keys)!=expected or len(keys)!=len(expected):
        raise ValueError("unexpected_key_set")
    for item in items:
        if not item.rollback_action.startswith("restore_previous_"):
            raise ValueError("unsafe_rollback_action")
        if not item.validation:
            raise ValueError("validation_missing")
