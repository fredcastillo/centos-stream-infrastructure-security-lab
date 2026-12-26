<p align="center"><img src="../assets/banners/module-02.png" alt="Administración del sistema" width="100%"></p>

# Módulo 02 — Administración del sistema

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkeH-Nl3_8SbffqiOYtrqfEC)

## Alcance

Una vez disponible el sistema operativo, la administración cotidiana requiere controlar qué software se instala, cuándo se ejecutan las tareas y cómo se asigna el almacenamiento. Los tres laboratorios recorren esos aspectos mediante herramientas nativas del ecosistema RPM, planificación de trabajos y sistemas de archivos EXT4.

El objetivo es pasar de ejecutar órdenes puntuales a mantener operaciones repetibles y observables. La gestión de repositorios permite conocer la procedencia de los paquetes; la planificación separa la acción de su momento de ejecución; y el montaje distingue el dispositivo físico o virtual del lugar en que sus datos aparecen en el árbol de Linux.

**Tecnologías:** DNF · Cron · at · EXT4

**Competencia:** Automatizar operaciones recurrentes y administrar el almacenamiento de forma controlada.

## Arquitectura y entorno

![Operación Linux: paquetes DNF, trabajos cron y at, disco EXT4](../assets/diagrams/system-operations.png)

*Relación entre gestión de software, ejecución programada y persistencia del almacenamiento.*

| Componente | Función |
|---|---|
| **Software** | Repositorios DNF, paquetes RPM y herramienta de monitorización Bashtop. |
| **Planificación** | crond, atd, crontab y cola at; tareas periódicas frente a únicas. |
| **Almacenamiento** | Disco virtual adicional, tabla de particiones, EXT4, directorio de montaje y UUID. |

Los paquetes proporcionan las herramientas y servicios que luego se programan. El disco de prueba permite observar el efecto de una tarea o un archivo persistente sin tocar el volumen del sistema. Las operaciones de mantenimiento se ensayan en ventanas controladas y con un snapshot previo.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[2.1 · Gestión de repositorios y herramientas](2.1-packages-and-repositories/README.md)** | Administrar paquetes RPM con DNF y explorar herramientas de monitorización de recursos como Bashtop. |
| **[2.2 · Administración de tareas programadas](2.2-scheduled-tasks/README.md)** | Programar tareas recurrentes mediante cron y ejecuciones únicas mediante at, incluyendo mantenimiento y reinicios de laboratorio. |
| **[2.3 · Particiones, sistemas de archivos y montajes](2.3-storage-and-mounts/README.md)** | Crear una partición EXT4 sobre un disco virtual adicional, montar el sistema de archivos y comprobar el contenido desde diferentes puntos de montaje. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 2.1 · Gestión de repositorios y herramientas

Dnf utiliza repositorios configurados para resolver dependencias, gestionar paquetes RPM y conservar un historial de transacciones. La práctica incluye mantenimiento del sistema y exploración de Bashtop como herramienta de observación de recursos.

**Flujo de implementación:**

1. Inspeccionar repositorios, consultar metadatos y revisar actualizaciones.
2. Localizar la herramienta de monitorización y preparar su instalación desde una fuente autorizada.
3. Comprobar los paquetes instalados y revisar caché e historial antes de limpiar dependencias.

**Qué se verifica:** Consultar el historial después de cada operación permite conocer qué paquetes cambiaron. La presencia de un archivo descargado no demuestra que el programa esté instalado ni ejecutándose.

```bash
dnf repolist
dnf history info last
```

[Documentación de la práctica](2.1-packages-and-repositories/README.md) · [Procedimiento y comandos](2.1-packages-and-repositories/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=jIHw3fc81pI"><img src="https://i.ytimg.com/vi/jIHw3fc81pI/hqdefault.jpg" alt="Demostración 2.1: Gestión de repositorios y herramientas" width="320"></a>
</p>

[Ver demostración de 2.1 en YouTube](https://www.youtube.com/watch?v=jIHw3fc81pI)

### 2.2 · Administración de tareas programadas

Cron permite ejecutar una orden de manera recurrente; at permite programar una única ejecución. En el laboratorio se utilizan ambos mecanismos para practicar mantenimiento y ejecución diferida de comandos sobre una VM controlada.

**Flujo de implementación:**

1. Instalar y activar crond y atd.
2. Definir una tarea periódica en el crontab apropiado y una tarea única con at.
3. Consultar la cola, revisar el registro y comprobar el resultado de la acción programada.

**Qué se verifica:** El crontab y atq muestran la planificación, no necesariamente la ejecución exitosa. La evidencia funcional es el resultado de la orden y sus registros; para reinicios o cambios sensibles se requiere una ventana de mantenimiento.

```bash
systemctl is-active crond atd
sudo crontab -l
atq
```

[Documentación de la práctica](2.2-scheduled-tasks/README.md) · [Procedimiento y comandos](2.2-scheduled-tasks/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=Q73SuMYCaJI"><img src="https://i.ytimg.com/vi/Q73SuMYCaJI/hqdefault.jpg" alt="Demostración 2.2: Administración de tareas programadas" width="320"></a>
</p>

[Ver demostración de 2.2 en YouTube](https://www.youtube.com/watch?v=Q73SuMYCaJI)

### 2.3 · Particiones, sistemas de archivos y montajes

El particionado delimita regiones del disco; EXT4 organiza los archivos dentro de una partición; el montaje vincula ese sistema de archivos con un directorio del árbol Linux. La práctica muestra que desmontar y montar el mismo volumen en otra ruta no elimina sus datos.

**Flujo de implementación:**

1. Identificar un disco virtual adicional vacío, diferenciándolo del disco de arranque.
2. Crear la partición EXT4, montarla y guardar un archivo de comprobación.
3. Desmontar, montar en otro directorio y verificar que el archivo sigue disponible; preparar persistencia por UUID.

**Qué se verifica:** La salida de lsblk identifica dispositivo, sistema de archivos y montaje. findmnt permite comprobar qué sistema de archivos está realmente asociado al punto de montaje.

```bash
lsblk -f
findmnt /mnt/disco-lab-2
df -h /mnt/disco-lab-2
```

[Documentación de la práctica](2.3-storage-and-mounts/README.md) · [Procedimiento y comandos](2.3-storage-and-mounts/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=G1CG1tYIRMQ&amp;t=469s"><img src="../assets/frames/2.3-469.jpg" alt="Desmontaje · 07:49" width="238"></a> | **[07:49 · Desmontaje](https://www.youtube.com/watch?v=G1CG1tYIRMQ&t=469s)**<br>Antes de desmontar, sal del directorio montado. Una terminal abierta dentro de él puede mantenerlo ocupado e impedir que se libere. |
| <a href="https://www.youtube.com/watch?v=G1CG1tYIRMQ&amp;t=519s"><img src="../assets/frames/2.3-519.jpg" alt="El mismo archivo en otra ruta · 08:39" width="238"></a> | **[08:39 · El mismo archivo en otra ruta](https://www.youtube.com/watch?v=G1CG1tYIRMQ&t=519s)**<br>El archivo reaparece al montar la partición en otro directorio. Compara la columna SOURCE de findmnt en ambos puntos para identificar el dispositivo. |

[Ver demostración de 2.3 en YouTube](https://www.youtube.com/watch?v=G1CG1tYIRMQ)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Paquetes** | Consultar repositorios e historial de transacciones DNF. |
| **Tareas** | Verificar los servicios, el calendario y el resultado efectivo del comando. |
| **Almacenamiento** | Identificar el disco, comprobar el montaje y demostrar que los datos permanecen después de remontar. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Paquetes no encontrados** | Revisar repositorios habilitados, metadatos y disponibilidad, no desactivar firmas. |
| **Tarea que no se ejecuta** | Revisar usuario, zona horaria, PATH y registro; usar rutas explícitas. |
| **Montaje fallido** | Confirmar dispositivo y UUID. Evitar formatear otra vez para corregir un error de montaje. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../01-linux-fundamentals/README.md) · [Siguiente módulo](../03-boot-scripting-and-ssh/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
