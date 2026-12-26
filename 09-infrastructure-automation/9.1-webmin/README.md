# Laboratorio 9.1 — Instalación y administración con Webmin

[Inicio](../../README.md) · [Módulo 09](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Administrar usuarios, servicios, red, paquetes, archivos y recursos del sistema mediante un panel web de administración.

## Entorno

CentOS Stream 10; Webmin; navegador de administración y conexión de red controlada.

## Implementación

Webmin permite administrar sistemas Linux desde una interfaz web que refleja y modifica componentes del sistema. La práctica explora operaciones de usuarios, paquetes, servicios, archivos y recursos, contrastando resultados con las herramientas nativas.

### Secuencia de trabajo

1. Instalar Webmin desde un repositorio oficial con confianza de firmas y activar el servicio.
2. Establecer acceso desde una red de administración y revisar el certificado HTTPS.
3. Realizar operaciones sobre elementos desechables y contrastar los cambios desde la terminal.

### Consideraciones técnicas

Un panel es una vía administrativa, no una nueva frontera de seguridad independiente. Las acciones tienen efecto sobre el sistema operativo; hay que restringir su alcance, conservar cuentas y permisos adecuados y no sustituir la validación TLS por una excepción permanente.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=RdbpW6LGKqE"><img src="https://i.ytimg.com/vi/RdbpW6LGKqE/hqdefault.jpg" alt="Video 9.1: Instalación y administración con Webmin" width="420"></a></p>

[Ver laboratorio 9.1 en YouTube](https://www.youtube.com/watch?v=RdbpW6LGKqE)

## Validación

```bash
systemctl is-active webmin
sudo ss -lntp | grep ':10000'
sudo journalctl -u webmin --since today
```
Confirma acceso al panel y contrasta los cambios con herramientas de terminal como getent y systemctl.

### Interpretación de la comprobación

Verificar que Webmin escucha en su puerto previsto, consultar sus registros y confirmar que la operación produjo el estado esperado en el sistema.

## Diagnóstico y resolución de problemas

Ante un fallo de instalación, revisa configuración de repositorio y firma. Ante un problema de acceso, comprueba el servicio, el puerto y la confianza TLS.

## Consideraciones de seguridad

Webmin puede administrar todo el servidor; restringir acceso, usar autenticación robusta y aplicar actualizaciones. No utilizar --nogpgcheck.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 9.2](../9.2-terraform-digitalocean/README.md)
