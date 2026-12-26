# Laboratorio 4.2 — Servidor de correo Postfix

[Inicio](../../README.md) · [Módulo 04](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Configurar Postfix como servicio de correo local y relay SMTP autenticado, utilizando Maildir y transporte TLS hacia un proveedor externo.

## Entorno

CentOS Stream 10; Postfix; cliente mailx o s-nail disponible; cuenta de correo de prueba y credencial de aplicación específica.

## Implementación

Postfix actúa como agente de transferencia de correo. En el escenario de laboratorio se configura entrega local mediante Maildir y envío hacia un proveedor SMTP externo mediante un relay autenticado con TLS.

### Secuencia de trabajo

1. Instalar Postfix, revisar los tipos de mapas disponibles e integrar la configuración de relay.
2. Crear localmente el mapa protegido con una credencial de aplicación autorizada; comprobar sintaxis y arrancar el servicio.
3. Enviar un mensaje ficticio a un buzón propio, comprobar recepción y revisar la cola y registros.

### Consideraciones técnicas

La autenticación ante el proveedor y la política de aceptación de correo del servidor son independientes. No se debe convertir el servidor en un relay abierto; el fichero de credenciales y su mapa compilado requieren permisos restringidos y no se versionan.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [main.cf.fragment](main.cf.fragment)
- [sasl_passwd.example](sasl_passwd.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=vaJTUvmzYWg"><img src="https://i.ytimg.com/vi/vaJTUvmzYWg/hqdefault.jpg" alt="Video 4.2: Servidor de correo Postfix" width="420"></a></p>

[Ver laboratorio 4.2 en YouTube](https://www.youtube.com/watch?v=vaJTUvmzYWg)

## Validación

```bash
sudo postfix check
systemctl is-active postfix
sudo postqueue -p
sudo journalctl -u postfix --since today
```
Confirma el estado del servicio y la entrega a la cuenta autorizada; revisa los logs si el mensaje queda en cola.

### Interpretación de la comprobación

Una cola vacía por sí sola no prueba que el correo haya llegado al buzón. Revisar el seguimiento del mensaje en los registros y confirmar la recepción desde la cuenta de prueba.

## Diagnóstico y resolución de problemas

Si falla la autenticación, revisa los requisitos del proveedor y permisos del mapa; confirma conectividad a SMTP 587 y certificados de confianza.

## Consideraciones de seguridad

No operar como relay abierto. Limitar mynetworks al loopback, cifrar SMTP, restringir los mapas y revocar credenciales cuando el laboratorio concluya.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 4.1](../4.1-apache-httpd/README.md) · [Siguiente: 4.3](../4.3-cups-printing/README.md)
