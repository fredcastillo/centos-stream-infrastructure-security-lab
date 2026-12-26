# Procedimiento — Laboratorio 6.4

[Volver a la práctica](README.md) · [Módulo 06](../README.md)

**Entorno:** CentOS Stream 8; OpenSSH y Google Authenticator PAM; consola local; dispositivo con aplicación TOTP.

### 1. Instalar Google Authenticator
```bash
sudo dnf install epel-release -y
sudo dnf install google-authenticator -y
google-authenticator
```
Ejecuta la configuración con el usuario que va a autenticarse. Registra el secreto únicamente en tu aplicación TOTP y guarda códigos de recuperación en un lugar privado.

### 2. Integrar el módulo PAM
Haz una copia del archivo /etc/pam.d/sshd y edítalo conservando el resto de las reglas.
```bash
sudo cp -a /etc/pam.d/sshd /etc/pam.d/sshd.bak
sudo nano /etc/pam.d/sshd
```
Añade la línea del módulo de autenticación:
```text
auth required pam_google_authenticator.so
```

### 3. Configurar SSH
```bash
sudo cp -a /etc/ssh/sshd_config /etc/ssh/sshd_config.bak
sudo nano /etc/ssh/sshd_config
```
Configuración de la práctica:
```text
UsePAM yes
ChallengeResponseAuthentication yes
AuthenticationMethods password,keyboard-interactive
```
Comprueba la configuración antes de reiniciar el servicio. Mantén abierta la consola o una sesión administrativa de recuperación y registra todos los usuarios requeridos antes de exigir el segundo factor.
```bash
sudo sshd -t
sudo systemctl restart sshd
```

## Comprobaciones

```bash
sudo sshd -t
sudo grep -E 'PasswordAuthentication|ChallengeResponseAuthentication|KbdInteractiveAuthentication|AuthenticationMethods' /etc/ssh/sshd_config
sudo journalctl -u sshd --since today
```
Realiza una conexión nueva desde el cliente y valida el comportamiento del segundo factor con la cuenta de prueba.

## Seguridad y recuperación

No compartir QR, semillas TOTP, contraseñas ni códigos de recuperación. Conservar acceso de recuperación y evitar configuraciones que omitan el segundo factor para cuentas no inscritas.

[Volver a la práctica](README.md)
