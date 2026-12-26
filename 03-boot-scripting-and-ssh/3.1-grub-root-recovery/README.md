# Laboratorio 3.1 — GRUB y recuperación de acceso administrativo

[Inicio](../../README.md) · [Módulo 03](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Configurar el menú GRUB y comprender el procedimiento de recuperación administrativa desde la consola de una máquina virtual propia.

## Entorno

CentOS Stream 10; acceso físico o consola de la VM; autorización del propietario y snapshot.

## Implementación

GRUB permite seleccionar el arranque y ajustar su comportamiento. Se trabaja sobre una VM propia para comprender el menú de arranque y una ruta de recuperación administrativa autorizada, manteniendo la posibilidad de regresar al arranque normal.

### Secuencia de trabajo

1. Identificar la configuración GRUB y ajustar el tiempo de espera del menú.
2. Realizar el procedimiento de recuperación únicamente desde la consola autorizada de la VM.
3. Restablecer el inicio normal y verificar que el acceso administrativo y SELinux continúan operativos.

### Consideraciones técnicas

La administración remota y la recuperación por consola tienen límites de confianza diferentes. Proteger la consola del hipervisor y el arranque es tan importante como proteger las credenciales del usuario.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=2y46p-Z56ks"><img src="https://i.ytimg.com/vi/2y46p-Z56ks/hqdefault.jpg" alt="Video 3.1: GRUB y recuperación de acceso administrativo" width="420"></a></p>

[Ver laboratorio 3.1 en YouTube](https://www.youtube.com/watch?v=2y46p-Z56ks)

## Validación

```bash
grep '^GRUB_TIMEOUT=' /etc/default/grub
whoami
sudo -v
getenforce
```
El menú conserva el tiempo de espera configurado; la autenticación administrativa funciona durante el arranque normal.

### Interpretación de la comprobación

Después del reinicio, comprobar el parámetro GRUB_TIMEOUT y realizar una operación administrativa autorizada. Si el inicio normal falla, usar el snapshot o la recuperación oficial, evitando improvisar sobre el disco.

## Diagnóstico y resolución de problemas

Si el menú no refleja el cambio, comprueba la ruta de grub.cfg para el tipo de instalación y la configuración GRUB. Si no puedes entrar, utiliza el snapshot o los medios oficiales de rescate.

## Consideraciones de seguridad

Recuperar exclusivamente equipos propios o expresamente autorizados; proteger el acceso a la consola y el arranque ante usuarios no autorizados.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 3.2](../3.2-bash-scripting/README.md)
