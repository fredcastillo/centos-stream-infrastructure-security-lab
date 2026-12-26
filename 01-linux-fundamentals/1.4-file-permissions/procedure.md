# Procedimiento — Laboratorio 1.4

[Volver a la práctica](README.md) · [Módulo 01](../README.md)

**Entorno:** CentOS Stream 10; shell Bash; directorio de pruebas dentro de HOME.

## 1. Crear y editar un archivo

Usa una cuenta de laboratorio con las dos rutas libres. Si ya existen `materia` o `materias2`, elige nombres nuevos en todos los pasos antes de continuar.

```bash
mkdir "$HOME/materia"
cd "$HOME/materia"
touch estudiante.txt
nano estudiante.txt
cat estudiante.txt
ls -l estudiante.txt
```

## 2. Modificar permisos
```bash
chmod 700 estudiante.txt
ls -l estudiante.txt
chmod 070 estudiante.txt
ls -l estudiante.txt
chmod 600 estudiante.txt
chmod u+x estudiante.txt
chmod u-x estudiante.txt
```
Los tres dígitos representan propietario, grupo y otros. El ejemplo 070 concede permisos al grupo, no al propietario; la última configuración permite al propietario leer y escribir.

## 3. Copiar el archivo y verificar su modo
```bash
cd "$HOME"
mkdir -p materias2
cp materia/estudiante.txt materias2/
ls -l materias2/
```

## Comprobaciones

```bash
stat -c '%A %a %U:%G %n' "$HOME/materia/estudiante.txt"
```
El original debe conservar el modo `600`. Compara con la copia antes de eliminar los archivos de prueba.

## 4. Limpieza

Ejecuta este bloque solo si creaste ambos archivos en la práctica.

```bash
cd "$HOME"
rm -i materias2/estudiante.txt
rmdir materias2
rm -i materia/estudiante.txt
rmdir materia
```

## Seguridad y recuperación

Aplicar mínimo privilegio. No usar 777 como solución genérica y no ejecutar borrados recursivos en rutas no verificadas.

[Volver a la práctica](README.md)
