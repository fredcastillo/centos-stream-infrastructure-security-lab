# Procedimiento — Laboratorio 8.3

[Volver a la práctica](README.md) · [Módulo 08](../README.md)

**Entorno:** CentOS Stream 10; Docker Compose v2; puerto local 8080 disponible; contraseñas únicas para la base de datos.

## 1. Preparar el proyecto

Comprueba con `ss -lnt` si el puerto 8080 está libre. El sitio de Apache de la práctica 4.1 también lo utiliza. Si sigue activo en esta VM, usa otra VM o cambia solo el puerto del host en `compose.yaml` a `127.0.0.1:8081:80`. En ese caso utiliza 8081 en todas las URL de esta práctica desde la primera visita.

```bash
docker compose version
cp .env.example .env
chmod 600 .env
nano .env
```
Completa las dos claves de MySQL con valores distintos y exclusivos del entorno. El archivo .env queda excluido de Git. El compose.yaml usa una imagen MySQL mantenida y el servicio WordPress separado; fija tags o digests comprobados si deseas reproducibilidad exacta.

## 2. Levantar los servicios
```bash
sudo docker compose config --quiet
sudo docker compose up -d
sudo docker compose ps
```
Abre http://127.0.0.1:8080 y completa el asistente de WordPress. El servicio de base de datos se comunica por la red interna de Compose sin publicar el puerto 3306.

## 3. Comprobar persistencia

Guarda un borrador con un título identificable y sube una imagen de prueba. Cuando los dos servicios estén listos de nuevo, revisa el borrador y abre la imagen desde la biblioteca de medios. Así compruebas tanto la base de datos como el volumen de WordPress.
```bash
sudo docker compose logs --tail=50
sudo docker compose down
sudo docker compose up -d
```
Los volúmenes nombrados se mantienen con down. Evita usar down -v salvo que quieras destruir los datos de prueba y tengas respaldo.

## Comprobaciones

```bash
sudo docker compose ps
curl -I http://127.0.0.1:8080/
sudo docker volume ls
```
Verifica que WordPress alcanza MySQL y que los datos se mantienen con un reinicio del entorno.

## Seguridad y recuperación

No guardar .env en Git, no publicar MySQL, usar HTTPS si hay acceso externo y mantener copias de los volúmenes.

[Volver a la práctica](README.md)
