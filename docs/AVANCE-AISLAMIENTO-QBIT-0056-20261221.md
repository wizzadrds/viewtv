# AVANCE AISLAMIENTO QBIT 0056 ? 2026-12-21

## Inventario read-only

- qBittorrent escucha WebUI en TCP 8080 sobre todas las interfaces.
- El puerto BitTorrent observado es 26338 y debe preservarse.
- ViewTV API y worker consumen qBittorrent por http://host.docker.internal:8080.
- Existen cuatro reglas inbound Allow asociadas a qbittorrent.exe, TCP/UDP y perfiles Public/Private, con LocalPort Any.
- No se observ? una conexi?n establecida a 8080 en el instante consultado; esto no prueba exclusividad.

## Gate 0056

Se a?adi? worker/retirement_qbit_isolation_gate_0056.py. El gate falla cerrado si:
- cambia el puerto WebUI esperado;
- cambia el puerto BitTorrent 26338;
- falta el consumidor ViewTV;
- aparece una ruta ViewTV distinta de host.docker.internal:8080;
- el WebUI sigue escuchando globalmente;
- permanecen reglas inbound amplias de qBittorrent.

El inventario actual queda BLOCKED por webui_not_restricted y broad_qbit_firewall_rules.

Pruebas: 5 passed.

## Estado

No se modificaron firewall, listeners, credenciales ni qBittorrent. Este bloque solo define y prueba las condiciones m?nimas de un aislamiento seguro.

## Objetivo 0056 validado en laboratorio

Se a?adi? retirement_qbit_isolation_target_0056.py con un objetivo expl?cito: WebUI en 8080 para la ruta existente de ViewTV, BitTorrent 26338 preservado, perfil Private ?nicamente, acceso TCP 8080 limitado al scope DockerDesktop y reglas TCP/UDP 26338 separadas. El validador rechaza perfil Public, WebUI remoto Any, p?rdida de UDP 26338 y cambio de ruta ViewTV. Pruebas: 5 passed. Esto es dise?o validado, no cambio aplicado.

## Plan reversible 0056

Se a?adi? retirement_qbit_isolation_plan_0056.py. El plan exige snapshot previo compatible y ordena 11 pasos reversibles: backup completo de firewall, inventario de listeners, creaci?n de reglas expl?citas 8080/26338, validaci?n de ViewTV y BitTorrent antes de deshabilitar reglas amplias, nueva validaci?n posterior, comprobaci?n de ausencia de Allow Public y rollback al backup si falla cualquier check. El plan bloquea cambios inesperados de puerto/ruta/estado previo. Pruebas: 5 passed. No se ha aplicado el plan real.

## Preflight read-only 0056

Se a?adi? retirement_qbit_isolation_preflight_0056.py y un snapshot sanitizado del inventario real. El preflight exige: proceso qBittorrent presente, WebUI 8080 en estado global esperado antes de migrar, listener BitTorrent 26338 presente, dos consumidores ViewTV apuntando a host.docker.internal:8080, cuatro reglas amplias actuales y backup de firewall presente. Con el snapshot real actual: READY_TO_APPLY=True, BLOCKERS=NONE. Esto significa que el estado previo coincide con el plan reversible; no significa autorizaci?n para aplicar cambios. Suite 0056 completa: 23 passed.

## Medici?n real de origen Docker Desktop

Se levant? un listener TCP ef?mero en Windows sobre 45959 y se conectaron viewtv-api-1 y viewtv-worker-1 a host.docker.internal. Windows observ? ambas conexiones con RemoteEndPoint=127.0.0.1, con puertos ef?meros distintos. El listener termin? tras dos conexiones y qued? cerrado. Por tanto, el objetivo 0056 se corrige: el Allow de 8080/TCP debe limitarse a scope Loopback, no al rango bridge 172.18.0.0/16 ni a una etiqueta gen?rica DockerDesktop. No se modific? firewall ni qBittorrent.

## Paquete de despliegue dry-run 0056

Se a?adi? un generador/validador de comandos firewall exactos y el script scripts/viewtv_qbit_firewall_0056.ps1. El conjunto permitido queda fijado a tres reglas: TCP 8080 Private con RemoteAddress 127.0.0.1, TCP 26338 Private Any y UDP 26338 Private Any. Cualquier variante del conjunto exacto falla el validador. El script solo ejecuta dry-run; el switch Apply termina con error intencionado hasta autorizaci?n expl?cita. Dry-run real ejecutado en Windows: tres comandos esperados impresos, cero cambios aplicados. Suite 0056 ampliada: 29 passed.

## Gate final previo a aplicaci?n real

Se a?adi? retirement_qbit_final_gate_0056.py. El gate final exige simult?neamente preflight READY, conjunto exacto de comandos, rollback preparado, backup presente y ausencia de drift. Solo entonces emite un token determinista SHA-256 del estado validado. El script PowerShell sigue sin poder mutar: sin token rechaza Apply y con token tambi?n rechaza Apply de forma intencionada; la presencia de token no basta todav?a para modificar firewall. Pruebas del gate: 8 passed.

## Verificaci?n live de drift 0056

Se a?adi? retirement_qbit_live_drift_0056.py y un snapshot sanitizado del estado real. La verificaci?n live comprueba proceso qBittorrent, listener WebUI 8080, listener BitTorrent 26338, recuento exacto de cuatro reglas inbound Allow asociadas a qBittorrent y presencia del backup esperado. Estado real observado: LIVE_DRIFT_CLEAN=True, BLOCKERS=NONE. Suite 0056 completa: 44 passed. No se modific? firewall ni qBittorrent.

## Transaction gate y manifest del backup

Se a?adi? retirement_qbit_transaction_gate_0056.py. El gate de transacci?n exige seis postcondiciones para commit: reglas nuevas creadas, ViewTV mantiene acceso a 8080, BitTorrent 26338 TCP y UDP siguen operativos, no queda Allow Public asociado a qBittorrent y las reglas amplias antiguas quedan deshabilitadas. Cualquier fallo fuerza rollback. Tambi?n se a?adi? un manifest sanitizado con los SHA-256 actuales de firewall-before.wfw y qbit-firewall-inventory.json; no contiene credenciales.

## Integridad del backup previa a Apply

Se a?adi? retirement_qbit_backup_integrity_0056.py y scripts/viewtv_qbit_backup_integrity_0056.ps1. El gate exige presencia y coincidencia SHA-256 tanto de firewall-before.wfw como de qbit-firewall-inventory.json. Verificaci?n real en Windows: ambos ficheros OK y BACKUP_INTEGRITY_OK=True. Suite 0056 completa: 58 passed. No se modific? firewall ni qBittorrent.

## Attestation final de readiness 0056

Se a?adi? retirement_qbit_readiness_attestation_0056.py. La decisi?n final combina seis condiciones: preflight READY, live drift limpio, integridad de backup v?lida, comandos exactos, rollback preparado y transaction gate preparado. Con el estado validado actual se obtuvo READINESS_READY=True y una attestation SHA-256 reproducible guardada en docs/qbit-readiness-attestation-0056-20261221.json. Suite completa 0056: 67 passed. Este cierre certifica preparaci?n t?cnica, no autorizaci?n para mutar el firewall.

## Cierre formal 0056

Suite backend completa ejecutada tras todos los gates: 2388 passed, 2 warnings en 95.48 s. Los warnings son deprecaciones de Starlette/FastAPI ya observadas y no fallos funcionales. El ?rbol de trabajo conten?a un cambio local previo en frontend/app/release.json; se excluy? expresamente y no forma parte del cierre 0056. El bloque 0056 queda cerrado como t?cnicamente READY, sin haber aplicado cambios reales al firewall ni a qBittorrent.
