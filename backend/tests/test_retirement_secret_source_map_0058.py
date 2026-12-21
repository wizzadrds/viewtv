from worker.retirement_secret_source_map_0058 import SOURCE_MAP_0058, validate_source_map


def test_source_map_validates():
    validate_source_map()


def test_all_sensitive_keys_are_mapped_once():
    keys=[x.key for x in SOURCE_MAP_0058]
    assert len(keys)==6
    assert len(set(keys))==6


def test_every_key_has_api_and_worker_consumers():
    assert all(x.api_consumer and x.worker_consumer for x in SOURCE_MAP_0058)


def test_every_key_has_validation():
    assert all(x.validation for x in SOURCE_MAP_0058)


def test_jwt_validation_is_last_stage_capable():
    jwt=next(x for x in SOURCE_MAP_0058 if x.key=="JWT_SECRET")
    assert "new_login_token_ok" in jwt.validation
    assert "protected_route_ok" in jwt.validation


def test_tmdb_sources_are_config_not_client_secret_injection():
    tmdb=next(x for x in SOURCE_MAP_0058 if x.key=="TMDB_API_KEY")
    assert "frontend/components/discovery-rows.tsx" not in tmdb.source_files
    assert "deploy/compose.busqueda-samsung-0013.yaml" in tmdb.source_files
