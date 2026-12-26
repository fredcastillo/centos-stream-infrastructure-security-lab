<p align="center"><img src="../assets/banners/module-05.png" alt="Sincronización y alta disponibilidad" width="100%"></p>

# Módulo 05 — Sincronización y alta disponibilidad

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkf_kRKhNR8grbcSG5IFYqsI)

## Alcance

Disponibilidad y protección de datos son problemas relacionados, pero distintos. Rsync mantiene una copia de los archivos entre servidores; Corosync y Pacemaker coordinan recursos dentro de un clúster; Keepalived permite mover una IP virtual utilizando VRRP. El laboratorio compara estos mecanismos en escenarios independientes de dos nodos.

El cliente puede dirigirse a una dirección estable aunque cambie el nodo que presta servicio. Sin embargo, que una VIP responda no garantiza que el contenido esté sincronizado, ni que el estado de una aplicación se replique. Por eso las pruebas distinguen la transferencia de datos, la propiedad del recurso y la respuesta HTTP.

**Tecnologías:** Rsync · Pacemaker · Corosync · Keepalived

**Competencia:** Diseñar continuidad de servicio, comprender failover, clústeres y sincronización diferenciando disponibilidad de respaldo.

## Arquitectura y entorno

![Sincronización y alta disponibilidad](../assets/diagrams/high-availability.png)

*Referencia de dos nodos con una IP virtual y rutas diferenciadas para disponibilidad y sincronización.*

| Componente | Función |
|---|---|
| **Nodo 1 y nodo 2** | Servidores Linux 192.168.56.10 y .11 (direcciones de referencia). |
| **Sincronización** | Rsync sobre SSH y planificación cron; origen y destino explícitos. |
| **Clúster** | Corosync, Pacemaker y pcs; recurso IPaddr2, quorum y diseño de fencing. |
| **VIP y HTTP** | Keepalived, VRRP, prioridades y contenido web identificable por nodo. VIP 192.168.56.200. |

Rsync se prueba de manera independiente. Después se configura el clúster con Pacemaker; en otro escenario se instala Keepalived y Apache para observar el cambio de propietario de la IP. No se ejecutan ambos gestores de la misma VIP simultáneamente.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[5.1 · Sincronización de carpetas con Rsync](5.1-rsync-sync/README.md)** | Sincronizar archivos entre dos servidores Linux mediante SSH y automatizar la réplica con una tarea cron. |
| **[5.2 · Clúster con Pacemaker y Corosync](5.2-pacemaker-cluster/README.md)** | Configurar un clúster de dos nodos administrado con pcs y utilizar un recurso IPaddr2 para una dirección IP virtual. |
| **[5.3 · Alta disponibilidad HTTP con Keepalived](5.3-keepalived-http/README.md)** | Implementar un servicio HTTP redundante mediante una IP flotante administrada por VRRP y observar una transición entre nodo primario y secundario. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 5.1 · Sincronización de carpetas con Rsync

Rsync compara un conjunto de archivos y sincroniza cambios hacia un destino. La práctica utiliza SSH entre dos máquinas Linux y una tarea cron para repetir el traslado de archivos de prueba, separando la copia de datos de los mecanismos de clúster.

**Flujo de implementación:**

1. Preparar una carpeta de origen, una ubicación de destino y acceso SSH autorizado.
2. Realizar una simulación dry-run, revisar diferencias y ejecutar una transferencia controlada.
3. Configurar el script y la planificación periódica; modificar un archivo de prueba y comprobar su réplica.

**Qué se verifica:** Comprobar origen y destino, y volver a simular para identificar diferencias pendientes. El objetivo no es solo que rsync finalice, sino que los archivos esperados aparezcan en la ubicación correcta.

```bash
rsync -avzn "$HOME/sync_folder/" labuser@192.168.56.11:sync_folder_backup/
```

[Documentación de la práctica](5.1-rsync-sync/README.md) · [Procedimiento y comandos](5.1-rsync-sync/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=sgvCONPIHuE"><img src="https://i.ytimg.com/vi/sgvCONPIHuE/hqdefault.jpg" alt="Demostración 5.1: Sincronización de carpetas con Rsync" width="320"></a>
</p>

[Ver demostración de 5.1 en YouTube](https://www.youtube.com/watch?v=sgvCONPIHuE)

### 5.2 · Clúster con Pacemaker y Corosync

Corosync coordina comunicación y membresía entre nodos; Pacemaker toma decisiones sobre los recursos administrados. La práctica levanta un clúster de dos máquinas con pcs y le asigna una IP virtual administrada mediante el agente IPaddr2.

**Flujo de implementación:**

1. Preparar nombres, red, servicios y autenticación del clúster en los dos nodos.
2. Crear el clúster y configurar la VIP como recurso; revisar requisitos de quorum y fencing.
3. Realizar una transición controlada y consultar el estado de nodos, recursos y propiedad de la IP.

**Qué se verifica:** La VIP debe aparecer en el nodo que tiene el recurso asignado. Contrastar pcs status con ip address; no ejecutar otros gestores de esa misma IP simultáneamente.

```bash
sudo pcs status
ip -br address
```

[Documentación de la práctica](5.2-pacemaker-cluster/README.md) · [Procedimiento y comandos](5.2-pacemaker-cluster/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=wed3vUqG4To"><img src="https://i.ytimg.com/vi/wed3vUqG4To/hqdefault.jpg" alt="Demostración 5.2: Clúster con Pacemaker y Corosync" width="320"></a>
</p>

[Ver demostración de 5.2 en YouTube](https://www.youtube.com/watch?v=wed3vUqG4To)

### 5.3 · Alta disponibilidad HTTP con Keepalived

Keepalived implementa VRRP para que varios routers o servidores coordinen la propiedad de una IP virtual. En el laboratorio ambas máquinas disponen de Apache y contenido que identifica el nodo, por lo que el cliente puede observar el cambio de respuesta al transferirse la VIP.

**Flujo de implementación:**

1. Preparar dos nodos en la misma red de prueba y escoger una VIP que no esté en uso.
2. Aplicar los archivos MASTER/BACKUP ajustando interfaz, prioridad y autenticación de laboratorio; iniciar los servicios.
3. Solicitar HTTP desde el cliente, ensayar la detención controlada de Keepalived en el nodo preferente y contrastar la respuesta.

**Qué se verifica:** El criterio es que la VIP esté en un solo nodo y que el cliente llegue al contenido del nodo activo antes y después del ensayo. Una prueba de transferencia no equivale a un monitor de salud HTTP.

```bash
ip -br address
curl --max-time 5 http://192.168.56.200/
journalctl -u keepalived --since today
```

[Documentación de la práctica](5.3-keepalived-http/README.md) · [Procedimiento y comandos](5.3-keepalived-http/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=HfkSpz_sg6w&amp;t=743s"><img src="../assets/frames/5.3-743.jpg" alt="Nodos en paralelo · 12:23" width="238"></a> | **[12:23 · Nodos en paralelo](https://www.youtube.com/watch?v=HfkSpz_sg6w&t=743s)**<br>Antes de provocar el cambio, identifica qué nodo tiene la IP virtual y cuál responde por HTTP. Conserva ambas consolas abiertas para comparar el estado. |
| <a href="https://www.youtube.com/watch?v=HfkSpz_sg6w&amp;t=943s"><img src="../assets/frames/5.3-943.jpg" alt="Continuidad de la IP virtual · 15:43" width="238"></a> | **[15:43 · Continuidad de la IP virtual](https://www.youtube.com/watch?v=HfkSpz_sg6w&t=943s)**<br>El ping permite observar interrupciones al reiniciar un nodo. Repite también la consulta HTTP a la misma IP para saber qué servidor entrega la página. |

[Ver demostración de 5.3 en YouTube](https://www.youtube.com/watch?v=HfkSpz_sg6w)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Copia** | Comparar archivos de origen y destino; revisar una simulación de Rsync. |
| **Clúster** | Consultar nodos y recursos en pcs status; comprobar quién tiene la VIP. |
| **Conmutación** | Solicitar HTTP antes y después del ensayo; distinguir el contenido del nodo que responde. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **VIP duplicada** | Comprobar interfaces, estado del clúster y que no exista otro administrador de la misma IP. |
| **Nodos aislados** | Revisar conectividad, nombres y configuración de quorum/fencing; no presentar el ejercicio como diseño HA de producción. |
| **Datos distintos** | Comprobar sincronización por separado del mecanismo de failover. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../04-network-services/README.md) · [Siguiente módulo](../06-linux-security/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
