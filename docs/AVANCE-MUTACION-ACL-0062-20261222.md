# 0062 - implementaci?n de mutaci?n ACL

Implementa el cambio transaccional exacto sobre C:\\VIEWTV\\media\\descargas_temporales.

Principios:
- File ID exacto obligatorio antes y despu?s;
- path exacto;
- frase de autorizaci?n 0061;
- ventana de cambio abierta;
- backup previo obligatorio;
- sin recursividad;
- deshabilita herencia solo en el target conservando reglas heredadas como expl?citas;
- elimina ?nicamente reglas expl?citas de Authenticated Users que incluyan Modify;
- postcheck obligatorio;
- rollback autom?tico desde backup ante cualquier fallo.

El script se entrega en dry-run por defecto. No se ejecuta Apply en este bloque.

## Dry-run real Windows

Se ejecut? scripts/viewtv_acl_mutation_0062.ps1 sin -Apply. Valid? el target, File ID y backup; describi? la desactivaci?n de herencia solo en el objeto exacto, la eliminaci?n del Modify amplio y el rollback autom?tico. Resultado: DRYRUN ONLY - no ACL changes made.
