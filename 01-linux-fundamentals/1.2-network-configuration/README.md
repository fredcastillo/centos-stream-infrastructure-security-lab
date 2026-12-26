# Laboratorio 1.2 — Configuración de parámetros de red

[Inicio](../../README.md) · [Módulo 01](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Configurar una dirección IPv4 estática y restablecer DHCP mediante NetworkManager, interpretando los parámetros de red y validando la conectividad.

## Entorno

CentOS Stream 10; NetworkManager; consola de la VM; dirección, máscara, gateway y DNS del segmento de laboratorio.

## Implementación

NetworkManager administra conexiones mediante perfiles, que pueden aplicar una dirección IPv4 manual o recibirla por DHCP. La práctica compara ambos métodos y permite comprender la diferencia entre dirección de interfaz, prefijo de red, ruta predeterminada y resolución DNS.

### Secuencia de trabajo

1. Identificar dispositivo y nombre del perfil mediante nmcli.
2. Configurar IPv4 manual con los valores del segmento de prueba y activar el perfil desde la consola.
3. Comprobar rutas y conectividad; restablecer DHCP y repetir la verificación.

### Consideraciones técnicas

La configuración se guarda en el perfil, no necesariamente en el nombre de la interfaz. Por eso hay que consultar el perfil activo antes de editarlo; una IP asignada por DHCP también puede cambiar después de una nueva concesión.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=0ebPrzK7szc"><img src="https://i.ytimg.com/vi/0ebPrzK7szc/hqdefault.jpg" alt="Video 1.2: Configuración de parámetros de red" width="420"></a></p>

[Ver laboratorio 1.2 en YouTube](https://www.youtube.com/watch?v=0ebPrzK7szc)

## Validación

```bash
ip -br address
ip route
nmcli device show
ping -c 3 192.168.56.1
```
La dirección y la ruta deben corresponder al modo elegido. El ping presupone que la puerta de enlace indicada es accesible.

### Interpretación de la comprobación

Una dirección válida no garantiza acceso al gateway ni resolución de nombres. Las pruebas deben comprobar esas capas por separado; los cambios de red se hacen desde consola para conservar una vía de recuperación.

## Diagnóstico y resolución de problemas

Si no existe el perfil indicado, vuelve a ejecutar nmcli connection show. Comprueba que no haya duplicidad de IP ni máscara incorrecta; en una red aislada sin gateway, omite ese parámetro.

## Consideraciones de seguridad

Realizar cambios desde la consola local, no desde una única sesión SSH. No configurar direcciones de redes ajenas.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 1.1](../1.1-centos-installation/README.md) · [Siguiente: 1.3](../1.3-users-and-groups/README.md)
