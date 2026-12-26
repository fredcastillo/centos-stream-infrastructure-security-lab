# Procedimiento — Laboratorio 4.1

[Volver a la práctica](README.md) · [Módulo 04](../README.md)

**Entorno:** CentOS Stream 10; httpd; cliente web; resolución local de nombres y puertos 80/8080 autorizados.

## 1. Instalar y preparar Apache
```bash
sudo dnf install httpd
sudo mkdir -p /var/www/html/hola /var/www/html/estudiante
sudo install -m 644 hola.html /var/www/html/hola/index.html
sudo install -m 644 estudiante.html /var/www/html/estudiante/index.html
sudo install -m 644 virtualhosts.conf /etc/httpd/conf.d/lab-vhosts.conf
sudo restorecon -RF /var/www/html
```

## 2. Configurar los nombres
Añade a /etc/hosts en el cliente, ajustando la IP si el servidor está en otra VM:
```text
192.168.56.10 hola.test estudiante.test
```
Revisa el puerto 8080 en la política SELinux. Si no está permitido para httpd, autorízalo con la herramienta semanage de acuerdo con la política vigente; no desactives SELinux.
```bash
sudo apachectl configtest
sudo systemctl enable --now httpd
sudo systemctl reload httpd
sudo firewall-cmd --add-service=http
sudo firewall-cmd --add-port=8080/tcp
```

## Comprobaciones

```bash
sudo httpd -S
curl -H 'Host: hola.test' http://127.0.0.1/
curl -H 'Host: estudiante.test' http://127.0.0.1:8080/
sudo journalctl -u httpd --since today
```
Ambos sitios deben mostrar sus contenidos separados y sus accesos registrarse de forma diferenciada.

## Seguridad y recuperación

No usar AllowOverride All sin necesidad. Mantener el servicio dentro de la red de laboratorio y aplicar TLS antes de exponer contenido sensible.

[Volver a la práctica](README.md)
