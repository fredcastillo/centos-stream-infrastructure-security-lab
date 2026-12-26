# Procedimiento — Laboratorio 8.1

[Volver a la práctica](README.md) · [Módulo 08](../README.md)

**Entorno:** CentOS Stream 10; Docker Engine; red y repositorio oficiales accesibles; acceso administrativo.

## 1. Instalar Docker Engine
Consulta la [documentación de Docker para CentOS](https://docs.docker.com/engine/install/centos/) y revisa primero si existen paquetes conflictivos. No borres /var/lib/docker ni /var/lib/containerd para reinstalar: esos directorios pueden contener datos.
```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
sudo dnf install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
sudo docker run --rm hello-world
```
Revisa la huella de firma del repositorio antes de aceptar una clave nueva.

## 2. Desplegar NGINX
```bash
sudo docker search nginx
sudo docker pull nginx
sudo mkdir -p /srv/website
sudo install -m 644 index.html /srv/website/index.html
sudo docker run -d --name web1 -p 127.0.0.1:8888:80 -v /srv/website:/usr/share/nginx/html:ro,Z nginx
```
El contenedor escucha en el puerto 80 interno, publicado en el 8888 de la interfaz local. El contenido se mantiene en el host.

## 3. Gestionar el ciclo de vida
```bash
sudo docker ps -a
sudo docker logs web1
sudo docker stop web1
sudo docker start web1
```

## Comprobaciones

```bash
sudo docker version
sudo docker compose version
sudo docker ps
curl http://127.0.0.1:8888/
```
Comprueba que el contenedor responde y el contenido persiste al detenerlo y arrancarlo.

## Seguridad y recuperación

Docker tiene privilegios elevados sobre el host. Limitar puertos publicados y montajes, no agregar usuarios al grupo docker sin autorización y emplear imágenes verificadas.

[Volver a la práctica](README.md)
