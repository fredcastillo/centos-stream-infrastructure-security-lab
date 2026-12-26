# Laboratorio 2.2 — Administración de tareas programadas

[Inicio](../../README.md) · [Módulo 02](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Programar tareas recurrentes mediante cron y ejecuciones únicas mediante at, incluyendo mantenimiento y reinicios de laboratorio.

## Entorno

CentOS Stream 10; cronie y at; VM desechable para las tareas de reinicio.

## Implementación

Cron permite ejecutar una orden de manera recurrente; at permite programar una única ejecución. En el laboratorio se utilizan ambos mecanismos para practicar mantenimiento y ejecución diferida de comandos sobre una VM controlada.

### Secuencia de trabajo

1. Instalar y activar crond y atd.
2. Definir una tarea periódica en el crontab apropiado y una tarea única con at.
3. Consultar la cola, revisar el registro y comprobar el resultado de la acción programada.

### Consideraciones técnicas

Una tarea programada puede heredar un PATH y entorno distintos de los de la sesión interactiva. Conviene utilizar rutas absolutas y ejecutar con la cuenta que realmente tiene permiso sobre los archivos y servicios necesarios.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=Q73SuMYCaJI"><img src="https://i.ytimg.com/vi/Q73SuMYCaJI/hqdefault.jpg" alt="Video 2.2: Administración de tareas programadas" width="420"></a></p>

[Ver laboratorio 2.2 en YouTube](https://www.youtube.com/watch?v=Q73SuMYCaJI)

## Validación

```bash
systemctl is-active crond atd
sudo crontab -l
atq
journalctl -u crond --since today
```
Verifica el estado de los servicios, las entradas programadas y la ejecución de la tarea en el directorio de prueba.

### Interpretación de la comprobación

El crontab y atq muestran la planificación, no necesariamente la ejecución exitosa. La evidencia funcional es el resultado de la orden y sus registros; para reinicios o cambios sensibles se requiere una ventana de mantenimiento.

## Diagnóstico y resolución de problemas

Si cron no ejecuta una orden, usa rutas absolutas, confirma la zona horaria y revisa el registro del servicio.

## Consideraciones de seguridad

Las actualizaciones y reinicios deben quedar sujetos a ventanas de mantenimiento. No programar borrados globales ni instrucciones de producción durante la práctica.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 2.1](../2.1-packages-and-repositories/README.md) · [Siguiente: 2.3](../2.3-storage-and-mounts/README.md)
