# Laboratorio 9.4 — Comandos ad-hoc con Ansible

[Inicio](../../README.md) · [Módulo 09](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Ejecutar acciones puntuales sobre grupos del inventario, incluida la copia de archivos en Windows y un reinicio controlado de un nodo Linux.

## Entorno

Inventario operativo de 9.3; ansible.windows instalado; usuario autorizado sobre los hosts.

## Implementación

Los comandos ad-hoc son apropiados para tareas puntuales repetidas sobre un grupo de equipos. En el laboratorio se reutiliza el inventario, se copia un archivo de prueba a Windows y se ensaya un reinicio controlado de Linux.

### Secuencia de trabajo

1. Consultar qué equipos forman parte del grupo antes de actuar y comprobar conectividad.
2. Ejecutar la copia del archivo sobre Windows y validar el archivo de destino.
3. Reiniciar únicamente el nodo Linux autorizado y comprobar que vuelve a responder.

### Consideraciones técnicas

Ad-hoc facilita operaciones inmediatas, pero no sustituye documentación y control del cambio. Los reinicios requieren comprobar destino y ventana de interrupción; las operaciones de largo plazo pueden formalizarse en playbooks.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=CiafhkXcFE0"><img src="https://i.ytimg.com/vi/CiafhkXcFE0/hqdefault.jpg" alt="Video 9.4: Comandos ad-hoc con Ansible" width="420"></a></p>

[Ver laboratorio 9.4 en YouTube](https://www.youtube.com/watch?v=CiafhkXcFE0)

## Validación

Ejecuta estas comprobaciones desde la [carpeta del inventario de 9.3](../9.3-ansible-linux-windows/README.md).

```bash
ansible win -i inventory.yml -m ansible.windows.win_stat -a "path=C:/Users/ansible/Documents/prueba.txt" --ask-vault-pass
ansible linux -i inventory.yml -m ansible.builtin.ping
```
Confirma que existe el archivo en destino y que el nodo Linux vuelve a responder después del reinicio.

### Interpretación de la comprobación

Una salida exitosa del módulo de copia debe contrastarse con el archivo de destino; tras un reinicio deben recuperarse conectividad y estado esperado. El grupo seleccionado define el alcance de la acción.

## Diagnóstico y resolución de problemas

Si win_copy no encuentra la fuente, comprueba la ruta del usuario Windows. Si reboot falla, revisa become, permisos y el tiempo de reconexión.

## Consideraciones de seguridad

Usar --list-hosts antes de actuar, limitar el alcance y planificar interrupciones. No ejecutar reinicios sobre sistemas ajenos o de producción.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 9.3](../9.3-ansible-linux-windows/README.md) · [Siguiente: 9.5](../9.5-ansible-playbooks/README.md)
