# Laboratorio 6.1 — Cifrado simétrico y asimétrico con GPG

[Inicio](../../README.md) · [Módulo 06](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Crear un par de claves y utilizar GnuPG para cifrar y descifrar archivos mediante claves públicas y frases de paso.

## Entorno

CentOS Stream 10; GnuPG 2; usuario de laboratorio; archivos sin información sensible.

## Implementación

GnuPG permite cifrado simétrico con frase de paso y asimétrico mediante pares de claves. La práctica compara ambos modos sobre archivos sin información sensible, descifra los resultados y comprueba que coinciden con sus originales.

### Secuencia de trabajo

1. Generar un par de claves de prueba y revisar su identificación sin exponer la clave privada.
2. Cifrar un archivo para un destinatario de prueba y recuperar el contenido usando la clave correspondiente.
3. Cifrar de forma simétrica con una frase de paso introducida localmente y comparar el texto recuperado.

### Consideraciones técnicas

En el cifrado asimétrico se utiliza la clave pública del destinatario y solo quien controla su clave privada correspondiente puede descifrar. En el simétrico es necesario proteger la frase de paso compartida. Nunca publicar claves privadas, frases de paso ni archivos con datos reales.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=f4hUnw686FI"><img src="https://i.ytimg.com/vi/f4hUnw686FI/hqdefault.jpg" alt="Video 6.1: Cifrado simétrico y asimétrico con GPG" width="420"></a></p>

[Ver laboratorio 6.1 en YouTube](https://www.youtube.com/watch?v=f4hUnw686FI)

## Validación

```bash
gpg2 --list-keys
cmp mensaje.txt mensaje-descifrado.txt
cmp simetrico.txt simetrico-descifrado.txt
```
Si cmp termina con código 0, los contenidos coinciden.

### Interpretación de la comprobación

cmp permite comprobar igualdad byte a byte entre el original y el contenido descifrado. El cifrado protege la confidencialidad; no implica por sí mismo una firma digital ni garantiza autoría.

## Diagnóstico y resolución de problemas

Si GPG no encuentra el destinatario, verifica el UID y la huella en el llavero. Asegúrate de descifrar el archivo con extensión .gpg.

## Consideraciones de seguridad

No compartir claves privadas, frases de paso, ni archivos de revocación. Validar la huella del destinatario y limitar permisos de archivos descifrados.

## Navegación

[Índice del módulo](../README.md) · [Siguiente: 6.2](../6.2-firewall-iptables/README.md)
