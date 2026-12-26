# Procedimiento — Laboratorio 2.2

[Volver a la práctica](README.md) · [Módulo 02](../README.md)

**Entorno:** CentOS Stream 10; cronie y at; VM desechable para las tareas de reinicio.

## 1. Activar los servicios de planificación
```bash
sudo dnf install cronie at
sudo systemctl enable --now crond atd
systemctl status crond atd
```

## 2. Programar mantenimiento periódico
Abre el crontab administrativo con `sudo crontab -e` y añade las entradas siguientes solo cuando la ventana de mantenimiento haya sido aprobada.
```cron
0 23 * * * /usr/bin/dnf upgrade -y
0 3 * * 0 /usr/sbin/shutdown -r now
```
La primera tarea se ejecuta a las 23:00; la segunda, los domingos a las 03:00. Para un ensayo sin cambios, sustituye las órdenes por salida de fecha hacia un archivo de prueba.

## 3. Programar una tarea única
```bash
mkdir -p "$HOME/lab-tmp"
touch "$HOME/lab-tmp/prueba.txt"
at now + 1 minute
```
En el prompt de at escribe `rm -f "$HOME/lab-tmp/prueba.txt"` y termina con Ctrl+D. Evita limpiar /tmp global.
```bash
atq
sudo crontab -l
```
Utiliza `atrm ID` para cancelar una tarea pendiente, o elimina la línea correspondiente del crontab.

## Comprobaciones

```bash
systemctl is-active crond atd
sudo crontab -l
atq
journalctl -u crond --since today
```
Verifica el estado de los servicios, las entradas programadas y la ejecución de la tarea en el directorio de prueba.

## Seguridad y recuperación

Las actualizaciones y reinicios deben quedar sujetos a ventanas de mantenimiento. No programar borrados globales ni instrucciones de producción durante la práctica.

[Volver a la práctica](README.md)
