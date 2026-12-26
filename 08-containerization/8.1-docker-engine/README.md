# Laboratorio 8.1 — Instalación y configuración de Docker

[Inicio](../../README.md) · [Módulo 08](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Instalar Docker Engine desde el repositorio oficial, validar el runtime y desplegar un servidor NGINX con contenido persistente.

## Entorno

CentOS Stream 10; Docker Engine; red y repositorio oficiales accesibles; acceso administrativo.

## Implementación

Docker Engine proporciona el runtime para ejecutar procesos aislados a partir de imágenes. Se instala Docker y Compose, se despliega un servidor NGINX sencillo y se observa la relación entre la imagen, el contenedor, el puerto del host y un montaje de archivos.

### Secuencia de trabajo

1. Instalar Docker desde el repositorio oficial y verificar motor y plugin Compose.
2. Ejecutar NGINX con puerto publicado y contenido de prueba procedente del host.
3. Consultar contenedores, detener y arrancar el servicio y verificar que sigue utilizando el contenido montado.

### Consideraciones técnicas

La imagen contiene las capas de software, mientras que el contenedor añade un estado de ejecución. Un bind mount referencia una ruta del host, por lo que su contenido y los contextos SELinux se gestionan fuera de la capa efímera del contenedor.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [index.html](index.html)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=rlMWKmp6EJ8"><img src="https://i.ytimg.com/vi/rlMWKmp6EJ8/hqdefault.jpg" alt="Video 8.1: Instalación y configuración de Docker" width="420"></a></p>

[Ver laboratorio 8.1 en YouTube](https://www.youtube.com/watch?v=rlMWKmp6EJ8)

## Validación

```bash
sudo docker version
sudo docker compose version
sudo docker ps
curl http://127.0.0.1:8888/
```
Comprueba que el contenedor responde y el contenido persiste al detenerlo y arrancarlo.

### Interpretación de la comprobación

Validar que el contenedor está activo y que se obtiene el HTML de prueba desde el puerto configurado. Al reiniciar, verificar nuevamente el contenido.

## Diagnóstico y resolución de problemas

Ante un error de montaje, revisa la ruta del host y el contexto SELinux; ante un conflicto de puerto, identifica qué proceso está escuchando.

## Consideraciones de seguridad

Docker tiene privilegios elevados sobre el host. Limitar puertos publicados y montajes, no agregar usuarios al grupo docker sin autorización y emplear imágenes verificadas.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 8.2](../8.2-portainer/README.md)
