# Laboratorio 5.1 — Sincronización de carpetas con Rsync

[Inicio](../../README.md) · [Módulo 05](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Sincronizar archivos entre dos servidores Linux mediante SSH y automatizar la réplica con una tarea cron.

## Entorno

Dos VMs CentOS Stream 10; rsync y OpenSSH; usuario labuser en ambos nodos; nodo 2 de ejemplo 192.168.56.11.

## Implementación

Rsync compara un conjunto de archivos y sincroniza cambios hacia un destino. La práctica utiliza SSH entre dos máquinas Linux y una tarea cron para repetir el traslado de archivos de prueba, separando la copia de datos de los mecanismos de clúster.

### Secuencia de trabajo

1. Preparar una carpeta de origen, una ubicación de destino y acceso SSH autorizado.
2. Realizar una simulación dry-run, revisar diferencias y ejecutar una transferencia controlada.
3. Configurar el script y la planificación periódica; modificar un archivo de prueba y comprobar su réplica.

### Consideraciones técnicas

La barra final en el origen cambia el significado de la copia: se sincroniza su contenido en lugar de insertar el directorio como otra carpeta. Una sincronización no es un respaldo histórico: cambios o borrados pueden propagarse según las opciones empleadas.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [sync.sh](sync.sh)
- [crontab.example](crontab.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=sgvCONPIHuE"><img src="https://i.ytimg.com/vi/sgvCONPIHuE/hqdefault.jpg" alt="Video 5.1: Sincronización de carpetas con Rsync" width="420"></a></p>

[Ver laboratorio 5.1 en YouTube](https://www.youtube.com/watch?v=sgvCONPIHuE)

## Validación

```bash
ssh labuser@192.168.56.11 'ls -l "$HOME/sync_folder_backup" | head'
rsync -avzn "$HOME/sync_folder/" labuser@192.168.56.11:sync_folder_backup/
```
Comprueba que los archivos de prueba aparecen en el nodo de destino y que no queden transferencias imprevistas.

### Interpretación de la comprobación

Comprobar origen y destino, y volver a simular para identificar diferencias pendientes. El objetivo no es solo que rsync finalice, sino que los archivos esperados aparezcan en la ubicación correcta.

## Diagnóstico y resolución de problemas

Si cron no puede autenticar, comprueba el usuario, entorno y acceso a la clave en la sesión programada. Revisa la diferencia entre ruta absoluta y relativa.

## Consideraciones de seguridad

Prueba con --dry-run, no habilites --delete sin una política de recuperación y usa claves SSH protegidas.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 5.2](../5.2-pacemaker-cluster/README.md)
