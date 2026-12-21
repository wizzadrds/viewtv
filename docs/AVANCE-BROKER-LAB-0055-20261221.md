# Avance 0055 ? 2026-12-21

Estado: laboratorio, no desplegado. 43 pruebas dirigidas superadas.
El protocolo autentica sobres START/STOP, registra identificadores y hashes antes de ejecutar con MockTransport, conserva resultados inciertos y bloquea repetici?n por hash. Se verificaron cierres abruptos de procesos y dos admisiones concurrentes.
La admisi?n START integrada consulta custodia e intenci?n 0046 en la misma transacci?n.
Limitaciones: m?dulos experimentales alternativos sin custodia obligatoria; falta protecci?n durante ejecuci?n, reconciliaci?n, integraci?n STOP con 0038, servicio Windows y aislamiento de accesos alternativos. No hay autorizaci?n de borrado f?sico.
No se modificaron torrents, firewall ni producci?n. No se debe desplegar este prototipo.

Actualizaci?n: 58 pruebas dirigidas superadas; regresi?n anterior 2244 pruebas, dos advertencias. Puente STOP 0038 y gateway compartido incorporados. Persistencia FULL expl?cita en conexiones del gateway y puente. Sin liberaci?n de custodia, sin transporte real, sin despliegue.

Cierre de laboratorio parcial: 61 pruebas dirigidas. Observaci?n fresca de STOP y recuperaci?n de respuesta incierta sin reenv?o. La liberaci?n queda expresamente bloqueada hasta disponer de autoridad exclusiva real y pol?tica de reconciliaci?n aprobada. El servicio Windows 0052 sigue siendo HEALTH ?nicamente.

Regresi?n completa: 2262 passed, 2 warnings, 79.41s, exit 0.

Transporte experimental: 69 pruebas Python; 12 comprobaciones Windows (firma, interoperabilidad, receptor y guardas de plazo). Sin listener, sin servicio nuevo, sin prueba efectiva de timeout. Regresi?n global anterior 2262/2262.

Prueba reproducible C# de timeout sint?tico: flujo en memoria compatible con ReadTimeout, espera de 50 ms y IOException; rechazo confirmado. No prueba socket real. Total comprobaciones Windows: 13.

Cliente Python offline build_frame: valida comando y clave, firma y encapsula. Cuatro pruebas nuevas, 73/73 en Docker sin red. Sin transporte real ni gesti?n de claves de producci?n.

Integraci?n experimental por stdout/base64 Docker a Windows: scripts de vectores y receptor guardados. Ejecuci?n PS1 bloqueada por pol?tica de ejecuci?n Windows (PSSecurityException). No se cambi? la pol?tica; prueba pendiente, no equivale a transporte permanente.

### Prueba nativa Docker-Windows

RemoteSigned no permite ejecutar el PS1 sin firma desde la ruta UNC de WSL. Se incorpora scripts/viewtv_broker_stream_console_0055.cs, compilado con csc.exe de .NET Framework en Windows. Docker sin red genero dos vectores START/STOP de laboratorio y el receptor nativo devolvio DOCKER_WINDOWS_STREAM_PASS=2, EXIT=0. Clave sintetica, transporte stdout/base64, sin cambios de politica, firewall, servicios ni torrents. El ejecutable temporal no se versiona. No demuestra custodia real ni transporte de produccion.

### Pruebas negativas del receptor nativo

Cinco casos ejecutados en Windows con vectores Docker sin red: HMAC alterado (exit 3), segundo mensaje ausente (exit 1), tercer mensaje adicional (exit 4), Base64 invalido (exit 2), trama truncada (exit 3). Los cinco rechazados. El lector de consola sigue siendo de laboratorio: ReadLine no impone limite previo de memoria ni plazo de lectura. No usar como listener de produccion.

### Limite de entrada de consola

Lectura incremental limitada a 728 caracteres Base64 por linea, sin ReadLine ilimitado. Compilacion nativa correcta y pruebas Docker-Windows: dos mensajes validos aceptados, 729 caracteres rechazados (exit 1), mensaje extra rechazado (exit 4), mensaje ausente rechazado (exit 1). Sigue pendiente el plazo de lectura y el transporte definitivo.

### Plazo total del ejecutable de laboratorio

Task<int> de lectura con espera maxima de 5000 ms; solo Main publica exito. Compilado con csc de Windows. Dos vectores validos aceptados. Entrada mantenida abierta tras el primer vector: exit 5, sin salida de exito, tiempo observado 5040 ms incluyendo arranque. El limite depende de la terminacion del proceso de consola; no cancela una lectura dentro de un servicio persistente. No es transporte de produccion.

### Prototipo de cierre del canal

ViewtvCancelable0055 posee el Stream, verifica en una tarea y solicita Dispose al vencer el plazo. Compilado en Windows: dos vectores Docker validos y streams cerrados, una trama truncada rechazada. Pendiente probar lectura bloqueada real; Dispose puede bloquear o no cancelar segun el Stream, y la tarea puede sobrevivir al plazo. No habilitar en servicio permanente hasta resolver estas limitaciones.

### Cancelacion de lectura bloqueada

Se a?adieron dos pruebas nativas en Windows para ViewtvCancelable0055. Un Stream bloqueado controlado fue liberado por Dispose tras agotar 200 ms y termin? en 206 ms. Un NamedPipeServerStream real, conectado a un cliente que no enviaba datos, fue interrumpido al agotar 250 ms y termin? en 253 ms; el cliente ya no pudo escribir despues del cierre. Esto valida el mecanismo para pipes locales de Windows en el laboratorio. Sigue sin autorizar despliegue: falta integrar autenticacion/ACL del cliente Docker y demostrar recuperaci?n repetida en un proceso persistente.

### Recuperacion persistente tras timeouts

Prueba nativa Windows: cinco NamedPipeServerStream consecutivos con clientes conectados que no enviaban datos agotaron 150 ms y fueron cerrados por ViewtvCancelable0055. Sin reiniciar el proceso de prueba, una sexta conexion recibio un frame START autentico generado desde Docker y fue verificada correctamente. Resultado: PERSISTENT_RECOVERY_PASS=5_TIMEOUTS_PLUS_VALID. Esto demuestra recuperacion repetida del mecanismo de lectura/cierre en el laboratorio; aun no demuestra identidad/ACL del cliente Docker ni despliegue del servicio.

### Identidad del cliente Docker y autenticacion separada

Inventario read-only: Docker Desktop reporta OSType=linux y el contenedor Linux resuelve host.docker.internal, pero no expone una ruta de named pipe Windows utilizable por el contenedor. Por tanto, el pipe 0052 no se considera transporte directo Docker-Windows. Sin abrir listeners ni cambiar firewall, se a?adi? retirement_broker_client_auth_lab_0055.py: cliente exacto viewtv-docker, clave sintetica de 32 bytes en laboratorio, HMAC con dominio propio, nonce de 16..64 bytes y registro durable de nonces para bloquear replay antes de entregar el frame autenticado a capas posteriores. Pruebas: cliente valido, replay, cliente desconocido, firma con clave equivocada y frame modificado. Suite dirigida 0055: 77 passed. Esto autentica posesion de una clave por cliente; no demuestra todavia identidad de proceso/host ni constituye credencial de produccion.

### Sesion autenticada con caducidad y contador durable

Se a?adi? retirement_broker_session_auth_lab_0055.py para complementar el nonce por mensaje con estado monotono persistente por cliente: HMAC con dominio propio, timestamp emitido, tolerancia maxima de 30 s y contador estrictamente creciente almacenado en SQLite. El contador sobrevive al cierre y reapertura de la base; se rechazan contador repetido, timestamp caducado, timestamp anterior al ultimo aceptado y payload modificado. Pruebas conjuntas de autenticacion: 8 passed. Suite dirigida completa 0055: 81 passed. Sigue siendo laboratorio: no hay clave de produccion, no hay listener nuevo y no se ha modificado firewall ni servicio 0052.

### Transporte TCP acotado sin listener real

Se a?adi? retirement_broker_tcp_transport_lab_0055.py con framing de 4 bytes big-endian, payload maximo de 1024 bytes, timeout maximo de 5 s, recv_exact acotado y restauracion del timeout previo. Pruebas sobre socketpair sin red externa: round-trip, rechazo de oversize antes de enviar, longitud declarada excesiva, cuerpo truncado, timeout sin datos, timeout con cabecera parcial y recuperacion en una conexion nueva tras una conexion invalida. Resultado especifico: 7 passed. Suite dirigida completa 0055: 88 passed. No se abri? ningun listener real ni se modifico firewall. La prueba host.docker.internal queda pendiente de autorizacion expresa para abrir un listener efimero en Windows.

### Gateway TCP autenticado integrado

Se a?adi? retirement_broker_tcp_gateway_lab_0055.py integrando, en este orden, framing TCP acotado, autenticacion de sesion durable y verificacion HMAC del frame 0055. Pruebas: comando START valido extremo a extremo, replay bloqueado antes de reutilizar el frame, firma de sesion invalida rechazada antes de decodificar el frame y HMAC de frame alterado rechazado despues de autenticar la sesion. Pruebas especificas: 4 passed. Suite dirigida completa 0055: 92 passed. No se abri? ningun listener real ni se modifico firewall, servicio 0052, qBittorrent o Jellyfin.

### Alcance real Docker a Windows por host.docker.internal

Prueba efimera real, sin regla nueva de firewall: un TcpListener de Windows de una sola conexion recibio desde un contenedor Linux Docker Desktop el token VIEWTV-0055-REACH y respondio VIEWTV-0055-ACK. El primer intento uso resolucion por defecto y fallo con IPv6 Network unreachable; el cliente de laboratorio se corrigio para resolver explicitamente AF_INET. Segundo intento: host.docker.internal resolvio a 192.168.65.254, el cliente recibio VIEWTV-0055-ACK y Windows registro WINDOWS_RECEIVED_OK. El listener se cerro al terminar. No se modifico firewall, servicio 0052, qBittorrent o Jellyfin. Implicacion: el transporte real Docker-Windows debe forzar IPv4 o implementar fallback controlado mientras IPv6 no sea alcanzable en este host.

### Mensaje wire unico para transporte y autenticacion

Se elimin? la dependencia de metadatos de autenticacion fuera del paquete. Se a?adi? retirement_broker_wire_lab_0055.py con version de protocolo, client_id ASCII acotado, issued_at, counter, firma de sesion de 32 bytes, longitud de frame y frame 0055, todo dentro de un unico mensaje binario. El gateway TCP 0055 ahora decodifica ese wire message y despues aplica autenticacion de sesion durable y HMAC del frame. Pruebas nuevas: round-trip wire, rechazo de byte sobrante, version incorrecta, client_id no ASCII y cuatro casos de gateway extremo a extremo incluyendo replay y firmas alteradas. Resultado conjunto nuevo: 8 passed. Suite dirigida completa 0055: 96 passed. Sigue sin desplegarse en servicio 0052 ni usar credenciales reales.

### Limites exactos del wire

Se a?adieron pruebas de borde para retirement_broker_wire_lab_0055.py: tama?os m?ximos de client_id y frame, timestamp/contador altos dentro del rango empaquetable, client_id vac?o, frame corto, frame excesivo y valores negativos. Las pruebas espec?ficas de wire quedan en 9 passed y la suite dirigida completa 0055 en 101 passed. No se modific? producci?n.

### Anti-replay persistente entre reinicios de proceso

Se a?adi? test_retirement_broker_session_restart_lab_0055.py usando una base SQLite en disco y procesos Python separados. El primer proceso acepta counter=1. Un segundo proceso, tras reabrir la misma base, rechaza counter=1 como replay. En una base nueva de prueba equivalente, un segundo proceso acepta counter=2 despues de que el primero aceptara counter=1. Resultado espec?fico: 2 passed. Suite dirigida completa 0055: 103 passed. Esto demuestra que el anti-replay no depende de memoria del proceso.

### Autoridad durable de sesion endurecida

Se reforzo retirement_broker_session_auth_lab_0055.py para exigir PRAGMA synchronous=FULL y verificarlo antes de aceptar estado de sesion. Tambien valida el esquema exacto de broker_client_sessions_0055 mediante PRAGMA table_info y rechaza conexiones que ya esten dentro de una transaccion ajena. Pruebas nuevas: restauracion/verificacion de synchronous FULL, rechazo de esquema existente con columna inesperada y rechazo de transaccion externa abierta. Pruebas dirigidas de sesion: 9 passed. Suite dirigida completa 0055: 106 passed.

### Frontera de autorizacion del gateway TCP

El gateway TCP autenticado ya no entrega bytes crudos tras validar HMAC. Ahora parsea el envelope 0055 y devuelve un AuthorizedCommand inmutable con operation, target normalizado y request_id. Solo START/STOP con hash 40/64 hex y request_id de 32 hex pueden cruzar esta frontera. Pruebas nuevas: comando valido normalizado, operacion desconocida, campo extra y request_id invalido, todos despues de autenticar correctamente la sesion y el frame. Pruebas gateway/autorizacion: 8 passed. Suite dirigida completa 0055: 110 passed.

### Dispatch autorizado sobre gateway de custodia existente

Se a?adi? retirement_broker_authorized_dispatch_lab_0055.py. El adaptador solo acepta AuthorizedCommand y una clave interna de 32 bytes, reconstruye un envelope canonico y lo pasa por retirement_broker_gateway_lab_0055.submit; no ejecuta qBittorrent directamente. Pruebas: STOP autenticado sin custodia exacta queda bloqueado sin POST, STOP autenticado con custodia registrada usa el bridge existente y conserva extras/descarga ajena, rechazo de objeto no AuthorizedCommand y rechazo de clave interna invalida. Pruebas especificas: 4 passed. Suite dirigida completa 0055: 114 passed.

### START autorizado mantiene fences y custodia

Se a?adieron pruebas sobre retirement_broker_authorized_dispatch_lab_0055 para START. Un START autenticado contra un hash ya custodiado queda bloqueado sin POST. Un START permitido crea/usa el intent durable 0046, hace un unico POST ficticio y deja el intent confirmada; un segundo START del mismo hash con otro request_id queda bloqueado y no genera un segundo POST. Pruebas nuevas: 2 passed. Suite dirigida completa 0055: 116 passed.

### START ambiguo no se reintenta

Se a?adi? test_retirement_broker_authorized_start_uncertain_lab_0055.py. Si el POST ficticio de START devuelve 500, el outcome queda uncertain y el intent 0046 permanece pendiente. Un segundo START del mismo hash con otro request_id queda bloqueado y no genera un segundo POST. Prueba espec?fica: 1 passed. Suite dirigida completa 0055: 117 passed.

### STOP ambiguo no se reintenta

Se a?adi? test_retirement_broker_authorized_stop_uncertain_lab_0055.py. Si el POST ficticio de STOP falla, el outcome queda uncertain. Un segundo STOP del mismo hash con otro request_id queda bloqueado y no genera un segundo POST. Prueba espec?fica: 1 passed. Suite dirigida completa 0055: 118 passed.

### Recuperacion uncertain tras reinicio

Se a?adi? test_retirement_broker_uncertain_restart_lab_0055.py usando la API durable real del journal de outcomes. Para START, tras cerrar y reabrir SQLite permanecen outcome uncertain e intent 0046 pendiente. Para STOP, tras reabrir permanece outcome uncertain y la custodia sigue registrada, sin POST adicional. Pruebas nuevas: 2 passed. Suite dirigida completa 0055: 120 passed.

### Cierre de laboratorio 0055

Regresion final ejecutada el 2026-12-21. Suite dirigida 0055: 120 passed. Suite backend completa: 2321 passed, 2 warnings en 84.76 s. Los warnings son deprecaciones de Starlette/FastAPI ya existentes y no fallos funcionales. Con esto se considera cerrado el bloque 0055 a nivel de laboratorio: transporte acotado, alcance real Docker-Windows por IPv4, autenticacion de cliente/sesion, anti-replay durable, wire unico, gateway autorizado, timeouts/cancelacion, recuperacion persistente y fences START/STOP. No equivale a despliegue: el servicio 0052 sigue sin START/STOP real y no se han modificado firewall, credenciales ni listeners persistentes.
