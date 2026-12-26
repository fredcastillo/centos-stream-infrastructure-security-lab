# Procedimiento — Laboratorio 4.2

[Volver a la práctica](README.md) · [Módulo 04](../README.md)

**Entorno:** CentOS Stream 10; Postfix; cliente mailx o s-nail disponible; cuenta de correo de prueba y credencial de aplicación específica.

## 1. Instalar Postfix y revisar tipos de mapas
```bash
sudo dnf install postfix
sudo dnf search mailx
sudo postconf -m
sudo cp -a /etc/postfix/main.cf /etc/postfix/main.cf.bak
```
Instala el cliente disponible (mailx o s-nail). Integra los parámetros de main.cf.fragment con postconf -e o sudoedit; conserva la configuración base y usa el tipo LMDB solo si postconf -m lo confirma.

## 2. Crear el mapa SMTP
```bash
sudo install -m 600 /dev/null /etc/postfix/sasl_passwd
sudoedit /etc/postfix/sasl_passwd
```
Consulta sasl_passwd.example y suministra tus propias credenciales autorizadas. No incluyas la contraseña en comandos de terminal ni en Git.
```bash
sudo postmap lmdb:/etc/postfix/sasl_passwd
sudo chmod 600 /etc/postfix/sasl_passwd /etc/postfix/sasl_passwd.lmdb
sudo postfix check
sudo systemctl enable --now postfix
sudo systemctl reload postfix
```

## 3. Validar correo
Prepara Maildir para el usuario con `mkdir -p "$HOME"/Maildir/{cur,new,tmp}` y realiza una prueba únicamente hacia una cuenta controlada, sustituyendo destinatario por la dirección de pruebas:
```bash
printf 'Mensaje de verificación del laboratorio\n' | mailx -s 'Prueba SMTP' destinatario@example.invalid
```

## Comprobaciones

```bash
sudo postfix check
systemctl is-active postfix
sudo postqueue -p
sudo journalctl -u postfix --since today
```
Confirma el estado del servicio y la entrega a la cuenta autorizada; revisa los logs si el mensaje queda en cola.

## Seguridad y recuperación

No operar como relay abierto. Limitar mynetworks al loopback, cifrar SMTP, restringir los mapas y revocar credenciales cuando el laboratorio concluya.

[Volver a la práctica](README.md)
