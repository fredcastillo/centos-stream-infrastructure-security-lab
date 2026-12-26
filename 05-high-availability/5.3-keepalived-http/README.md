# Laboratorio 5.3 — Alta disponibilidad HTTP con Keepalived

[Inicio](../../README.md) · [Módulo 05](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Implementar un servicio HTTP redundante mediante una IP flotante administrada por VRRP y observar una transición entre nodo primario y secundario.

## Entorno

Dos nodos CentOS Stream 10, Apache y Keepalived; interfaz ens33 de ejemplo; VIP 192.168.56.200/24; cliente HTTP del laboratorio.

## Implementación

Keepalived implementa VRRP para que varios routers o servidores coordinen la propiedad de una IP virtual. En el laboratorio ambas máquinas disponen de Apache y contenido que identifica el nodo, por lo que el cliente puede observar el cambio de respuesta al transferirse la VIP.

### Secuencia de trabajo

1. Preparar dos nodos en la misma red de prueba y escoger una VIP que no esté en uso.
2. Aplicar los archivos MASTER/BACKUP ajustando interfaz, prioridad y autenticación de laboratorio; iniciar los servicios.
3. Solicitar HTTP desde el cliente, ensayar la detención controlada de Keepalived en el nodo preferente y contrastar la respuesta.

### Consideraciones técnicas

La prioridad VRRP determina el nodo preferente conforme a la configuración; la clave PASS de ejemplo no aporta cifrado. La caída de Apache no necesariamente transfiere la VIP si no se ha configurado una comprobación explícita de salud.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [keepalived-master.conf.example](keepalived-master.conf.example)
- [keepalived-backup.conf.example](keepalived-backup.conf.example)
- [master.html](master.html)
- [backup.html](backup.html)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=HfkSpz_sg6w"><img src="https://i.ytimg.com/vi/HfkSpz_sg6w/hqdefault.jpg" alt="Video 5.3: Alta disponibilidad HTTP con Keepalived" width="420"></a></p>

[Ver laboratorio 5.3 en YouTube](https://www.youtube.com/watch?v=HfkSpz_sg6w)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=HfkSpz_sg6w&amp;t=743s"><img src="../../assets/frames/5.3-743.jpg" alt="Nodos en paralelo · 12:23" width="238"></a> | **[12:23 · Nodos en paralelo](https://www.youtube.com/watch?v=HfkSpz_sg6w&t=743s)**<br>Antes de provocar el cambio, identifica qué nodo tiene la IP virtual y cuál responde por HTTP. Conserva ambas consolas abiertas para comparar el estado. |
| <a href="https://www.youtube.com/watch?v=HfkSpz_sg6w&amp;t=943s"><img src="../../assets/frames/5.3-943.jpg" alt="Continuidad de la IP virtual · 15:43" width="238"></a> | **[15:43 · Continuidad de la IP virtual](https://www.youtube.com/watch?v=HfkSpz_sg6w&t=943s)**<br>El ping permite observar interrupciones al reiniciar un nodo. Repite también la consulta HTTP a la misma IP para saber qué servidor entrega la página. |

## Validación

```bash
ip -br address
curl --max-time 5 http://192.168.56.200/
journalctl -u keepalived --since today
```
La VIP debe pertenecer a un solo nodo; el contenido HTTP identifica qué nodo responde antes y después del ensayo.

### Interpretación de la comprobación

El criterio es que la VIP esté en un solo nodo y que el cliente llegue al contenido del nodo activo antes y después del ensayo. Una prueba de transferencia no equivale a un monitor de salud HTTP.

## Diagnóstico y resolución de problemas

Si la VIP aparece en ambos nodos, comprueba que VRRP pueda circular entre ellos y que virtual_router_id e interfaz coincidan. Revisa prioridades y registros.

## Consideraciones de seguridad

Limitar VRRP a un segmento aislado y evitar IP duplicadas. No considerar una contraseña VRRP protección fuerte ni confundir failover de IP con replicación de datos.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 5.2](../5.2-pacemaker-cluster/README.md)
