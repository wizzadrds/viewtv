# Despliegue 0054 ? 21 diciembre 2026

Adaptaci?n del visionado por perfiles sobre las im?genes activas 0017, conservando HLS.
API: viewtv:perfiles-0054-api (5222b5f7ba64).
Frontend: viewtv-frontend:perfiles-0054 (24d1962e9399).
Ambos saludables, sin reinicios; LAN HTTP 200; SQLite integrity_check ok.
Overlay persistente: /home/viewtv/viewtv-backups/compose.perfiles-0054.yaml.
Rollback: viewtv:rollback-pre-0054 y viewtv-frontend:rollback-pre-0054.
Copia SQLite consistente previa: C:/VIEWTV/backups/pre-0053-20261221-165352/viewtv.db.
Pruebas frontend espec?ficas 5/5 y TypeScript sin errores.
Pendiente confirmar funcionalmente reproducci?n con dos perfiles reales.
No se modificaron worker, Jellyfin ni catalogador.
