# Procedimiento — Laboratorio 2.3

[Volver a la práctica](README.md) · [Módulo 02](../README.md)

**Entorno:** CentOS Stream 10; VMware con un disco virtual adicional vacío; snapshot previo.

## 1. Identificar el disco virtual adicional
```bash
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
sudo fdisk -l
```
> [!CAUTION]
> Los comandos de particionado y formato eliminan datos. El ejemplo usa /dev/sdb y /dev/sdb1 únicamente si confirmaste que son el disco vacío y su partición. Nunca uses el disco del sistema.

## 2. Crear una partición y formatearla
```bash
sudo fdisk /dev/sdb
```
Dentro de fdisk, usa m para ayuda, n para crear la partición, p para revisar y w para guardar tras confirmar el dispositivo.
```bash
lsblk -f
sudo mkfs.ext4 /dev/sdb1
```

## 3. Montar y verificar
```bash
sudo mkdir -p /mnt/disco-lab
sudo mount /dev/sdb1 /mnt/disco-lab
sudo touch '/mnt/disco-lab/Adrian-Alcantara.txt'
ls -l /mnt/disco-lab
findmnt /mnt/disco-lab
sudo umount /mnt/disco-lab
sudo mkdir -p /mnt/disco-lab-2
sudo mount /dev/sdb1 /mnt/disco-lab-2
ls -l /mnt/disco-lab-2
```

## 4. Ampliación: montaje persistente
Obtén el UUID con `sudo blkid /dev/sdb1`; respalda /etc/fstab y registra una entrada UUID para /mnt/disco-lab-2. Prueba `sudo mount -a` y verifica antes de reiniciar. El formato de ejemplo es `UUID=<UUID> /mnt/disco-lab-2 ext4 defaults,nofail 0 2`.

## Comprobaciones

```bash
lsblk -f
findmnt /mnt/disco-lab-2
df -h /mnt/disco-lab-2
ls /mnt/disco-lab-2
```
El archivo permanece al cambiar el punto de montaje, porque pertenece al mismo sistema de archivos.

## Seguridad y recuperación

Separar el disco del sistema de los discos de experimentación. Verificar dos veces el dispositivo y respaldar fstab antes de editarlo.

[Volver a la práctica](README.md)
