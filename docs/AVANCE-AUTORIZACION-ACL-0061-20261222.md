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

## Attestation de readiness 0061

Se a?adi? retirement_acl_authorization_readiness_0061.py y docs/acl-authorization-readiness-0061-20261222.json. La attestation exige que la frase expl?cita sea obligatoria, que continua no autorice, que readiness 0060 y el precheck vivo sean requisitos, que la ventana de cambio y rollback est?n exigidos y que Apply siga deshabilitado. Estado actual: ACL_AUTHORIZATION_0061_READY=True.

## Cierre t?cnico 0061

Suite backend completa ejecutada tras integrar la attestation de autorizaci?n: 2539 passed, 2 warnings en 90.82 s. Los warnings son deprecaciones de Starlette/FastAPI y no fallos funcionales. El cambio local previo en frontend/app/release.json se excluy? expresamente. El bloque 0061 queda t?cnicamente READY y cerrado; la mutaci?n real de ACL sigue requiriendo la frase exacta AUTORIZO APPLY ACL 0061 y el Apply contin?a deshabilitado hasta el paso revisado final.
