# Laboratorio 8.2 — Administración de contenedores con Portainer

[Inicio](../../README.md) · [Módulo 08](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Desplegar Portainer CE con almacenamiento persistente y utilizar la interfaz de administración para controlar contenedores del entorno Docker.

## Entorno

CentOS Stream 10; Docker operativo; navegador local o túnel SSH; puerto 9443 disponible.

## Implementación

Portainer CE aporta una interfaz gráfica para administrar Docker. Se despliega como un contenedor persistente con acceso al socket del motor y se utiliza para observar y modificar el estado de un servicio NGINX de prueba.

### Secuencia de trabajo

1. Crear el volumen de datos y desplegar Portainer mediante el runtime ya instalado.
2. Acceder al panel HTTPS desde el entorno de administración autorizado y configurar una cuenta local.
3. Inspeccionar y gestionar el contenedor de prueba; contrastar el estado del panel con Docker CLI.

### Consideraciones técnicas

El socket de Docker concede capacidades de administración muy amplias sobre el host. El acceso al panel debe limitarse a operadores de confianza, sin publicar credenciales ni exponer innecesariamente el puerto administrativo.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=j753nHE0zhk"><img src="https://i.ytimg.com/vi/j753nHE0zhk/hqdefault.jpg" alt="Video 8.2: Administración de contenedores con Portainer" width="420"></a></p>

[Ver laboratorio 8.2 en YouTube](https://www.youtube.com/watch?v=j753nHE0zhk)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=j753nHE0zhk&amp;t=456s"><img src="../../assets/frames/8.2-456.jpg" alt="Registro del entorno · 07:36" width="238"></a> | **[07:36 · Registro del entorno](https://www.youtube.com/watch?v=j753nHE0zhk&t=456s)**<br>Portainer necesita un entorno de Docker para enumerar contenedores. La guía usa el socket local y limita el acceso al panel a la propia máquina o a un túnel SSH. |
| <a href="https://www.youtube.com/watch?v=j753nHE0zhk&amp;t=520s"><img src="../../assets/frames/8.2-520.jpg" alt="Estado de NGINX · 08:40" width="238"></a> | **[08:40 · Estado de NGINX](https://www.youtube.com/watch?v=j753nHE0zhk&t=520s)**<br>En la lista se distingue el contenedor detenido. Arráncalo desde el panel, compara el resultado con docker ps -a y solicita la página desde el host. |

## Validación

```bash
sudo docker ps
sudo docker volume inspect portainer_data
sudo docker logs portainer
```
La interfaz debe mostrar el entorno local y reflejar los cambios del estado de web1.

### Interpretación de la comprobación

Comprobar que Portainer conserva su volumen, que el entorno Docker es visible y que las operaciones del panel se reflejan en docker ps.

## Diagnóstico y resolución de problemas

Si el panel no abre, revisa puerto 9443, logs y ruta del volumen. Si no aparecen contenedores, revisa la conexión al socket local.

## Consideraciones de seguridad

El socket Docker equivale a control privilegiado del host. No exponer Portainer a Internet ni reutilizar credenciales; verificar certificados y restringir acceso administrativo.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 8.1](../8.1-docker-engine/README.md) · [Siguiente: 8.3](../8.3-wordpress-compose/README.md)
