# Procedimiento — Laboratorio 8.2

[Volver a la práctica](README.md) · [Módulo 08](../README.md)

**Entorno:** CentOS Stream 10; Docker operativo; navegador local o túnel SSH; puerto 9443 disponible.

## 1. Desplegar Portainer CE
```bash
sudo docker pull portainer/portainer-ce
sudo docker volume create portainer_data
sudo docker run -d --name portainer --restart unless-stopped \
  -p 127.0.0.1:9443:9443 \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v portainer_data:/data portainer/portainer-ce
```
El volumen conserva la configuración y el socket permite administrar Docker en el host. El acceso local evita publicar la interfaz administrativa a toda la red.

## 2. Configurar la interfaz
Abre https://127.0.0.1:9443 o utiliza un túnel SSH desde tu estación administrativa:
```bash
ssh -L 9443:127.0.0.1:9443 fredlab@192.168.56.10
```
Crea la cuenta administrativa con contraseña única y selecciona el entorno Docker local (Standalone). Si utilizas conexión remota o Edge Agent, limita los puertos y utiliza las instrucciones oficiales del modo elegido.

## 3. Administrar NGINX
Abre Containers, selecciona web1 (práctica 8.1) y verifica el estado. Desde Portainer prueba detener y volver a iniciar ese contenedor de laboratorio.

## Comprobaciones

```bash
sudo docker ps -a
curl --max-time 5 http://127.0.0.1:8888/
sudo docker volume inspect portainer_data
sudo docker logs portainer
```
La interfaz debe mostrar el entorno local y reflejar los cambios del estado de web1.

## Seguridad y recuperación

El socket Docker equivale a control privilegiado del host. No exponer Portainer a Internet ni reutilizar credenciales; verificar certificados y restringir acceso administrativo.

[Volver a la práctica](README.md)
