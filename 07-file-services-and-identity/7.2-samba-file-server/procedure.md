# Procedimiento — Laboratorio 7.2

[Volver a la práctica](README.md) · [Módulo 07](../README.md)

**Entorno:** CentOS Stream 10; cliente Windows; Samba; cuenta Samba local; red privada.

## 1. Instalar y crear recurso
```bash
sudo dnf install samba samba-client cifs-utils policycoreutils-python-utils
sudo groupadd sambalab
sudo useradd -m -G sambalab smbuser
sudo smbpasswd -a smbuser
sudo smbpasswd -e smbuser
sudo mkdir -p /srv/samba/compartido
sudo chown root:sambalab /srv/samba/compartido
sudo chmod 2770 /srv/samba/compartido
sudo -u smbuser touch /srv/samba/compartido/adrian{1..100}.txt
```

## 2. Configurar el recurso compartido
Guarda una copia de /etc/samba/smb.conf y agrega la sección compartido de smb.conf.example. Mantén las opciones globales existentes.
```bash
sudo semanage fcontext -a -t samba_share_t '/srv/samba/compartido(/.*)?'
sudo restorecon -RF /srv/samba/compartido
sudo testparm
sudo systemctl enable --now smb
sudo systemctl restart smb
sudo firewall-cmd --add-service=samba
```

## 3. Acceso desde clientes
En Windows abre `\\192.168.56.10\compartido` y autentícate con smbuser. En Linux, utiliza smbclient para listar o montar:
```bash
smbclient -L //192.168.56.10 -U smbuser
sudo mkdir -p /mnt/samba-lab
sudo mount -t cifs //192.168.56.10/compartido /mnt/samba-lab -o username=smbuser,vers=3.0
ls /mnt/samba-lab
```

## Comprobaciones

```bash
sudo testparm -s
sudo smbstatus
sudo journalctl -u smb --since today
```
El cliente autenticado puede ver el contenido y las operaciones permitidas; una cuenta ajena al grupo no debe tener acceso.

## Seguridad y recuperación

No habilitar SMB1 ni guest ok para un recurso de escritura. Restringir el recurso a un grupo autorizado y evitar incluir claves en la línea de comandos.

[Volver a la práctica](README.md)
