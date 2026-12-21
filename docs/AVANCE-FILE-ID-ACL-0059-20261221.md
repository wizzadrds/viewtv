# 0059 - inventario File ID / ACL exacta

Preparaci?n read-only de la fase 04.

La ra?z l?gica observada en worker/download_verifier.py es /media/descargas_temporales.

El gate 0059 exige antes de cualquier ACL:
- resolver la ruta host real;
- capturar identificador de volumen;
- capturar File ID exacto;
- prohibir ACL recursiva por carpeta.

Este bloque no modifica permisos ni ACL.
