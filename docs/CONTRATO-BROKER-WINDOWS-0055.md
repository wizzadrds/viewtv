# Integraci?n Windows 0055 ? contrato previo al despliegue

- Mantener intacto el servicio 0052 instalado.
- Separar transporte, autenticaci?n, autorizaci?n y ejecuci?n.
- Limitar mensajes a 512 bytes antes de interpretar el contenido.
- No ampliar la ACL del pipe a Everyone ni a usuarios gen?ricos.
- Identificar expl?citamente al cliente Docker antes de habilitar acceso.
- Compartir una ?nica autoridad durable de custodia para START y STOP.
- No reenviar ?rdenes inciertas ni liberar custodia autom?ticamente.
- Validar primero con transporte ficticio, sin acceso a qBittorrent real.
- Requerir autorizaci?n expresa antes de modificar listeners, firewall o credenciales.
- Bloquear despliegue si existe cualquier ruta alternativa de control no inventariada.

Pendiente: dise?o y prueba del transporte autenticado Docker-Windows.
