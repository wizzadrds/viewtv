"""0054: aplica SOLO comprobación de sesión a la versión API 0017 activa.

Se valida sha256 del playback de la imagen base y se rechaza cualquier
diferencia; nunca copiar la versión experimental 0032 de la rama.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

FILE = Path("/opt/viewtv/backend/app/jellyfin_playback.py")
BEFORE_SHA = "113a136292c7a4c4d9840c8a7994c848e25b7f48bde63b0e51a1fbc10d4d4bc9"
BEFORE = """    start_time_ticks: int = Query(default=0, ge=0),
) -> dict[str, Any]:
    media = session.get(Medio, media_id)
"""
AFTER = """    start_time_ticks: int = Query(default=0, ge=0),
    perfil_id_esperado: int | None = Query(default=None, gt=0),
) -> dict[str, Any]:
    # Una pestaña antigua nunca negocia un vídeo con la cookie de otro perfil.
    if perfil_id_esperado is not None and perfil_id_esperado != _profile.id:
        raise HTTPException(status_code=409, detail="La sesión ha cambiado de perfil.")
    media = session.get(Medio, media_id)
"""


def main() -> None:
    original = FILE.read_bytes()
    if hashlib.sha256(original).hexdigest() != BEFORE_SHA:
        raise SystemExit("API base diferente: abortar parche, no desplegar.")
    decoded = original.decode("utf-8")
    if decoded.count(BEFORE) != 1:
        raise SystemExit("Punto de inserción de PlaybackInfo no único.")
    patched = decoded.replace(BEFORE, AFTER)
    if patched.count("perfil_id_esperado") != 3:
        raise SystemExit("Firma de validación del perfil no coincidente.")
    FILE.write_text(patched, encoding="utf-8")
    print("PLAYBACK_0054_SOLO_VALIDACION_PERFIL=PASS")
    print("HLS_EXISTENTE_CONSERVADO=SI")
    print("PLAYBACK_NO_EXPERIMENTAL_0032=SI")


if __name__ == "__main__":
    main()
