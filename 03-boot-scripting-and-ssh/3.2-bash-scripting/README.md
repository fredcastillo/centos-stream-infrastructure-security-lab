# Laboratorio 3.2 — Bash scripting

[Inicio](../../README.md) · [Módulo 03](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Automatizar la creación de copias comprimidas del directorio personal y la generación de reportes de red mediante scripts Bash.

## Entorno

CentOS Stream 10; Bash, tar e iproute; almacenamiento suficiente en un directorio distinto de la fuente.

## Implementación

Bash permite transformar operaciones repetidas en herramientas reutilizables. Dos scripts del laboratorio generan una copia comprimida de un directorio y un reporte de red con interfaces y rutas, produciendo resultados que pueden inspeccionarse sin depender de la salida de consola original.

### Secuencia de trabajo

1. Revisar los scripts incluidos y comprobar su sintaxis antes de ejecutarlos.
2. Ejecutar una copia de prueba con origen y destino separados; inspeccionar el archivo tar.
3. Generar el informe de red y revisar sus datos en el directorio indicado.

### Consideraciones técnicas

La copia se escribe en un destino distinto al origen para evitar incluirse recursivamente en sí misma. El reporte registra el estado observado del sistema, por lo que conviene tratarlo como información interna cuando contenga direcciones o nombres de equipos.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [backup-home.sh](backup-home.sh)
- [network-report.sh](network-report.sh)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=CIDBnGpM9KI"><img src="https://i.ytimg.com/vi/CIDBnGpM9KI/hqdefault.jpg" alt="Video 3.2: Bash scripting" width="420"></a></p>

[Ver laboratorio 3.2 en YouTube](https://www.youtube.com/watch?v=CIDBnGpM9KI)

## Validación

```bash
ls -lh /var/tmp/backup-*.tar.gz
ls -l "$HOME"/network-reports/
```
Confirma que el archivo comprimido puede listarse con tar -tzf y que el reporte contiene interfaces y rutas.

### Interpretación de la comprobación

Un respaldo es útil si su contenido puede leerse y, posteriormente, restaurarse; un reporte de red es más útil si registra los datos necesarios para comparar estados. Verificar código de salida, permisos y artefactos.

## Diagnóstico y resolución de problemas

Si el respaldo falla, comprueba el espacio disponible y los permisos de origen y destino. Usa rutas con comillas si contienen espacios.

## Consideraciones de seguridad

No incluir datos sensibles en reportes publicados; proteger los respaldos y almacenarlos fuera de la carpeta que se respalda.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 3.1](../3.1-grub-root-recovery/README.md) · [Siguiente: 3.3](../3.3-openssh/README.md)
