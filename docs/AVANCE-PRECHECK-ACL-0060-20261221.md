# 0060 - precheck vivo ACL

Precheck read-only previo a cualquier Apply de fase 04.

Valida contra el estado preparado en 0059:
- File ID exacto;
- SHA-256 del backup ACL local;
- FullControl de Administradores y SYSTEM;
- ReadAndExecute de Usuarios;
- Modify de Usuarios autentificados todav?a presente en baseline;
- entradas heredadas todav?a presentes.

Cualquier drift bloquea el cambio. Este bloque no modifica ACL.

## Ejecuci?n read-only real

Precheck ejecutado en Windows contra C:\VIEWTV\media\descargas_temporales. Resultado: FILE_ID_OK=True, BACKUP_HASH_OK=True, ADMIN_FULL=True, SYSTEM_FULL=True, USERS_RX=True, AUTH_USERS_MODIFY=True e INHERITED_PRESENT=True. No se modificaron ACL.
\n## Runbook transaccional\n\nSe a?adi? un gate transaccional para el futuro Apply. Antes de aplicar exige precheck limpio, autorizaci?n expl?cita, ventana de cambio abierta y rollback verificado. Despu?s del cambio exige conservar el mismo File ID, Administradores/SYSTEM con FullControl, Usuarios con ReadAndExecute y ausencia del Modify amplio de Usuarios autentificados. Cualquier fallo posterior obliga a rollback. El script permanece en dry-run y el Apply real sigue intencionadamente deshabilitado.\n
## Dry-run transaccional real

Se ejecut? scripts/viewtv_acl_transaction_0060.ps1 sin -Apply desde Windows. El precheck valid? el target y el backup y el runbook describi? los postchecks y rollback obligatorio. Resultado final: DRYRUN ONLY - no ACL changes made.

## Attestation de readiness 0060

Tras el reinicio del host se repiti? el precheck real y sigui? limpio: File ID, hash del backup y baseline ACL sin drift. Se a?adi? retirement_acl_readiness_0060.py y docs/acl-readiness-attestation-0060-20261222.json. Estado actual: ACL_READINESS_0060_READY=True. El Apply real contin?a intencionadamente deshabilitado.

## Cierre t?cnico 0060

Suite backend completa ejecutada con el host recuperado tras el reinicio: 2520 passed, 2 warnings en 84.62 s. Los warnings son deprecaciones de Starlette/FastAPI y no fallos funcionales. El cambio local previo en frontend/app/release.json se excluy? expresamente. El bloque 0060 queda t?cnicamente READY y cerrado, con Apply de ACL todav?a deshabilitado.
