<p align="center"><img src="../assets/banners/module-04.png" alt="Servicios de infraestructura" width="100%"></p>

# Módulo 04 — Servicios de infraestructura

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkcQWZ_ZMTtESQ2QqZ1CgviA)

## Alcance

Este módulo traslada la administración del sistema a servicios consumidos por clientes. Apache entrega contenido web según el nombre y puerto solicitado; Postfix recibe y encamina correo, con relay autenticado hacia un proveedor; CUPS administra una cola de impresión y un backend PDF. Los tres ejemplos utilizan un servicio Linux, archivos de configuración, puertos, registros y permisos.

El criterio de una instalación correcta no es únicamente que systemd indique active. Hay que comprobar que el cliente llega al servicio adecuado, que la configuración que aplica el proceso corresponde a lo esperado y que el resultado se puede rastrear en los registros.

**Tecnologías:** Apache HTTPD · Postfix · CUPS

**Competencia:** Desplegar servicios Linux, controlar sus dependencias, registros, permisos y exposición de red.

## Arquitectura y entorno

![Servicios de infraestructura](../assets/diagrams/network-services.png)

*Topología de referencia: clientes del laboratorio acceden a HTTP, envío de correo e impresión; el relay SMTP conecta con el proveedor autorizado.*

| Componente | Función |
|---|---|
| **Apache HTTPD** | Hosts virtuales de ejemplo hola.test (80) y estudiante.test (8080), contenidos separados y logs. |
| **Postfix** | Cola local, Maildir, mapa SMTP protegido y proveedor autenticado vía TLS/587. |
| **CUPS** | Servicio IPP/631 y cola con backend CUPS-PDF; directorio de salida verificable. |

Cada servicio se configura de forma independiente. El flujo general consiste en instalar el paquete, configurar su ámbito y sus permisos, validar sintaxis cuando exista una herramienta, iniciar el servicio, realizar una solicitud de prueba y consultar el registro correspondiente.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[4.1 · Servidor HTTP Apache y hosts virtuales](4.1-apache-httpd/README.md)** | Desplegar dos sitios web independientes sobre Apache, utilizando diferentes nombres y puertos con registros por virtual host. |
| **[4.2 · Servidor de correo Postfix](4.2-postfix-mail/README.md)** | Configurar Postfix como servicio de correo local y relay SMTP autenticado, utilizando Maildir y transporte TLS hacia un proveedor externo. |
| **[4.3 · Servidor de impresión CUPS](4.3-cups-printing/README.md)** | Administrar un servicio de impresión Linux y una impresora virtual PDF, incluyendo permisos, backend y colas de impresión. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 4.1 · Servidor HTTP Apache y hosts virtuales

Apache puede servir varios sitios desde una única instancia gracias a los hosts virtuales. El laboratorio divide el contenido en dos DocumentRoot y configura hola.test y estudiante.test con puertos y registros diferenciados.

**Flujo de implementación:**

1. Instalar httpd y preparar los directorios y documentos HTML de ambos sitios.
2. Aplicar la configuración de hosts virtuales y resolución local de nombres; validar sintaxis y política del puerto.
3. Realizar solicitudes a cada sitio y revisar sus registros de acceso.

**Qué se verifica:** La directiva VirtualHost y el encabezado Host permiten determinar qué sitio debe atender cada solicitud. Comparar contenido y logs valida el enrutamiento, no solo la disponibilidad del proceso.

```bash
sudo httpd -S
curl -H "Host: hola.test" http://127.0.0.1/
curl -H "Host: estudiante.test" http://127.0.0.1:8080/
```

[Documentación de la práctica](4.1-apache-httpd/README.md) · [Procedimiento y comandos](4.1-apache-httpd/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=585s"><img src="../assets/frames/4.1-585.jpg" alt="Selección del sitio · 09:45" width="238"></a> | **[09:45 · Selección del sitio](https://www.youtube.com/watch?v=BK4ySGambgE&t=585s)**<br>Apache necesita escuchar en el puerto del sitio. ServerName identifica el nombre solicitado y DocumentRoot señala el directorio que contiene su página. |
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=669s"><img src="../assets/frames/4.1-669.jpg" alt="Respuesta en el navegador · 11:09" width="238"></a> | **[11:09 · Respuesta en el navegador](https://www.youtube.com/watch?v=BK4ySGambgE&t=669s)**<br>Se carga la página personalizada. Cambia el nombre y el puerto de la petición y compara el contenido con los dos archivos HTML de la práctica. |

[Ver demostración de 4.1 en YouTube](https://www.youtube.com/watch?v=BK4ySGambgE)

### 4.2 · Servidor de correo Postfix

Postfix actúa como agente de transferencia de correo. En el escenario de laboratorio se configura entrega local mediante Maildir y envío hacia un proveedor SMTP externo mediante un relay autenticado con TLS.

**Flujo de implementación:**

1. Instalar Postfix, revisar los tipos de mapas disponibles e integrar la configuración de relay.
2. Crear localmente el mapa protegido con una credencial de aplicación autorizada; comprobar sintaxis y arrancar el servicio.
3. Enviar un mensaje ficticio a un buzón propio, comprobar recepción y revisar la cola y registros.

**Qué se verifica:** Una cola vacía por sí sola no prueba que el correo haya llegado al buzón. Revisar el seguimiento del mensaje en los registros y confirmar la recepción desde la cuenta de prueba.

```bash
sudo postfix check
sudo postqueue -p
sudo journalctl -u postfix --since today
```

[Documentación de la práctica](4.2-postfix-mail/README.md) · [Procedimiento y comandos](4.2-postfix-mail/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=vaJTUvmzYWg"><img src="https://i.ytimg.com/vi/vaJTUvmzYWg/hqdefault.jpg" alt="Demostración 4.2: Servidor de correo Postfix" width="320"></a>
</p>

[Ver demostración de 4.2 en YouTube](https://www.youtube.com/watch?v=vaJTUvmzYWg)

### 4.3 · Servidor de impresión CUPS

CUPS recibe solicitudes de impresión por medio de colas y delega el procesamiento a un backend. En esta práctica, una impresora virtual CUPS-PDF convierte un documento de prueba en un archivo PDF, lo que permite observar el resultado sin impresora física.

**Flujo de implementación:**

1. Instalar CUPS y activar el servicio de impresión dentro del segmento autorizado.
2. Preparar el backend PDF, crear la cola y verificar el directorio de salida.
3. Enviar un documento ficticio, consultar el estado de la cola y comprobar el PDF resultante.

**Qué se verifica:** La cola permite distinguir trabajos que están pendientes o han fallado de los ya procesados. Comprobar el PDF en su directorio aporta una evidencia funcional adicional.

```bash
lpstat -t
systemctl is-active cups
```

[Documentación de la práctica](4.3-cups-printing/README.md) · [Procedimiento y comandos](4.3-cups-printing/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=rv1Zas8qiU8"><img src="https://i.ytimg.com/vi/rv1Zas8qiU8/hqdefault.jpg" alt="Demostración 4.3: Servidor de impresión CUPS" width="320"></a>
</p>

[Ver demostración de 4.3 en YouTube](https://www.youtube.com/watch?v=rv1Zas8qiU8)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **HTTP** | Solicitar ambos hosts y distinguir su contenido y registro. |
| **SMTP** | Comprobar configuración y cola, enviar exclusivamente a un buzón de prueba y confirmar recepción. |
| **IPP** | Consultar el estado de la cola, enviar un documento ficticio y comprobar el artefacto PDF. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Sitio incorrecto** | Comprobar Host, puerto, DocumentRoot y resolución de nombres. |
| **Correo retenido** | Revisar cola y logs; verificar puerto, TLS y credenciales sin publicarlas. |
| **Sin PDF** | Revisar disponibilidad del backend, cola y contextos SELinux, no abrir permisos globales. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../03-boot-scripting-and-ssh/README.md) · [Siguiente módulo](../05-high-availability/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
