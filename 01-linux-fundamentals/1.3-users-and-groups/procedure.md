# Procedimiento — Laboratorio 1.3

[Volver a la práctica](README.md) · [Módulo 01](../README.md)

**Entorno:** CentOS Stream 10; cuenta administrativa; cuentas desechables de laboratorio.

## 1. Crear cuenta y asignar contraseña
```bash
sudo useradd -m fredlab
sudo passwd fredlab
sudo usermod -aG wheel fredlab
id fredlab
su - fredlab
whoami
exit
```

## 2. Crear un grupo y agregar otro usuario
```bash
sudo groupadd labguest
sudo useradd -m labuser
sudo usermod -aG labguest labuser
getent group labguest
id labuser
```

## 3. Bloquear o eliminar cuentas de prueba
Revisa que las cuentas no contengan archivos necesarios antes de eliminar sus directorios personales.
```bash
sudo passwd -S labuser
sudo userdel -r labuser
sudo groupdel labguest
getent passwd labuser
getent group labguest
```

## Comprobaciones

```bash
id fredlab
getent group wheel
sudo passwd -S fredlab
```
El usuario debe existir y pertenecer a los grupos asignados. Las cuentas de prueba eliminadas no deben aparecer en getent.

## Seguridad y recuperación

No publicar hashes de /etc/shadow. Usar cuentas distintas para tareas normales y administrativas; otorgar wheel solo cuando sea necesario.

[Volver a la práctica](README.md)
