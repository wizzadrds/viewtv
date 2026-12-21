# 0059 - inventario File ID / ACL exacta

Preparaci?n read-only de la fase 04.

La ra?z l?gica observada en worker/download_verifier.py es /media/descargas_temporales.

El gate 0059 exige antes de cualquier ACL:
- resolver la ruta host real;
- capturar identificador de volumen;
- capturar File ID exacto;
- prohibir ACL recursiva por carpeta.

Este bloque no modifica permisos ni ACL.

## Identidad host resuelta

La configuraci?n versionada mapea /media a /mnt/c/VIEWTV/media. El objetivo l?gico /media/descargas_temporales corresponde a C:\VIEWTV\media\descargas_temporales. Windows confirm? existencia, volumen C:, serial EE4E-C000 y File ID 0x000000000000000000680000000213f6. Se a?adi? snapshot y gate exacto; cualquier drift de ruta, volumen, File ID o solicitud de ACL recursiva bloquea el paso. No se modificaron ACL.

## Baseline ACL read-only

Se captur? la ACL actual del directorio objetivo sin modificarla. Para evitar publicar identificadores locales, no se guarda el propietario ni el SDDL completo. La huella estructural confirma: Administradores=FullControl, SYSTEM=FullControl, Usuarios=ReadAndExecute, Usuarios autentificados=Modify y presencia de entradas heredadas. Se a?adi? un gate que exige esta forma basal y vuelve a bloquear cualquier solicitud de ACL recursiva.
\n## Target ACL y diff m?nimo\n\nSe defini? el target de ACL sin aplicarlo. El objetivo conserva FullControl para Administradores y SYSTEM, conserva ReadAndExecute para Usuarios y elimina ?nicamente el permiso Modify de Usuarios autentificados. El dise?o exige deshabilitar herencia solo sobre el objeto objetivo y proh?be cualquier operaci?n recursiva. El diff esperado es exactamente una sola eliminaci?n l?gica: AuthenticatedUsers: Modify -> ausente.\n\n## Backup y plan reversible\n\nSe cre? un backup local de la ACL previa en C:\\VIEWTV\\backups\\acl-0059-20261221\\acl-before.xml. El contenido no se versiona; solo se fija su SHA-256 en el gate de cambio. El File ID se volvi? a comprobar y coincide con el snapshot. Se a?adi? un script dry-run que valida File ID y presencia del backup, describe el cambio m?nimo y el rollback, y mantiene Apply deshabilitado sin autorizaci?n expl?cita.\n
## Dry-run real Windows

Se ejecut? scripts/viewtv_acl_change_0059.ps1 sin -Apply desde Windows. El precheck valid? el File ID esperado y la presencia del backup local. El resultado fue DRYRUN ONLY - no ACL changes made. No se modificaron ACL, herencia ni propietario.

## Attestation de readiness 0059

Se a?adi? retirement_acl_readiness_0059.py y docs/acl-readiness-attestation-0059-20261221.json. La decisi?n integrada exige identidad host v?lida, baseline ACL v?lido, diff m?nimo, backup verificado, dry-run validado y prohibici?n de ACL recursiva. Estado actual: ACL_READINESS_READY=True. Esto certifica preparaci?n t?cnica, no autoriza ni ejecuta el cambio real de ACL.

## Cierre t?cnico 0059

Suite backend completa ejecutada tras todos los gates: 2494 passed, 2 warnings en 104.71 s. Los warnings son deprecaciones de Starlette/FastAPI y no fallos funcionales. El ?rbol de trabajo conten?a un cambio local previo en frontend/app/release.json; se excluy? expresamente y no forma parte del cierre 0059. El bloque 0059 queda t?cnicamente READY, sin haber aplicado ACL reales.
