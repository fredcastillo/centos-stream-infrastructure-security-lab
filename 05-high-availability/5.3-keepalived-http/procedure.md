# Procedimiento — Laboratorio 5.3

[Volver a la práctica](README.md) · [Módulo 05](../README.md)

**Entorno:** Dos nodos CentOS Stream 10, Apache y Keepalived; interfaz ens33 de ejemplo; VIP 192.168.56.200/24; cliente HTTP del laboratorio.

## 1. Instalar y preparar servicios
```bash
sudo dnf install httpd keepalived
sudo firewall-cmd --add-service=http
sudo firewall-cmd --add-protocol=vrrp
```
Las reglas de firewall de este ensayo son temporales. Para repetirlo después de reiniciar la VM, vuelve a aplicarlas a la zona de laboratorio y comprueba la comunicación VRRP antes de arrancar Keepalived.

Comprueba que ambos nodos tienen direcciones diferentes y que la VIP no se utiliza en otra máquina.

## 2. Aplicar las configuraciones
Copia keepalived-master.conf.example en /etc/keepalived/keepalived.conf del nodo primario y keepalived-backup.conf.example en el secundario. Ajusta interfaz, IP y la clave VRRP de laboratorio; el campo PASS utiliza hasta ocho caracteres y no aporta cifrado. No ejecutes simultáneamente el recurso Pacemaker 5.2 con la misma VIP.
```bash
sudoedit /etc/keepalived/keepalived.conf
sudo keepalived -t -f /etc/keepalived/keepalived.conf
```
Instala el HTML correspondiente a cada nodo como /var/www/html/index.html. Inicia Apache y Keepalived en ambos.
```bash
sudo restorecon -RF /var/www/html
sudo systemctl enable --now httpd keepalived
sudo systemctl status httpd keepalived
```

## 3. Simular una caída del nodo preferente
Desde el cliente, visita la VIP y comprueba qué nodo responde. Detén Keepalived en el primario desde su consola de laboratorio y vuelve a comprobar el recurso.
```bash
sudo systemctl stop keepalived
```
Antes de restaurar el primario, comprueba la VIP en ambos nodos con `ip -br address` y repite desde el cliente `curl --max-time 5 http://192.168.56.200/`. El HTML debe identificar al nodo secundario.

Restablece el nodo después del ensayo con `sudo systemctl start keepalived`. Este ensayo verifica transferencia de VIP; monitorizar el proceso HTTP en sí exige un track_script o comprobación de salud adicional.

## Comprobaciones

```bash
ip -br address
curl --max-time 5 http://192.168.56.200/
journalctl -u keepalived --since today
```
La VIP debe pertenecer a un solo nodo; el contenido HTTP identifica qué nodo responde antes y después del ensayo.

## Seguridad y recuperación

Limitar VRRP a un segmento aislado y evitar IP duplicadas. No considerar una contraseña VRRP protección fuerte ni confundir failover de IP con replicación de datos.

[Volver a la práctica](README.md)
