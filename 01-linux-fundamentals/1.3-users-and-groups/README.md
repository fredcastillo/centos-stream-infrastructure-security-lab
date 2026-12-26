# Laboratorio 1.3 — Gestión de usuarios y grupos

[Inicio](../../README.md) · [Módulo 01](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Administrar cuentas locales, grupos suplementarios y elevación controlada de privilegios en Linux.

## Entorno

CentOS Stream 10; cuenta administrativa; cuentas desechables de laboratorio.

## Implementación

La administración de usuarios se basa en UIDs, GIDs y credenciales. Se ensayan cuentas locales, grupos suplementarios y pertenencia controlada a wheel. Estas operaciones constituyen una base para delegar tareas y limitar el alcance de una cuenta.

### Secuencia de trabajo

1. Crear una cuenta de laboratorio y establecer la contraseña de manera interactiva.
2. Crear un grupo, asignar pertenencias y comprobar los grupos del usuario.
3. Bloquear o eliminar exclusivamente cuentas desechables una vez completada la práctica.

### Consideraciones técnicas

Una cuenta Linux tiene un grupo primario y puede pertenecer a grupos suplementarios. Añadir una cuenta a wheel amplía sus capacidades administrativas según sudoers; no debe hacerse para resolver una denegación genérica de acceso a archivos.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=TMFtIFPXNKs"><img src="https://i.ytimg.com/vi/TMFtIFPXNKs/hqdefault.jpg" alt="Video 1.3: Gestión de usuarios y grupos" width="420"></a></p>

[Ver laboratorio 1.3 en YouTube](https://www.youtube.com/watch?v=TMFtIFPXNKs)

## Validación

```bash
id fredlab
getent group wheel
sudo passwd -S fredlab
```
El usuario debe existir y pertenecer a los grupos asignados. Las cuentas de prueba eliminadas no deben aparecer en getent.

### Interpretación de la comprobación

Verificar las cuentas y las pertenencias después de abrir una sesión nueva. La asignación de grupos debe conservar los grupos suplementarios que ya necesita el usuario.

## Diagnóstico y resolución de problemas

Una sesión abierta puede conservar los grupos anteriores; cierra sesión y vuelve a autenticarte. Verifica la ortografía del nombre de usuario.

## Consideraciones de seguridad

No publicar hashes de /etc/shadow. Usar cuentas distintas para tareas normales y administrativas; otorgar wheel solo cuando sea necesario.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 1.2](../1.2-network-configuration/README.md) · [Siguiente: 1.4](../1.4-file-permissions/README.md)
