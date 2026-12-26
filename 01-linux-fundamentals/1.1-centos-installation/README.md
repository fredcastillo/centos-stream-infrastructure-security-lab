# Laboratorio 1.1 — Instalación de CentOS Stream

[Inicio](../../README.md) · [Módulo 01](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Preparar una máquina virtual CentOS Stream 10 desde la imagen de instalación y establecer una base operativa para los laboratorios posteriores.

## Entorno

VMware Workstation; ISO de CentOS Stream 10; VM con CPU, memoria y almacenamiento acordes con el entorno.

## Implementación

La instalación define el punto de partida de todo el laboratorio. Se parte de una ISO de CentOS Stream 10 conectada a una VM de VMware, se seleccionan el destino de almacenamiento y el perfil de software, y se establece una cuenta de administración. El resultado esperado es un servidor que arranque desde su propio disco virtual.

### Secuencia de trabajo

1. Preparar la VM con ISO oficial, disco y adaptador de red acordes al escenario.
2. Completar la selección de idioma, hora, software, almacenamiento y cuenta desde el instalador.
3. Retirar la ISO al finalizar, iniciar sesión y conservar un snapshot base.

### Consideraciones técnicas

El medio de arranque y el disco instalado son recursos distintos. Si el orden de arranque vuelve a priorizar la unidad óptica, reaparecerá el instalador. NAT y host-only son opciones de red con propósitos diferentes; la elección debe coincidir con las pruebas posteriores.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=JYUplDIcMLM"><img src="https://i.ytimg.com/vi/JYUplDIcMLM/hqdefault.jpg" alt="Video 1.1: Instalación de CentOS Stream" width="420"></a></p>

[Ver laboratorio 1.1 en YouTube](https://www.youtube.com/watch?v=JYUplDIcMLM)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=JYUplDIcMLM&amp;t=105s"><img src="../../assets/frames/1.1-105.jpg" alt="Disco virtual · 01:45" width="238"></a> | **[01:45 · Disco virtual](https://www.youtube.com/watch?v=JYUplDIcMLM&t=105s)**<br>En VMware se reservan 20 GB para esta VM. En el instalador, compara la capacidad con la del disco que elegiste antes de confirmar la escritura. |
| <a href="https://www.youtube.com/watch?v=JYUplDIcMLM&amp;t=360s"><img src="../../assets/frames/1.1-360.jpg" alt="Primer arranque · 06:00" width="238"></a> | **[06:00 · Primer arranque](https://www.youtube.com/watch?v=JYUplDIcMLM&t=360s)**<br>El escritorio de CentOS aparece tras la instalación. Comprueba la versión en /etc/os-release y usa lsblk para identificar el disco que contiene la raíz. |

## Validación

```bash
cat /etc/os-release
lsblk
ip -br address
```

- El sistema inicia desde su disco virtual, sin volver al instalador.
- El usuario puede iniciar sesión y acceder al entorno seleccionado.
- La VM dispone de una interfaz de red utilizable.

### Interpretación de la comprobación

En el primer arranque, verificar la información de la distribución y la detección de almacenamiento y red. La instalación se considera utilizable cuando la VM inicia sin el medio de instalación y puede administrarse con la cuenta definida.

## Diagnóstico y resolución de problemas

Si vuelve a aparecer el instalador, revisa el orden de arranque y desconecta la ISO. Si no hay conectividad, comprueba el adaptador virtual.

## Consideraciones de seguridad

Usar una imagen de origen oficial; no reutilizar credenciales personales y mantener el adaptador de red dentro del entorno autorizado.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 1.2](../1.2-network-configuration/README.md)
