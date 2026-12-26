# Laboratorio 9.5 — Automatización reproducible con playbooks

[Inicio](../../README.md) · [Módulo 09](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Definir tareas declarativas de Ansible para instalar Notepad++ en Windows y desplegar NGINX en Linux, observando el comportamiento idempotente.

## Entorno

Inventario de 9.3; ansible-core; colecciones de Windows y Chocolatey; hosts autorizados con acceso a repositorios.

## Implementación

Los playbooks representan un conjunto de tareas estructuradas en YAML y aplicadas a grupos de inventario. La práctica incluye instalación de Notepad++ en Windows y despliegue de NGINX en Linux; los módulos declarativos permiten razonar sobre el estado deseado.

### Secuencia de trabajo

1. Revisar playbooks y colecciones requeridas, verificando sus hosts y tareas.
2. Ejecutar las tareas contra los grupos autorizados y comprobar el estado de los servicios o paquetes.
3. Repetir el playbook y comparar ok, changed y failed, identificando tareas que ya estaban satisfechas.

### Consideraciones técnicas

Separar inventario, playbooks, colecciones y secretos facilita reutilización y revisión. La sintaxis válida no demuestra que el host remoto sea accesible ni que una instalación haya terminado; es necesaria la validación funcional del resultado.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [install-nginx.yml](install-nginx.yml)
- [install-notepad.yml](install-notepad.yml)
- [requirements.yml](requirements.yml)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ"><img src="https://i.ytimg.com/vi/qp6a0JnkQcQ/hqdefault.jpg" alt="Video 9.5: Automatización reproducible con playbooks" width="420"></a></p>

[Ver laboratorio 9.5 en YouTube](https://www.youtube.com/watch?v=qp6a0JnkQcQ)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=407s"><img src="../../assets/frames/9.5-407.jpg" alt="De la tarea al servicio · 06:47" width="238"></a> | **[06:47 · De la tarea al servicio](https://www.youtube.com/watch?v=qp6a0JnkQcQ&t=407s)**<br>Tras ejecutar el playbook, identifica la dirección del nodo Linux administrado. Comprueba el estado de NGINX en ese equipo antes de probarlo con el navegador. |
| <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=425s"><img src="../../assets/frames/9.5-425.jpg" alt="Página de bienvenida de NGINX · 07:05" width="238"></a> | **[07:05 · Página de bienvenida de NGINX](https://www.youtube.com/watch?v=qp6a0JnkQcQ&t=425s)**<br>La respuesta HTTP muestra la página predeterminada. Para evaluar la idempotencia, repite el playbook sin alterar el nodo y comprueba si el contador changed queda en cero. |

## Validación

```bash
ansible linux -i ../9.3-ansible-linux-windows/inventory.yml -m ansible.builtin.command -a "systemctl is-active nginx"
```
Valida que NGINX está activo; en Windows comprueba la aplicación instalada mediante el sistema de paquetes y el propio equipo. Revisa los resultados de Ansible sin afirmar éxito hasta observarlos.

### Interpretación de la comprobación

La idempotencia se observa cuando una ejecución posterior no necesita cambiar un recurso que ya cumple el estado solicitado. No todas las tareas ni módulos garantizan ese comportamiento.

## Diagnóstico y resolución de problemas

Si falta un módulo, instala la colección correspondiente. Revisa el grupo, disponibilidad de repositorios, permisos sudo y estado de conectividad.

## Consideraciones de seguridad

Mantener playbooks e inventarios separados, revisar cambios antes de ejecutarlos y no incluir credenciales en YAML.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 9.4](../9.4-ansible-ad-hoc/README.md)
