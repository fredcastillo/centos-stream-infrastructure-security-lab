# Procedimiento — Laboratorio 3.3

[Volver a la práctica](README.md) · [Módulo 03](../README.md)

**Entorno:** Servidor CentOS Stream 10; cliente Windows con OpenSSH; conectividad en red privada y usuario no root.

## 1. Configurar el servidor Linux
```bash
sudo dnf install openssh-server
sudo systemctl enable --now sshd
sudo firewall-cmd --add-service=ssh
sudo systemctl status sshd
ip -br address
```

## 2. Conectar desde Windows
```powershell
Test-NetConnection 192.168.56.10 -Port 22
ssh fredlab@192.168.56.10
```
Verifica la huella de la clave de host por un canal independiente antes de aceptarla.

## 3. Crear la clave del cliente
```powershell
ssh-keygen -t ed25519
Get-Content "$env:USERPROFILE\.ssh\id_ed25519.pub"
```
Copia solamente la clave pública. En el servidor, como el usuario de acceso, crea el directorio y añade esa línea a authorized_keys conservando las claves existentes.
```bash
install -d -m 700 "$HOME/.ssh"
touch "$HOME/.ssh/authorized_keys"
chmod 600 "$HOME/.ssh/authorized_keys"
nano "$HOME/.ssh/authorized_keys"
restorecon -RF "$HOME/.ssh"
```
Mantén la sesión existente abierta. Desde otra ventana de PowerShell, limita la prueba a la clave recién registrada.

```powershell
ssh -o IdentitiesOnly=yes -o PreferredAuthentications=publickey -i "$env:USERPROFILE\.ssh\id_ed25519" fredlab@192.168.56.10
```

La frase de paso de la clave se solicita en el cliente. En el servidor, comprueba el usuario y el método de autenticación en el registro de la nueva conexión.

## Comprobaciones

```bash
systemctl is-active sshd
ss -lnt | grep ':22'
sudo journalctl -u sshd --since today
```
Verifica la conexión remota y el uso de la clave pública en la sesión. Protege la clave privada con una frase de paso.

## Seguridad y recuperación

No copiar id_ed25519 privado ni desactivar la verificación de host. Evitar root remoto y restringir SSH a la red de administración.

[Volver a la práctica](README.md)
