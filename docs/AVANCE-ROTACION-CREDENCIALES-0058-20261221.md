# 0058 - rotaci?n de credenciales sensibles

Este bloque nace de una inspecci?n anterior que mostr? valores sensibles en salida de herramienta. No se almacenan ni reproducen esos valores.

Inventario read-only por nombre confirmado tanto en viewtv-api-1 como en viewtv-worker-1:
- QBITTORRENT_API_KEY
- QBITTORRENT_PASSWORD
- JACKETT_API_KEY
- JELLYFIN_API_KEY
- JWT_SECRET
- TMDB_API_KEY

El gate 0058 exige inventario exacto, reinicio de consumidores tras rotar, revocaci?n de valores antiguos y validaci?n posterior. No rota ni imprime secretos por s? mismo.
\n## Runbook y frontera de autorizaci?n\n\nSe a?adi? un runbook de rotaci?n con orden expl?cito: QBITTORRENT_PASSWORD, QBITTORRENT_API_KEY, JACKETT_API_KEY, JELLYFIN_API_KEY, TMDB_API_KEY y JWT_SECRET al final para evitar invalidar sesiones antes de validar integraciones externas. La rotaci?n real exige la frase exacta AUTORIZO ROTACION CREDENCIALES 0058; mensajes gen?ricos como continua no autorizan mutaci?n. El inventario y source map se mantienen por nombre de variable, sin valores. TMDB_API_KEY aparece en compose como interpolaci?n ${TMDB_API_KEY}; la referencia encontrada en discovery-rows.tsx es texto de interfaz, no inyecci?n del valor.\n\n## Source map y validaci?n por secreto\n\nSe a?adi? un mapa estructurado de las seis credenciales sensibles, sus consumidores API/worker, fuentes de configuraci?n observadas y validaciones m?nimas posteriores a rotaci?n. El mapa no contiene valores. Cada secreto queda asociado a checks funcionales concretos: qBittorrent auth/API, consulta Jackett, cat?logo Jellyfin, lookup TMDB y, para JWT_SECRET, emisi?n de token nuevo y acceso a ruta protegida.\n\n## Gate secuencial de rotaci?n\n\nSe a?adi? un gate que impide saltar pasos: cada credencial debe quedar rotada, propagada a consumidores, validada funcionalmente y con el valor anterior revocado antes de avanzar a la siguiente. La secuencia permanece fijada y JWT_SECRET contin?a siendo el ?ltimo paso.\n\n## Matriz de rollback por credencial\n\nSe a?adi? una matriz de rollback por las seis credenciales sensibles. Cada entrada define una acci?n de restauraci?n del valor previo y las validaciones funcionales que deben repetirse despu?s del rollback. La matriz no contiene valores ni secretos.\n
## Attestation de readiness 0058

Se a?adi? retirement_secret_rotation_readiness_0058.py y docs/secret-rotation-readiness-0058-20261221.json. La decisi?n integrada exige inventario exacto, source map v?lido, secuencia v?lida, matriz de rollback v?lida, gate de autorizaci?n expl?cita presente y ausencia de valores secretos en artefactos. Estado actual: ROTATION_READINESS_READY=True. Suite completa 0058: 40 passed. Esto certifica preparaci?n t?cnica, no autoriza ni ejecuta la rotaci?n real.

## Cierre t?cnico 0058

Suite backend completa ejecutada tras todos los gates: 2446 passed, 2 warnings en 106.80 s. Los warnings son deprecaciones de Starlette/FastAPI y no fallos funcionales. El ?rbol de trabajo conten?a un cambio local previo en frontend/app/release.json; se excluy? expresamente y no forma parte del cierre 0058. El bloque 0058 queda t?cnicamente READY, sin haber rotado credenciales reales.
