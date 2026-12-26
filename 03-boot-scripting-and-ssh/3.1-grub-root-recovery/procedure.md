# Procedimiento — Laboratorio 3.1

[Volver a la práctica](README.md) · [Módulo 03](../README.md)

**Entorno:** CentOS Stream 10; acceso físico o consola de la VM; autorización del propietario y snapshot.

## 1. Ajustar el tiempo de espera de GRUB
```bash
sudo cp -a /etc/default/grub /etc/default/grub.bak
sudoedit /etc/default/grub
```
Cambia el valor de GRUB_TIMEOUT a 20. Genera de nuevo la configuración en la ruta recomendada para la instalación de CentOS Stream.
```bash
sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```
Reinicia la VM de laboratorio y verifica que el menú se presente.

## 2. Recuperación administrativa en la VM
En la VM propia, desde el menú GRUB presiona e sobre la entrada de arranque y ubica la línea que comienza con linux. La práctica utiliza el arranque temporal con `rw init=/bin/bash` (sustituye el parámetro ro si está presente). Continúa con Ctrl+X. El cambio es temporal y no modifica el archivo permanente de GRUB.

Comprueba dónde está montada la raíz instalada. Si el shell ya utiliza la raíz real, puede ser necesario remontarla con escritura; restablece la contraseña administrativa y solicita el reetiquetado SELinux:

```bash
mount -o remount,rw /
passwd root
touch /.autorelabel
sync
exec /sbin/init
```

Si utilizas en cambio un entorno initramfs de rescate donde la raíz instalada está en /sysroot, utiliza el flujo de chroot solamente después de comprobarlo con findmnt:

```bash
mount -o remount,rw /sysroot
chroot /sysroot
passwd root
touch /.autorelabel
exit
exit
```

No mezcles las dos rutas. Permite que SELinux complete el reetiquetado y que el sistema realice el arranque normal; ante dudas, restaura el snapshot o consulta el procedimiento oficial de recuperación de la versión.

## 3. Comprobación posterior
Reinicia normalmente, inicia sesión con la cuenta recuperada y confirma el acceso administrativo.

## Comprobaciones

```bash
grep '^GRUB_TIMEOUT=' /etc/default/grub
whoami
sudo -v
getenforce
```
El menú conserva el tiempo de espera configurado; la autenticación administrativa funciona durante el arranque normal.

## Seguridad y recuperación

Recuperar exclusivamente equipos propios o expresamente autorizados; proteger el acceso a la consola y el arranque ante usuarios no autorizados.

[Volver a la práctica](README.md)
