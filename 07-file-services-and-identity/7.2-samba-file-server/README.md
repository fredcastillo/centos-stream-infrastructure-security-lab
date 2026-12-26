# Laboratorio 7.2 — Servidor de archivos Samba para Windows

[Inicio](../../README.md) · [Módulo 07](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Configurar un recurso SMB accesible desde Linux y Windows mediante usuarios autenticados y permisos de grupo.

## Entorno

CentOS Stream 10; cliente Windows; Samba; cuenta Samba local; red privada.

## Implementación

Samba implementa SMB para que Windows y Linux utilicen un recurso compartido. El laboratorio configura usuarios Samba autenticados y una carpeta con autorización basada en grupo, manteniendo permisos de sistema de archivos y control del acceso al servicio.

### Secuencia de trabajo

1. Crear una cuenta y grupo de prueba, habilitar la cuenta Samba y preparar el directorio.
2. Aplicar la configuración del recurso SMB y validar sintaxis y contextos.
3. Acceder desde un cliente Linux y desde el Explorador de Windows; comparar permisos de usuarios autorizados y no autorizados.

### Consideraciones técnicas

El acceso efectivo depende de la autenticación Samba, los parámetros del recurso y los permisos locales. Eliminar las comprobaciones o habilitar invitados para corregir un error de acceso rompe el objetivo del laboratorio.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [smb.conf.example](smb.conf.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=Kgr0Ea3t22U"><img src="https://i.ytimg.com/vi/Kgr0Ea3t22U/hqdefault.jpg" alt="Video 7.2: Servidor de archivos Samba para Windows" width="420"></a></p>

[Ver laboratorio 7.2 en YouTube](https://www.youtube.com/watch?v=Kgr0Ea3t22U)

## Validación

```bash
sudo testparm -s
sudo smbstatus
sudo journalctl -u smb --since today
```
El cliente autenticado puede ver el contenido y las operaciones permitidas; una cuenta ajena al grupo no debe tener acceso.

### Interpretación de la comprobación

Una conexión autenticada no garantiza autorización para escribir. Testparm verifica la configuración y smbstatus muestra sesiones; verificar también operaciones reales permitidas y rechazadas.

## Diagnóstico y resolución de problemas

Comprueba credenciales Samba, pertenencia al grupo, reglas de firewall y contextos SELinux. No habilites acceso invitado para resolver una denegación.

## Consideraciones de seguridad

No habilitar SMB1 ni guest ok para un recurso de escritura. Restringir el recurso a un grupo autorizado y evitar incluir claves en la línea de comandos.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 7.1](../7.1-nfs-file-sharing/README.md) · [Siguiente: 7.3](../7.3-samba-active-directory/README.md)
