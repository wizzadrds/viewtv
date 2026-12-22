# 0061 - autorizaci?n expl?cita para Apply ACL

Este bloque separa preparaci?n t?cnica de mutaci?n real.

Frase exacta requerida:

`AUTORIZO APPLY ACL 0061`

La autorizaci?n solo es v?lida si adem?s:
- readiness 0060 es v?lido;
- el precheck vivo sigue limpio;
- la ventana de cambio est? abierta;
- el rollback est? verificado.

Mensajes gen?ricos como `continua`, `hazlo` o `s?` no autorizan la mutaci?n. Este bloque no aplica ACL.

## Runbook de autorizaci?n

Se a?adi? scripts/viewtv_acl_apply_authorization_0061.ps1. En dry-run valida target, File ID y backup; el futuro Apply exige la frase exacta y ventana de cambio abierta. Incluso con ambos presentes, la mutaci?n sigue intencionadamente deshabilitada hasta implementar el paso revisado final.

## Dry-run real Windows

Se ejecut? scripts/viewtv_acl_apply_authorization_0061.ps1 sin -Apply. Valid? el target, File ID y backup y termin? con DRYRUN ONLY - no ACL changes made. La frase exacta requerida permanece AUTORIZO APPLY ACL 0061; mensajes gen?ricos no autorizan la mutaci?n.
