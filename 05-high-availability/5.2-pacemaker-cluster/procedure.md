# Procedimiento — Laboratorio 5.2

[Volver a la práctica](README.md) · [Módulo 05](../README.md)

**Entorno:** Dos nodos CentOS Stream 10; repositorio High Availability; nombres nodo1 y nodo2; IPs privadas 192.168.56.10/11; VIP libre 192.168.56.200; fencing planificado.

## 1. Preparar ambos nodos
Asigna hostnames y resolución coherente en /etc/hosts. Configura interfaces en el mismo segmento autorizado.
```bash
sudo dnf --enablerepo=highavailability install pacemaker corosync pcs resource-agents fence-agents-all
sudo systemctl enable --now pcsd
sudo passwd hacluster
sudo firewall-cmd --add-service=high-availability
```
Establece una contraseña de clúster exclusiva y suminístrala únicamente en el prompt.

## 2. Crear el clúster (desde un nodo)
```bash
sudo pcs host auth nodo1 nodo2
sudo pcs cluster setup os3cluster nodo1 addr=192.168.56.10 nodo2 addr=192.168.56.11
sudo pcs cluster start --all
sudo pcs cluster enable --all
sudo pcs status
```

## 3. Configurar el recurso
Configura y prueba fencing para los hipervisores o equipos de tu entorno antes de gestionar recursos reales. Con un clúster listo, añade una IP flotante en la interfaz identificada con ip -br address; el ejemplo utiliza ens33.
```bash
sudo pcs resource create ClusterIP ocf:heartbeat:IPaddr2 ip=192.168.56.200 cidr_netmask=24 nic=ens33 op monitor interval=30s
sudo pcs status
sudo pcs resource status
```

## 4. Ensayar una transición controlada
En la VM, puedes poner un nodo en standby, revisar la ubicación del recurso y devolverlo al servicio.
```bash
sudo pcs node standby nodo1
sudo pcs status
sudo pcs node unstandby nodo1
```

## Comprobaciones

```bash
sudo pcs status
sudo pcs resource status
ip -br address
```
El clúster debe mostrar ambos nodos y la VIP activa en un único nodo sano. Comprueba desde un cliente que la IP continúa accesible durante una transición.

## Seguridad y recuperación

No deshabilitar STONITH como configuración normal. El diseño de dos nodos requiere gestionar quorum y fencing para evitar split-brain.

[Volver a la práctica](README.md)
