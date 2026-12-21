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
