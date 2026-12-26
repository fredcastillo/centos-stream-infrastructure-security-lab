# Laboratorio 2.1 — Gestión de repositorios y herramientas

[Inicio](../../README.md) · [Módulo 02](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Administrar paquetes RPM con DNF y explorar herramientas de monitorización de recursos como Bashtop.

## Entorno

CentOS Stream 10; repositorios oficiales accesibles; conexión de red y permisos administrativos.

## Implementación

Dnf utiliza repositorios configurados para resolver dependencias, gestionar paquetes RPM y conservar un historial de transacciones. La práctica incluye mantenimiento del sistema y exploración de Bashtop como herramienta de observación de recursos.

### Secuencia de trabajo

1. Inspeccionar repositorios, consultar metadatos y revisar actualizaciones.
2. Localizar la herramienta de monitorización y preparar su instalación desde una fuente autorizada.
3. Comprobar los paquetes instalados y revisar caché e historial antes de limpiar dependencias.

### Consideraciones técnicas

El gestor de paquetes y el monitor de recursos resuelven problemas distintos. DNF determina el software disponible y su instalación; Bashtop ayuda a observar el consumo de recursos de un sistema que ya funciona.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=jIHw3fc81pI"><img src="https://i.ytimg.com/vi/jIHw3fc81pI/hqdefault.jpg" alt="Video 2.1: Gestión de repositorios y herramientas" width="420"></a></p>

[Ver laboratorio 2.1 en YouTube](https://www.youtube.com/watch?v=jIHw3fc81pI)

## Validación

```bash
dnf repolist
dnf list --installed
dnf history info last
```
Comprueba que los repositorios esperados estén activos y que las operaciones de paquetes hayan finalizado sin errores.

### Interpretación de la comprobación

Consultar el historial después de cada operación permite conocer qué paquetes cambiaron. La presencia de un archivo descargado no demuestra que el programa esté instalado ni ejecutándose.

## Diagnóstico y resolución de problemas

Si la búsqueda no devuelve resultados, comprueba los repositorios habilitados, conectividad y metadatos. No confundas la descarga del código con una instalación efectiva.

## Consideraciones de seguridad

Mantener firmas GPG habilitadas y validar la procedencia de repositorios externos. No ejecutar scripts descargados sin revisarlos.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 2.2](../2.2-scheduled-tasks/README.md)
