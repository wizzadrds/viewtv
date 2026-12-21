from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SecretSource0058:
    key: str
    api_consumer: bool
    worker_consumer: bool
    source_files: tuple[str, ...]
    validation: tuple[str, ...]


SOURCE_MAP_0058 = (
    SecretSource0058(
        "QBITTORRENT_PASSWORD", True, True,
        ("runtime_env",),
        ("qbit_auth_ok", "viewtv_qbit_requests_ok"),
    ),
    SecretSource0058(
        "QBITTORRENT_API_KEY", True, True,
        (".env.example", "runtime_env"),
        ("qbit_api_key_path_ok", "viewtv_qbit_requests_ok"),
    ),
    SecretSource0058(
        "JACKETT_API_KEY", True, True,
        (".env.example", "runtime_env"),
        ("jackett_query_ok",),
    ),
    SecretSource0058(
        "JELLYFIN_API_KEY", True, True,
        (".env.example", "runtime_env"),
        ("jellyfin_catalog_ok",),
    ),
    SecretSource0058(
        "TMDB_API_KEY", True, True,
        (".env.example", "deploy/compose.busqueda-samsung-0013.yaml", "deploy/compose.categorias-netflix-0013.yaml", "runtime_env"),
        ("tmdb_lookup_ok", "catalog_rows_ok"),
    ),
    SecretSource0058(
        "JWT_SECRET", True, True,
        (".env.example", "backend/app/auth.py", "runtime_env"),
        ("new_login_token_ok", "protected_route_ok"),
    ),
)


def validate_source_map(items: tuple[SecretSource0058, ...] = SOURCE_MAP_0058) -> None:
    keys=[x.key for x in items]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate_key")
    if set(keys) != {
        "QBITTORRENT_PASSWORD","QBITTORRENT_API_KEY","JACKETT_API_KEY",
        "JELLYFIN_API_KEY","TMDB_API_KEY","JWT_SECRET"
    }:
        raise ValueError("unexpected_key_set")
    for item in items:
        if not item.api_consumer or not item.worker_consumer:
            raise ValueError("consumer_mismatch")
        if not item.source_files:
            raise ValueError("source_files_missing")
        if not item.validation:
            raise ValueError("validation_missing")
