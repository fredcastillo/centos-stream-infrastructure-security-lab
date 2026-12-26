# Procedimiento — Laboratorio 7.1

[Volver a la práctica](README.md) · [Módulo 07](../README.md)

**Entorno:** CentOS Stream 10 en dos VMs; servidor 192.168.56.10 y cliente 192.168.56.11 de ejemplo; UIDs/GIDs coherentes.

## 1. Preparar el servidor NFS
```bash
sudo dnf install nfs-utils
sudo mkdir -p /srv/nfs/os3
sudo groupadd nfs-lab
sudo chown root:nfs-lab /srv/nfs/os3
sudo chmod 2770 /srv/nfs/os3
sudoedit /etc/exports
```
Integra la línea de exports.example, con la IP de cliente real. Asigna el mismo GID al grupo en ambos nodos y agrega al usuario autorizado en cada uno. Desde el servidor crea archivos de demostración bajo ese grupo. Por ejemplo, como usuario con permisos administrativos:
```bash
sudo touch /srv/nfs/os3/adrian{001..100}.txt
sudo chgrp nfs-lab /srv/nfs/os3/adrian*.txt
sudo chmod 660 /srv/nfs/os3/adrian*.txt
```
```bash
sudo systemctl enable --now nfs-server
sudo exportfs -rav
sudo firewall-cmd --add-service=nfs
```

## 2. Montar en el cliente
```bash
sudo dnf install nfs-utils
sudo mkdir -p /mnt/os3
sudo mount -t nfs -o vers=4 192.168.56.10:/srv/nfs/os3 /mnt/os3
findmnt /mnt/os3
ls /mnt/os3
```

## 3. Persistencia
Respalda /etc/fstab y agrega la entrada de fstab.example. Primero desmonta el montaje manual, prueba mount -a y verifica antes de reiniciar.
```bash
sudo cp -a /etc/fstab /etc/fstab.bak
sudoedit /etc/fstab
sudo umount /mnt/os3
sudo mount -a
findmnt /mnt/os3
```

## Comprobaciones

En servidor: `sudo exportfs -v`. En cliente:
```bash
findmnt /mnt/os3
df -h /mnt/os3
ls -l /mnt/os3
```
Valida la lectura y escritura con el usuario autorizado y que el montaje puede recuperarse al reiniciar.

## Seguridad y recuperación

Mantener root_squash, exportar a clientes concretos y no usar permisos 777. NFS sin Kerberos debe permanecer en la red autorizada.

[Volver a la práctica](README.md)
