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
\n## Runbook y frontera de autorizaci?n\n\nSe a?adi? un runbook de rotaci?n con orden expl?cito: QBITTORRENT_PASSWORD, QBITTORRENT_API_KEY, JACKETT_API_KEY, JELLYFIN_API_KEY, TMDB_API_KEY y JWT_SECRET al final para evitar invalidar sesiones antes de validar integraciones externas. La rotaci?n real exige la frase exacta AUTORIZO ROTACION CREDENCIALES 0058; mensajes gen?ricos como continua no autorizan mutaci?n. El inventario y source map se mantienen por nombre de variable, sin valores. TMDB_API_KEY aparece en compose como interpolaci?n ${TMDB_API_KEY}; la referencia encontrada en discovery-rows.tsx es texto de interfaz, no inyecci?n del valor.\n