# Laboratorio 4.3 — Servidor de impresión CUPS

[Inicio](../../README.md) · [Módulo 04](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Administrar un servicio de impresión Linux y una impresora virtual PDF, incluyendo permisos, backend y colas de impresión.

## Entorno

CentOS Stream 10; CUPS; CUPS-PDF disponible o código fuente verificado; cliente de impresión privado.

## Implementación

CUPS recibe solicitudes de impresión por medio de colas y delega el procesamiento a un backend. En esta práctica, una impresora virtual CUPS-PDF convierte un documento de prueba en un archivo PDF, lo que permite observar el resultado sin impresora física.

### Secuencia de trabajo

1. Instalar CUPS y activar el servicio de impresión dentro del segmento autorizado.
2. Preparar el backend PDF, crear la cola y verificar el directorio de salida.
3. Enviar un documento ficticio, consultar el estado de la cola y comprobar el PDF resultante.

### Consideraciones técnicas

IPP permite consultar y enviar trabajos al servidor, pero la conversión depende del backend y sus permisos. Una cola disponible no implica que el backend pueda escribir el fichero de salida; se revisan logs y contextos SELinux.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=rv1Zas8qiU8"><img src="https://i.ytimg.com/vi/rv1Zas8qiU8/hqdefault.jpg" alt="Video 4.3: Servidor de impresión CUPS" width="420"></a></p>

[Ver laboratorio 4.3 en YouTube](https://www.youtube.com/watch?v=rv1Zas8qiU8)

## Validación

```bash
lpstat -t
systemctl is-active cups
sudo journalctl -u cups --since today
```
Envía un documento de prueba a la cola virtual y comprueba que se genera un PDF donde se ha configurado.

### Interpretación de la comprobación

La cola permite distinguir trabajos que están pendientes o han fallado de los ya procesados. Comprobar el PDF en su directorio aporta una evidencia funcional adicional.

## Diagnóstico y resolución de problemas

Si no aparece el backend, revisa la compilación y permisos del ejecutable. Si se deniega la escritura, consulta registros y contextos SELinux.

## Consideraciones de seguridad

No asignar permisos globales de escritura al spool. Mantener IPP limitado al segmento autorizado y revisar archivos PDF que puedan contener datos personales.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 4.2](../4.2-postfix-mail/README.md)
