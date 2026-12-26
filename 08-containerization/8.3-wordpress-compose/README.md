# Laboratorio 8.3 — WordPress con Docker Compose

[Inicio](../../README.md) · [Módulo 08](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Definir una aplicación de dos servicios mediante Docker Compose, conectando WordPress a MySQL y gestionando volúmenes persistentes.

## Entorno

CentOS Stream 10; Docker Compose v2; puerto local 8080 disponible; contraseñas únicas para la base de datos.

## Implementación

Docker Compose describe la aplicación WordPress y su dependencia de MySQL mediante servicios, variables de entorno, redes y volúmenes. El servicio web utiliza el nombre del servicio de base de datos dentro de la red del proyecto, sin necesidad de publicar externamente MySQL.

### Secuencia de trabajo

1. Preparar compose.yaml y copiar el ejemplo de variables a un archivo .env local no versionado.
2. Levantar los servicios, comprobar sus estados y completar el asistente de WordPress con datos de prueba.
3. Reiniciar la aplicación y verificar que la información persiste mientras los volúmenes se conservan.

### Consideraciones técnicas

Los volúmenes de WordPress y MySQL tienen ciclos de vida propios. Cambiar las variables de arranque no garantiza que una base de datos ya inicializada cambie automáticamente su contraseña; la rotación requiere coordinar el usuario real de la base de datos y la aplicación.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [compose.yaml](compose.yaml)
- [.env.example](.env.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=G4ixgiBn9lA"><img src="https://i.ytimg.com/vi/G4ixgiBn9lA/hqdefault.jpg" alt="Video 8.3: WordPress con Docker Compose" width="420"></a></p>

[Ver laboratorio 8.3 en YouTube](https://www.youtube.com/watch?v=G4ixgiBn9lA)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=368s"><img src="../../assets/frames/8.3-368.jpg" alt="Asistente de WordPress · 06:08" width="238"></a> | **[06:08 · Asistente de WordPress](https://www.youtube.com/watch?v=G4ixgiBn9lA&t=368s)**<br>La pantalla de idioma indica que el sitio responde. Continúa la instalación y comprueba el acceso a MySQL antes de dar por terminado el despliegue. |
| <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=460s"><img src="../../assets/frames/8.3-460.jpg" alt="Escritorio de administración · 07:40" width="238"></a> | **[07:40 · Escritorio de administración](https://www.youtube.com/watch?v=G4ixgiBn9lA&t=460s)**<br>El escritorio ya está disponible. Guarda un borrador y vuelve a crear los contenedores conservando los volúmenes para probar la persistencia del sitio. |

## Validación

```bash
sudo docker compose ps
curl -I http://127.0.0.1:8080/
sudo docker volume ls
```
Verifica que WordPress alcanza MySQL y que los datos se mantienen con un reinicio del entorno.

### Interpretación de la comprobación

Compose ps muestra el estado de los servicios, pero la comprobación funcional requiere abrir WordPress y verificar conexión y persistencia. No utilizar down -v si se quieren conservar los datos.

## Diagnóstico y resolución de problemas

Si WordPress muestra un error de base de datos, revisa el estado de db y sus credenciales coordinadas; los cambios de .env no rotan automáticamente credenciales de volúmenes existentes.

## Consideraciones de seguridad

No guardar .env en Git, no publicar MySQL, usar HTTPS si hay acceso externo y mantener copias de los volúmenes.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 8.2](../8.2-portainer/README.md)
