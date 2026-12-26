# Laboratorio 6.4 — Autenticación de dos factores con Google Authenticator

[Inicio](../../README.md) · [Módulo 06](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Integrar autenticación TOTP en el acceso SSH mediante PAM y Google Authenticator.

## Entorno

CentOS Stream 8; OpenSSH y Google Authenticator PAM; consola local; dispositivo con aplicación TOTP.

## Implementación

La autenticación de dos factores combina un conocimiento del usuario con una prueba adicional de posesión basada en códigos TOTP. En CentOS Stream 8 se integra Google Authenticator con PAM para el acceso SSH de una cuenta autorizada.

### Secuencia de trabajo

1. Instalar el módulo PAM y registrar TOTP localmente para la cuenta de prueba.
2. Integrar el módulo de autenticación y revisar la configuración efectiva de OpenSSH.
3. Conservar la consola de recuperación y validar una sesión nueva, sin copiar ni publicar códigos ni semillas.

### Consideraciones técnicas

TOTP depende de una semilla única y de la sincronización de hora entre servidor y dispositivo. Una imagen del QR o la semilla equivaldría a revelar el factor de posesión. Mantener una vía de recuperación y proteger códigos de emergencia.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Validación

```bash
sudo sshd -t
sudo grep -E 'PasswordAuthentication|ChallengeResponseAuthentication|KbdInteractiveAuthentication|AuthenticationMethods' /etc/ssh/sshd_config
sudo journalctl -u sshd --since today
```
Realiza una conexión nueva desde el cliente y valida el comportamiento del segundo factor con la cuenta de prueba.

### Interpretación de la comprobación

Validar sintaxis de sshd antes de aplicar el cambio. En el ensayo, una conexión nueva debe comportarse de acuerdo con la política de autenticación configurada y los registros PAM.

## Diagnóstico y resolución de problemas

Comprueba la sincronización horaria, inscripción TOTP, configuración efectiva de sshd y registros PAM si no se solicita el código.

## Consideraciones de seguridad

No compartir QR, semillas TOTP, contraseñas ni códigos de recuperación. Conservar acceso de recuperación y evitar configuraciones que omitan el segundo factor para cuentas no inscritas.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 6.3](../6.3-snort-ids/README.md)
