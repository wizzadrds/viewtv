# 0067 - Apply real firewall qBittorrent

El 22/12/2026 se ejecut? el Apply real previamente autorizado con la frase exacta `AUTORIZO APPLY FIREWALL QBIT 0057`.

## Cambios realizados

Se crearon y habilitaron:
- ViewTV qBit WebUI Loopback 8080 ? TCP 8080, perfil Private, RemoteAddress 127.0.0.1.
- ViewTV qBit BitTorrent TCP 26338 ? TCP 26338, perfil Private.
- ViewTV qBit BitTorrent UDP 26338 ? UDP 26338, perfil Private.

Se deshabilitaron ?nicamente las cuatro reglas amplias de qBittorrent inventariadas en 0056.

## Postchecks reales

- tres reglas objetivo habilitadas: PASS;
- cuatro reglas amplias conocidas deshabilitadas: PASS;
- reglas de aplicaci?n qBittorrent habilitadas restantes: 0;
- qBittorrent 8080 escuchando: PASS;
- BitTorrent TCP 26338 escuchando: PASS;
- BitTorrent UDP 26338 escuchando: PASS;
- API -> qBittorrent 8080: PASS;
- worker -> qBittorrent 8080: PASS.

Resultado: `QBIT_FIREWALL_APPLIED_AND_VALIDATED=True`.

La fase 03 todav?a no puede cerrarse porque sigue pendiente la rotaci?n real de credenciales 0058.
