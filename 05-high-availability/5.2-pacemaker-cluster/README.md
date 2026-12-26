# Laboratorio 5.2 — Clúster con Pacemaker y Corosync

[Inicio](../../README.md) · [Módulo 05](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Configurar un clúster de dos nodos administrado con pcs y utilizar un recurso IPaddr2 para una dirección IP virtual.

## Entorno

Dos nodos CentOS Stream 10; repositorio High Availability; nombres nodo1 y nodo2; IPs privadas 192.168.56.10/11; VIP libre 192.168.56.200; fencing planificado.

## Implementación

Corosync coordina comunicación y membresía entre nodos; Pacemaker toma decisiones sobre los recursos administrados. La práctica levanta un clúster de dos máquinas con pcs y le asigna una IP virtual administrada mediante el agente IPaddr2.

### Secuencia de trabajo

1. Preparar nombres, red, servicios y autenticación del clúster en los dos nodos.
2. Crear el clúster y configurar la VIP como recurso; revisar requisitos de quorum y fencing.
3. Realizar una transición controlada y consultar el estado de nodos, recursos y propiedad de la IP.

### Consideraciones técnicas

Fencing y quorum son mecanismos que ayudan a evitar decisiones inseguras ante fallos o particiones de red. Un laboratorio de dos nodos demuestra coordinación y transición, no constituye por sí solo una arquitectura de alta disponibilidad de producción.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=wed3vUqG4To"><img src="https://i.ytimg.com/vi/wed3vUqG4To/hqdefault.jpg" alt="Video 5.2: Clúster con Pacemaker y Corosync" width="420"></a></p>

[Ver laboratorio 5.2 en YouTube](https://www.youtube.com/watch?v=wed3vUqG4To)

## Validación

```bash
sudo pcs status
sudo pcs resource status
ip -br address
```
El clúster debe mostrar ambos nodos y la VIP activa en un único nodo sano. Comprueba desde un cliente que la IP continúa accesible durante una transición.

### Interpretación de la comprobación

La VIP debe aparecer en el nodo que tiene el recurso asignado. Contrastar pcs status con ip address; no ejecutar otros gestores de esa misma IP simultáneamente.

## Diagnóstico y resolución de problemas

Si pcs host auth falla, comprueba pcsd, DNS/hosts y credenciales. Revisa quorum, fencing y logs cuando el recurso no arranca.

## Consideraciones de seguridad

No deshabilitar STONITH como configuración normal. El diseño de dos nodos requiere gestionar quorum y fencing para evitar split-brain.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 5.1](../5.1-rsync-sync/README.md) · [Siguiente: 5.3](../5.3-keepalived-http/README.md)
