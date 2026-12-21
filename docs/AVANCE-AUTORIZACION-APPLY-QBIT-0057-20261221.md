# 0057 - frontera de autorizaci?n para Apply

El bloque 0057 separa readiness t?cnico de autorizaci?n real de cambio. El gate exige simult?neamente attestation READY del 0056, autorizaci?n expl?cita del operador, ventana de cambio abierta y rollback verificado. Sin las cuatro condiciones, Apply queda bloqueado. Este bloque no aplica cambios al firewall ni a qBittorrent.

## Runbook dry-run 0057

Se a?adi? retirement_qbit_change_runbook_0057.py y scripts/viewtv_qbit_change_runbook_0057.ps1. El runbook fija prechecks, secuencia de creaci?n de reglas, validaciones antes de deshabilitar reglas amplias, postchecks y rollback completo al backup. El dry-run real en Windows confirm? OperatorAuthorized=False y ChangeWindowOpen=False y no realiz? cambios. Suite 0057 completa: 11 passed. Apply sigue bloqueado hasta una autorizaci?n expl?cita y una ventana de cambio abierta.

## Intenci?n expl?cita del operador

Se a?adi? retirement_qbit_operator_intent_0057.py. El gate exige la frase exacta AUTORIZO APPLY FIREWALL QBIT 0057, una attestation de readiness con formato v?lido, rollback verificado y ventana de cambio abierta. Mensajes gen?ricos como continua se rechazan expl?citamente como autorizaci?n. Solo si todas las condiciones se cumplen se genera un hash SHA-256 de intenci?n auditable. Este control no aplica cambios por s? mismo.
