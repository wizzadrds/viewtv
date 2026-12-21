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
