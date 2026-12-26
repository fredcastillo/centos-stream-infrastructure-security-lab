# Laboratorio 6.2 — Filtrado de puertos con iptables y firewalld

[Inicio](../../README.md) · [Módulo 06](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Observar el efecto de reglas de filtrado sobre servicios HTTP, FTP y SSH en una red privada de laboratorio.

## Entorno

CentOS Stream 10; firewalld activo; servicios httpd, sshd y vsftpd; cliente de prueba; acceso por consola local.

## Implementación

El firewall controla qué tráfico puede alcanzar servicios de red. La práctica prepara servicios HTTP, SSH y FTP de demostración y observa cómo cambia su accesibilidad con reglas temporales de firewalld, comparando la sintaxis y las tablas de iptables en un escenario separado.

### Secuencia de trabajo

1. Verificar cuáles servicios escuchan y qué zona de firewalld está activa.
2. Añadir reglas temporales de bloqueo desde consola y realizar pruebas desde un cliente autorizado.
3. Retirar las reglas y comparar resultados; en otra VM, observar una regla equivalente de iptables sin combinar gestores.

### Consideraciones técnicas

Una regla del firewall puede bloquear una solicitud aunque el proceso siga escuchando. Las conexiones existentes podrían comportarse distinto a conexiones nuevas. Evita bloquear tu única sesión SSH: usa consola, reglas temporales y pruebas sobre una red autorizada.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=5KF4kCDzi6Y"><img src="https://i.ytimg.com/vi/5KF4kCDzi6Y/hqdefault.jpg" alt="Video 6.2: Filtrado de puertos con iptables y firewalld" width="420"></a></p>

[Ver laboratorio 6.2 en YouTube](https://www.youtube.com/watch?v=5KF4kCDzi6Y)

## Validación

```bash
sudo firewall-cmd --zone=public --list-all
sudo ss -lntp
sudo journalctl -u firewalld --since today
```
Desde el cliente autorizado, compara la respuesta de los puertos antes, durante y después del bloqueo temporal.

### Interpretación de la comprobación

La prueba exige distinguir servicio escuchando de servicio alcanzable. Comparar el estado inicial, el bloqueo temporal y la recuperación de conectividad permite comprobar el efecto de la política.

## Diagnóstico y resolución de problemas

Si no cambia la respuesta, confirma zona, orden de reglas y que los servicios estén escuchando. Una conexión ya establecida puede comportarse diferente de una nueva.

## Consideraciones de seguridad

No bloquear SSH desde una sesión remota única. Usar reglas temporales, consola de recuperación y una política de firewall coherente.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 6.1](../6.1-gpg-encryption/README.md) · [Siguiente: 6.3](../6.3-snort-ids/README.md)
