# Laboratorio 4.1 — Servidor HTTP Apache y hosts virtuales

[Inicio](../../README.md) · [Módulo 04](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Desplegar dos sitios web independientes sobre Apache, utilizando diferentes nombres y puertos con registros por virtual host.

## Entorno

CentOS Stream 10; httpd; cliente web; resolución local de nombres y puertos 80/8080 autorizados.

## Implementación

Apache puede servir varios sitios desde una única instancia gracias a los hosts virtuales. El laboratorio divide el contenido en dos DocumentRoot y configura hola.test y estudiante.test con puertos y registros diferenciados.

### Secuencia de trabajo

1. Instalar httpd y preparar los directorios y documentos HTML de ambos sitios.
2. Aplicar la configuración de hosts virtuales y resolución local de nombres; validar sintaxis y política del puerto.
3. Realizar solicitudes a cada sitio y revisar sus registros de acceso.

### Consideraciones técnicas

El puerto indicado, la resolución de nombre y la cabecera Host deben coincidir con la configuración. Los directorios web requieren permisos y contextos SELinux compatibles con httpd; permitir un puerto en el firewall no resuelve un contexto de archivo incorrecto.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [virtualhosts.conf](virtualhosts.conf)
- [hola.html](hola.html)
- [estudiante.html](estudiante.html)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=BK4ySGambgE"><img src="https://i.ytimg.com/vi/BK4ySGambgE/hqdefault.jpg" alt="Video 4.1: Servidor HTTP Apache y hosts virtuales" width="420"></a></p>

[Ver laboratorio 4.1 en YouTube](https://www.youtube.com/watch?v=BK4ySGambgE)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=585s"><img src="../../assets/frames/4.1-585.jpg" alt="Selección del sitio · 09:45" width="238"></a> | **[09:45 · Selección del sitio](https://www.youtube.com/watch?v=BK4ySGambgE&t=585s)**<br>Apache necesita escuchar en el puerto del sitio. ServerName identifica el nombre solicitado y DocumentRoot señala el directorio que contiene su página. |
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=669s"><img src="../../assets/frames/4.1-669.jpg" alt="Respuesta en el navegador · 11:09" width="238"></a> | **[11:09 · Respuesta en el navegador](https://www.youtube.com/watch?v=BK4ySGambgE&t=669s)**<br>Se carga la página personalizada. Cambia el nombre y el puerto de la petición y compara el contenido con los dos archivos HTML de la práctica. |

## Validación

```bash
sudo httpd -S
curl -H 'Host: hola.test' http://127.0.0.1/
curl -H 'Host: estudiante.test' http://127.0.0.1:8080/
sudo journalctl -u httpd --since today
```
Ambos sitios deben mostrar sus contenidos separados y sus accesos registrarse de forma diferenciada.

### Interpretación de la comprobación

La directiva VirtualHost y el encabezado Host permiten determinar qué sitio debe atender cada solicitud. Comparar contenido y logs valida el enrutamiento, no solo la disponibilidad del proceso.

## Diagnóstico y resolución de problemas

Si Apache no inicia, comprueba virtualhosts.conf con apachectl configtest y revisa puertos en uso, SELinux y registros de httpd.

## Consideraciones de seguridad

No usar AllowOverride All sin necesidad. Mantener el servicio dentro de la red de laboratorio y aplicar TLS antes de exponer contenido sensible.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 4.2](../4.2-postfix-mail/README.md)
