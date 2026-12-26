# Procedimiento — Laboratorio 6.2

[Volver a la práctica](README.md) · [Módulo 06](../README.md)

**Entorno:** CentOS Stream 10; firewalld activo; servicios httpd, sshd y vsftpd; cliente de prueba; acceso por consola local.

## 1. Preparar servicios y puertos
```bash
sudo dnf install httpd openssh-server vsftpd
sudo systemctl enable --now httpd sshd vsftpd
sudo ss -lntp
sudo firewall-cmd --get-active-zones
sudo firewall-cmd --list-all
```
FTP se utiliza solo como servicio de demostración; evita credenciales y datos reales.

Desde el cliente, registra qué servicios responden antes del ensayo. Limita la prueba a los servicios autorizados y disponibles en la zona de laboratorio. Si un puerto ya estaba bloqueado, no permite atribuir un cambio a la regla temporal.

## 2. Bloquear temporalmente con firewalld
Identifica la zona correcta (public es un ejemplo). Haz las pruebas desde la consola local para no perder una conexión SSH.
```bash
for port in 80 21 22; do
  sudo firewall-cmd --zone=public --add-rich-rule="rule priority=-10 family=ipv4 port port=$port protocol=tcp drop" --timeout=120
done
sudo firewall-cmd --zone=public --list-rich-rules
```
Prueba las conexiones desde otro equipo de la red. Retira cada regla utilizando exactamente la misma expresión, o espera el vencimiento de 120 segundos.
```bash
for port in 80 21 22; do
  sudo firewall-cmd --zone=public --remove-rich-rule="rule priority=-10 family=ipv4 port port=$port protocol=tcp drop" || true
done
```

## 3. Comparación con iptables
En una VM separada con iptables disponible y sin firewalld administrando las mismas reglas, inspecciona la tabla INPUT. Para demostrar la sintaxis con HTTP, añade y retira la regla específica:
```bash
sudo iptables -L INPUT -n -v --line-numbers
sudo iptables -I INPUT 1 -p tcp --dport 80 -j DROP
sudo iptables -L INPUT -n -v --line-numbers
sudo iptables -D INPUT -p tcp --dport 80 -j DROP
```
No vacíes tablas ni elimines reglas por posiciones sin verificar su contenido. En instalaciones actuales el backend nftables puede ser el mecanismo real de filtrado.

## Comprobaciones

```bash
sudo firewall-cmd --zone=public --list-all
sudo ss -lntp
sudo journalctl -u firewalld --since today
```
Desde el cliente autorizado, compara la respuesta de los puertos antes, durante y después del bloqueo temporal.

## Seguridad y recuperación

No bloquear SSH desde una sesión remota única. Usar reglas temporales, consola de recuperación y una política de firewall coherente.

[Volver a la práctica](README.md)
