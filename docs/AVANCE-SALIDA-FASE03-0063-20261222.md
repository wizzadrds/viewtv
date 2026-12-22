# 0063 - gate de salida formal de fase 03

La fase 03 no se cierra por preparaci?n t?cnica; se cierra solo cuando las dos mutaciones reales pendientes se han ejecutado y validado.

## Bloqueadores actuales

1. Firewall qBittorrent:
   - requiere la frase exacta `AUTORIZO APPLY FIREWALL QBIT 0057`;
   - ejecutar Apply;
   - validar postchecks y rollback.

2. Rotaci?n de credenciales:
   - requiere la frase exacta `AUTORIZO ROTACION CREDENCIALES 0058`;
   - rotar en el orden definido por 0058;
   - validar propagaci?n, revocaci?n del valor anterior y postchecks.

## Criterio de salida

La fase 03 solo puede declararse cerrada cuando:
- el firewall real fue aplicado;
- sus postchecks pasan;
- las credenciales fueron rotadas;
- sus postchecks pasan;
- rollback queda verificado;
- la suite backend de regresi?n pasa.

Hasta entonces el estado formal correcto sigue siendo 03/06, aunque la preparaci?n de fase 04 est? READY.

## Estado real actual

En el estado actual, rollback y suite de regresi?n est?n preparados, pero qbit_firewall_applied=False y credentials_rotated=False. Por tanto, PHASE03_COMPLETE=False. Esto es un bloqueo operativo deliberado, no un fallo de implementaci?n.
