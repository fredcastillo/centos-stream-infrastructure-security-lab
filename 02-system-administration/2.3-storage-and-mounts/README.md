# Laboratorio 2.3 — Particiones, sistemas de archivos y montajes

[Inicio](../../README.md) · [Módulo 02](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Crear una partición EXT4 sobre un disco virtual adicional, montar el sistema de archivos y comprobar el contenido desde diferentes puntos de montaje.

## Entorno

CentOS Stream 10; VMware con un disco virtual adicional vacío; snapshot previo.

## Implementación

El particionado delimita regiones del disco; EXT4 organiza los archivos dentro de una partición; el montaje vincula ese sistema de archivos con un directorio del árbol Linux. La práctica muestra que desmontar y montar el mismo volumen en otra ruta no elimina sus datos.

### Secuencia de trabajo

1. Identificar un disco virtual adicional vacío, diferenciándolo del disco de arranque.
2. Crear la partición EXT4, montarla y guardar un archivo de comprobación.
3. Desmontar, montar en otro directorio y verificar que el archivo sigue disponible; preparar persistencia por UUID.

### Consideraciones técnicas

El punto de montaje es una ruta, no el almacén físico. Cuando el volumen se desmonta, los archivos del volumen no desaparecen: dejan de estar visibles en esa ruta hasta que se vuelva a montar. Antes de modificar particiones o formatear, comprueba dos veces el dispositivo y conserva un snapshot.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=G1CG1tYIRMQ"><img src="https://i.ytimg.com/vi/G1CG1tYIRMQ/hqdefault.jpg" alt="Video 2.3: Particiones, sistemas de archivos y montajes" width="420"></a></p>

[Ver laboratorio 2.3 en YouTube](https://www.youtube.com/watch?v=G1CG1tYIRMQ)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=G1CG1tYIRMQ&amp;t=469s"><img src="../../assets/frames/2.3-469.jpg" alt="Desmontaje · 07:49" width="238"></a> | **[07:49 · Desmontaje](https://www.youtube.com/watch?v=G1CG1tYIRMQ&t=469s)**<br>Antes de desmontar, sal del directorio montado. Una terminal abierta dentro de él puede mantenerlo ocupado e impedir que se libere. |
| <a href="https://www.youtube.com/watch?v=G1CG1tYIRMQ&amp;t=519s"><img src="../../assets/frames/2.3-519.jpg" alt="El mismo archivo en otra ruta · 08:39" width="238"></a> | **[08:39 · El mismo archivo en otra ruta](https://www.youtube.com/watch?v=G1CG1tYIRMQ&t=519s)**<br>El archivo reaparece al montar la partición en otro directorio. Compara la columna SOURCE de findmnt en ambos puntos para identificar el dispositivo. |

## Validación

```bash
lsblk -f
findmnt /mnt/disco-lab-2
df -h /mnt/disco-lab-2
ls /mnt/disco-lab-2
```
El archivo permanece al cambiar el punto de montaje, porque pertenece al mismo sistema de archivos.

### Interpretación de la comprobación

La salida de lsblk identifica dispositivo, sistema de archivos y montaje. findmnt permite comprobar qué sistema de archivos está realmente asociado al punto de montaje.

## Diagnóstico y resolución de problemas

Si el dispositivo está ocupado, identifica los procesos con fuser -vm sobre el punto de montaje y desmonta de forma ordenada. No borres firmas o particiones como respuesta automática.

## Consideraciones de seguridad

Separar el disco del sistema de los discos de experimentación. Verificar dos veces el dispositivo y respaldar fstab antes de editarlo.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 2.2](../2.2-scheduled-tasks/README.md)
