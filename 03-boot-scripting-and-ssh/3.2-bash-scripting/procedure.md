# Procedimiento — Laboratorio 3.2

[Volver a la práctica](README.md) · [Módulo 03](../README.md)

**Entorno:** CentOS Stream 10; Bash, tar e iproute; almacenamiento suficiente en un directorio distinto de la fuente.

## 1. Preparar los scripts incluidos
```bash
chmod +x backup-home.sh network-report.sh
bash -n backup-home.sh
bash -n network-report.sh
```

## 2. Ejecutar el respaldo
```bash
./backup-home.sh "$HOME" /var/tmp
```
El script recibe la ruta de origen y un destino fuera de esa ruta, crea un archivo tar.gz con fecha y comprueba que pueda listarse.

## 3. Generar un reporte de red
```bash
./network-report.sh
```
Introduce un nombre de archivo sencillo. El reporte registra las direcciones y rutas disponibles en la máquina. En una VM convencional basta una cuenta de usuario. Si alguna consulta de red falla, el script retira el archivo temporal. Un nombre ya utilizado conserva su informe original.

## Comprobaciones

```bash
ls -lh /var/tmp/backup-*.tar.gz
ls -l "$HOME"/network-reports/
```
Confirma que el archivo comprimido puede listarse con tar -tzf y que el reporte contiene interfaces y rutas.

## Seguridad y recuperación

No incluir datos sensibles en reportes publicados; proteger los respaldos y almacenarlos fuera de la carpeta que se respalda.

[Volver a la práctica](README.md)
