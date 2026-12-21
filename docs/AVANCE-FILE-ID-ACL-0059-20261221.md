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
\n## Target ACL y diff m?nimo\n\nSe defini? el target de ACL sin aplicarlo. El objetivo conserva FullControl para Administradores y SYSTEM, conserva ReadAndExecute para Usuarios y elimina ?nicamente el permiso Modify de Usuarios autentificados. El dise?o exige deshabilitar herencia solo sobre el objeto objetivo y proh?be cualquier operaci?n recursiva. El diff esperado es exactamente una sola eliminaci?n l?gica: AuthenticatedUsers: Modify -> ausente.\n