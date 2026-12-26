# Laboratorio 7.1 — Compartición de archivos con NFS

[Inicio](../../README.md) · [Módulo 07](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Exportar un directorio de un servidor Linux, montarlo desde un cliente y configurar un montaje persistente con permisos controlados.

## Entorno

CentOS Stream 10 en dos VMs; servidor 192.168.56.10 y cliente 192.168.56.11 de ejemplo; UIDs/GIDs coherentes.

## Implementación

NFS expone un directorio del servidor Linux para que otro equipo Linux lo monte como parte de su propio árbol de archivos. Se configura una exportación limitada al cliente de laboratorio y una entrada persistente basada en la dirección del servidor y la ruta exportada.

### Secuencia de trabajo

1. Crear el directorio del servidor, configurar permisos y exportarlo a los clientes previstos.
2. Montar la exportación en el cliente y realizar una prueba de lectura/escritura con el usuario autorizado.
3. Preparar el montaje persistente y comprobar que el acceso puede recuperarse después de reiniciar.

### Consideraciones técnicas

Sin una capa de identidad adicional, los UIDs y GIDs coherentes son fundamentales para interpretar la propiedad. root_squash evita otorgar automáticamente privilegios de root remoto sobre el servidor.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [exports.example](exports.example)
- [fstab.example](fstab.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=znE-1I1zzU0"><img src="https://i.ytimg.com/vi/znE-1I1zzU0/hqdefault.jpg" alt="Video 7.1: Compartición de archivos con NFS" width="420"></a></p>

[Ver laboratorio 7.1 en YouTube](https://www.youtube.com/watch?v=znE-1I1zzU0)

## Validación

En servidor: `sudo exportfs -v`. En cliente:
```bash
findmnt /mnt/os3
df -h /mnt/os3
ls -l /mnt/os3
```
Valida la lectura y escritura con el usuario autorizado y que el montaje puede recuperarse al reiniciar.

### Interpretación de la comprobación

exportfs describe las exportaciones del servidor; findmnt indica si el cliente realmente tiene montado el recurso. Realizar operaciones con el usuario normal, no solo root.

## Diagnóstico y resolución de problemas

Si se deniega el acceso, comprueba cliente autorizado, UID/GID, exportfs y permisos del directorio. Para NFSv3 pueden ser necesarios mountd y rpc-bind adicionales.

## Consideraciones de seguridad

Mantener root_squash, exportar a clientes concretos y no usar permisos 777. NFS sin Kerberos debe permanecer en la red autorizada.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 7.2](../7.2-samba-file-server/README.md)
