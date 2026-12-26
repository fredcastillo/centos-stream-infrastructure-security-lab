# Laboratorio 7.3 — Controlador de dominio con Samba AD DC

[Inicio](../../README.md) · [Módulo 07](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Aprovisionar un dominio Active Directory compatible con un cliente Windows mediante Samba, DNS y Kerberos.

## Entorno

CentOS Stream 10; VM dedicada al controlador de dominio; cliente Windows compatible con unión a dominio; red aislada; hostname dc1.os3.test.

## Implementación

Samba AD DC permite aprovisionar un dominio de prueba compatible con Windows. Los componentes de directorio, DNS y Kerberos permiten localizar al controlador y autenticar cuentas centralizadas; el escenario requiere una VM dedicada y clientes configurados para utilizar su DNS.

### Secuencia de trabajo

1. Preparar hostname, resolución DNS, hora y dependencias; compilar Samba según el procedimiento.
2. Aprovisionar el dominio de laboratorio e iniciar los servicios de AD, comprobar DNS y Kerberos.
3. Configurar el DNS del cliente Windows para el DC, unir el equipo al dominio y probar una cuenta autorizada.

### Consideraciones técnicas

Las cuentas de dominio son diferentes de las cuentas locales del cliente. La hora y DNS son dependencias críticas de Kerberos; una dirección de DNS pública no puede resolver necesariamente los registros internos del dominio de prueba.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [samba-ad-dc.service](samba-ad-dc.service)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=0edXLjQwOM0"><img src="https://i.ytimg.com/vi/0edXLjQwOM0/hqdefault.jpg" alt="Video 7.3: Controlador de dominio con Samba AD DC" width="420"></a></p>

[Ver laboratorio 7.3 en YouTube](https://www.youtube.com/watch?v=0edXLjQwOM0)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=0edXLjQwOM0&amp;t=1407s"><img src="../../assets/frames/7.3-1407.jpg" alt="Comprobación de Kerberos · 23:27" width="238"></a> | **[23:27 · Comprobación de Kerberos](https://www.youtube.com/watch?v=0edXLjQwOM0&t=1407s)**<br>El controlador se prepara para solicitar un ticket de administrador. Comprueba el dominio y la vigencia del ticket con klist antes de incorporar el cliente. |
| <a href="https://www.youtube.com/watch?v=0edXLjQwOM0&amp;t=1804s"><img src="../../assets/frames/7.3-1804.jpg" alt="Sesión de Windows · 30:04" width="238"></a> | **[30:04 · Sesión de Windows](https://www.youtube.com/watch?v=0edXLjQwOM0&t=1804s)**<br>En el escritorio del cliente, ejecuta whoami y compara el prefijo de la cuenta con el dominio. Así distingues la sesión de dominio de una cuenta local. |

## Validación

```bash
systemctl status samba-ad-dc
host -t SRV _ldap._tcp.os3.test 192.168.56.10
host -t SRV _kerberos._tcp.os3.test 192.168.56.10
klist
sudo /usr/local/samba/bin/samba-tool user list
```
Comprueba DNS, obtención de ticket Kerberos y unión del cliente Windows desde la red privada.

### Interpretación de la comprobación

Los registros SRV indican al cliente dónde encontrar LDAP y Kerberos; un ticket válido demuestra que se completó el intercambio de autenticación. La unión a dominio se comprueba además desde Windows.

## Diagnóstico y resolución de problemas

La unión suele fallar por DNS incorrecto, diferencia de hora o puertos RPC/SMB bloqueados. Revisa journalctl y los logs del servicio, no desactives los controles.

## Consideraciones de seguridad

Usar un dominio privado reservado, credenciales únicas, firewall limitado a clientes autorizados y SELinux activo. No instalar un DC de prueba en una red corporativa real.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 7.2](../7.2-samba-file-server/README.md)
