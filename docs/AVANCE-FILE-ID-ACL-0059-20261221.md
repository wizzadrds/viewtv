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
