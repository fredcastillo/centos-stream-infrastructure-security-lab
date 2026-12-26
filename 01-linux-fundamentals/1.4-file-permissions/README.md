# Laboratorio 1.4 — Gestión de permisos de archivos

[Inicio](../../README.md) · [Módulo 01](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Comprender permisos de lectura, escritura y ejecución y aplicarlos a archivos de prueba mediante notación octal y simbólica.

## Entorno

CentOS Stream 10; shell Bash; directorio de pruebas dentro de HOME.

## Implementación

Los permisos discrecionales de Linux describen quién puede leer, modificar y ejecutar un archivo. La práctica utiliza archivos de prueba, interpreta los modos rwx y aplica cambios tanto con notación octal como simbólica.

### Secuencia de trabajo

1. Crear un directorio y un archivo de prueba dentro del directorio personal.
2. Aplicar modos con chmod y comparar su representación numérica y simbólica.
3. Verificar las operaciones permitidas con el propietario y revisar propiedad y grupo antes de limpiar los archivos.

### Consideraciones técnicas

En directorios, el bit de ejecución permite atravesar el directorio; la lectura permite enumerar entradas. Por eso un archivo legible puede seguir siendo inaccesible si un directorio padre no permite el recorrido.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=HmwtwwEiyCc"><img src="https://i.ytimg.com/vi/HmwtwwEiyCc/hqdefault.jpg" alt="Video 1.4: Gestión de permisos de archivos" width="420"></a></p>

[Ver laboratorio 1.4 en YouTube](https://www.youtube.com/watch?v=HmwtwwEiyCc)

## Validación

```bash
stat -c '%A %a %U:%G %n' "$HOME/materia/estudiante.txt"
```
Ejecuta esta comprobación antes de la limpieza; los permisos deben coincidir con el último modo aplicado.

### Interpretación de la comprobación

Tras retirar la ejecución, `stat` debe mostrar `600` y `-rw-------`. Solo el propietario conserva lectura y escritura. Verifica también el usuario y el grupo del archivo antes de eliminarlo.

## Diagnóstico y resolución de problemas

Si el archivo no es legible, revisa los permisos de archivo y los directorios padre. Comprueba que trabajas con el propietario correcto.

## Consideraciones de seguridad

Aplicar mínimo privilegio. No usar 777 como solución genérica y no ejecutar borrados recursivos en rutas no verificadas.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 1.3](../1.3-users-and-groups/README.md)
