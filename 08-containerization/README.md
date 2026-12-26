<p align="center"><img src="../assets/banners/module-08.png" alt="Contenedores y aplicaciones" width="100%"></p>

# Módulo 08 — Contenedores y aplicaciones

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkegVsJYqXlf8dI0HRU8XLXj)

## Alcance

El módulo introduce contenedores como unidades de despliegue reproducibles. Docker ejecuta servicios a partir de imágenes; Portainer proporciona un plano de administración sobre el runtime y Docker Compose permite describir una aplicación compuesta por varios servicios en un archivo declarativo.

Los ejercicios diferencian imagen, contenedor, puerto publicado, red y volumen. Un contenedor se puede reemplazar sin perder los datos si esos datos están en volúmenes o montajes correctamente configurados. La administración del daemon de Docker y del socket requiere privilegios elevados, por lo que el entorno y el panel se restringen a usuarios autorizados.

**Tecnologías:** Docker · Portainer · Compose · WordPress

**Competencia:** Modelar aplicaciones y sus dependencias mediante imágenes, redes, volúmenes y configuración declarativa.

## Arquitectura y entorno

![Contenedores y aplicaciones](../assets/diagrams/containers.png)

*Flujo de una aplicación contenerizada: cliente, puerto web, red interna de Compose, volúmenes, runtime y administración.*

| Componente | Función |
|---|---|
| **Docker Engine** | Runtime instalado en CentOS Stream 10; imágenes, redes, contenedores y montajes. |
| **NGINX** | Servicio web de prueba con contenido del host y puerto publicado. |
| **Portainer CE** | Panel administrativo HTTPS con volumen portainer_data y acceso al socket local. |
| **WordPress y MySQL** | Dos servicios de Compose en red interna, puerto web y volúmenes de datos separados. |

Primero se prueba el runtime con NGINX. Después se gestiona ese contenedor desde Portainer, contrastando la interfaz con Docker CLI. Por último, Compose define las dependencias y persistencia de una aplicación WordPress conectada a MySQL sin necesidad de publicar el puerto de la base de datos.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[8.1 · Instalación y configuración de Docker](8.1-docker-engine/README.md)** | Instalar Docker Engine desde el repositorio oficial, validar el runtime y desplegar un servidor NGINX con contenido persistente. |
| **[8.2 · Administración de contenedores con Portainer](8.2-portainer/README.md)** | Desplegar Portainer CE con almacenamiento persistente y utilizar la interfaz de administración para controlar contenedores del entorno Docker. |
| **[8.3 · WordPress con Docker Compose](8.3-wordpress-compose/README.md)** | Definir una aplicación de dos servicios mediante Docker Compose, conectando WordPress a MySQL y gestionando volúmenes persistentes. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 8.1 · Instalación y configuración de Docker

Docker Engine proporciona el runtime para ejecutar procesos aislados a partir de imágenes. Se instala Docker y Compose, se despliega un servidor NGINX sencillo y se observa la relación entre la imagen, el contenedor, el puerto del host y un montaje de archivos.

**Flujo de implementación:**

1. Instalar Docker desde el repositorio oficial y verificar motor y plugin Compose.
2. Ejecutar NGINX con puerto publicado y contenido de prueba procedente del host.
3. Consultar contenedores, detener y arrancar el servicio y verificar que sigue utilizando el contenido montado.

**Qué se verifica:** Validar que el contenedor está activo y que se obtiene el HTML de prueba desde el puerto configurado. Al reiniciar, verificar nuevamente el contenido.

```bash
sudo docker version
sudo docker compose version
sudo docker ps
```

[Documentación de la práctica](8.1-docker-engine/README.md) · [Procedimiento y comandos](8.1-docker-engine/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=rlMWKmp6EJ8"><img src="https://i.ytimg.com/vi/rlMWKmp6EJ8/hqdefault.jpg" alt="Demostración 8.1: Instalación y configuración de Docker" width="320"></a>
</p>

[Ver demostración de 8.1 en YouTube](https://www.youtube.com/watch?v=rlMWKmp6EJ8)

### 8.2 · Administración de contenedores con Portainer

Portainer CE aporta una interfaz gráfica para administrar Docker. Se despliega como un contenedor persistente con acceso al socket del motor y se utiliza para observar y modificar el estado de un servicio NGINX de prueba.

**Flujo de implementación:**

1. Crear el volumen de datos y desplegar Portainer mediante el runtime ya instalado.
2. Acceder al panel HTTPS desde el entorno de administración autorizado y configurar una cuenta local.
3. Inspeccionar y gestionar el contenedor de prueba; contrastar el estado del panel con Docker CLI.

**Qué se verifica:** Comprobar que Portainer conserva su volumen, que el entorno Docker es visible y que las operaciones del panel se reflejan en docker ps.

```bash
sudo docker ps
sudo docker volume inspect portainer_data
sudo docker logs portainer
```

[Documentación de la práctica](8.2-portainer/README.md) · [Procedimiento y comandos](8.2-portainer/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=j753nHE0zhk&amp;t=456s"><img src="../assets/frames/8.2-456.jpg" alt="Registro del entorno · 07:36" width="238"></a> | **[07:36 · Registro del entorno](https://www.youtube.com/watch?v=j753nHE0zhk&t=456s)**<br>Portainer necesita un entorno de Docker para enumerar contenedores. La guía usa el socket local y limita el acceso al panel a la propia máquina o a un túnel SSH. |
| <a href="https://www.youtube.com/watch?v=j753nHE0zhk&amp;t=520s"><img src="../assets/frames/8.2-520.jpg" alt="Estado de NGINX · 08:40" width="238"></a> | **[08:40 · Estado de NGINX](https://www.youtube.com/watch?v=j753nHE0zhk&t=520s)**<br>En la lista se distingue el contenedor detenido. Arráncalo desde el panel, compara el resultado con docker ps -a y solicita la página desde el host. |

[Ver demostración de 8.2 en YouTube](https://www.youtube.com/watch?v=j753nHE0zhk)

### 8.3 · WordPress con Docker Compose

Docker Compose describe la aplicación WordPress y su dependencia de MySQL mediante servicios, variables de entorno, redes y volúmenes. El servicio web utiliza el nombre del servicio de base de datos dentro de la red del proyecto, sin necesidad de publicar externamente MySQL.

**Flujo de implementación:**

1. Preparar compose.yaml y copiar el ejemplo de variables a un archivo .env local no versionado.
2. Levantar los servicios, comprobar sus estados y completar el asistente de WordPress con datos de prueba.
3. Reiniciar la aplicación y verificar que la información persiste mientras los volúmenes se conservan.

**Qué se verifica:** Compose ps muestra el estado de los servicios, pero la comprobación funcional requiere abrir WordPress y verificar conexión y persistencia. No utilizar down -v si se quieren conservar los datos.

```bash
sudo docker compose ps
sudo docker volume ls
```

[Documentación de la práctica](8.3-wordpress-compose/README.md) · [Procedimiento y comandos](8.3-wordpress-compose/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=368s"><img src="../assets/frames/8.3-368.jpg" alt="Asistente de WordPress · 06:08" width="238"></a> | **[06:08 · Asistente de WordPress](https://www.youtube.com/watch?v=G4ixgiBn9lA&t=368s)**<br>La pantalla de idioma indica que el sitio responde. Continúa la instalación y comprueba el acceso a MySQL antes de dar por terminado el despliegue. |
| <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=460s"><img src="../assets/frames/8.3-460.jpg" alt="Escritorio de administración · 07:40" width="238"></a> | **[07:40 · Escritorio de administración](https://www.youtube.com/watch?v=G4ixgiBn9lA&t=460s)**<br>El escritorio ya está disponible. Guarda un borrador y vuelve a crear los contenedores conservando los volúmenes para probar la persistencia del sitio. |

[Ver demostración de 8.3 en YouTube](https://www.youtube.com/watch?v=G4ixgiBn9lA)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Runtime** | Verificar versión, contenedores activos, respuesta web y contenido montado. |
| **Panel** | Contrastar el estado mostrado en Portainer con la salida de docker ps. |
| **Aplicación** | Comprobar servicios, conexión a base de datos y persistencia tras reiniciar, sin eliminar volúmenes. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Puerto ocupado** | Identificar el proceso y comprobar mapeo host:contenedor antes de cambiar firewall. |
| **Datos que no persisten** | Distinguir la capa del contenedor de bind mounts y volúmenes. |
| **WordPress sin DB** | Verificar red, nombre del servicio de DB y credenciales coordinadas, no publicar la base de datos para corregirlo. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../07-file-services-and-identity/README.md) · [Siguiente módulo](../09-infrastructure-automation/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
