# Procedimiento — Laboratorio 1.2

[Volver a la práctica](README.md) · [Módulo 01](../README.md)

**Entorno:** CentOS Stream 10; NetworkManager; consola de la VM; dirección, máscara, gateway y DNS del segmento de laboratorio.

## 1. Identificar la interfaz y el perfil
```bash
ip -br address
nmcli device status
nmcli connection show
```
Selecciona el nombre del perfil de conexión (no necesariamente coincide con el nombre de la NIC). Los parámetros siguientes son ejemplos para una red privada; sustitúyelos por los de tu laboratorio.

## 2. Establecer IPv4 estática
```bash
read -r -p 'Perfil de NetworkManager: ' PROFILE
sudo nmcli connection modify "$PROFILE" ipv4.addresses 192.168.56.10/24
sudo nmcli connection modify "$PROFILE" ipv4.gateway 192.168.56.1
sudo nmcli connection modify "$PROFILE" ipv4.dns "8.8.8.8 8.8.4.4"
sudo nmcli connection modify "$PROFILE" ipv4.method manual
sudo nmcli connection up "$PROFILE"
ip -br address
ip route
```

## 3. Volver a DHCP
```bash
sudo nmcli connection modify "$PROFILE" ipv4.method auto ipv4.addresses "" ipv4.gateway "" ipv4.dns ""
sudo nmcli connection up "$PROFILE"
nmcli device show
```

## 4. Alternativa interactiva
```bash
sudo nmtui
```

## Comprobaciones

```bash
ip -br address
ip route
nmcli device show
ping -c 3 192.168.56.1
```
La dirección y la ruta deben corresponder al modo elegido. El ping presupone que la puerta de enlace indicada es accesible.

## Seguridad y recuperación

Realizar cambios desde la consola local, no desde una única sesión SSH. No configurar direcciones de redes ajenas.

[Volver a la práctica](README.md)
