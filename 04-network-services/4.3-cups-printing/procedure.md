# Procedimiento — Laboratorio 4.3

[Volver a la práctica](README.md) · [Módulo 04](../README.md)

**Entorno:** CentOS Stream 10; CUPS; CUPS-PDF disponible o código fuente verificado; cliente de impresión privado.

## 1. Instalar el servidor
```bash
sudo dnf install cups
sudo systemctl enable --now cups
systemctl status cups
lpstat -t
```

## 2. Preparar CUPS-PDF
Comprueba primero si el paquete CUPS-PDF está disponible en los repositorios aprobados. El ejercicio original utiliza CUPS-PDF 3.0.1. Para compilarlo, instala las herramientas y dependencias, descarga el archivo desde el proyecto oficial, valida su origen y extrae el código en un directorio de trabajo.
```bash
sudo dnf group install "Development Tools"
sudo dnf install cups-devel ghostscript
cd cups-pdf-3.0.1/src
gcc -O2 cups-pdf.c -o cups-pdf -lcups
sudo install -o root -g root -m 700 cups-pdf /usr/lib/cups/backend/cups-pdf
cd ../extra
sudo install -m 644 cups-pdf.conf /etc/cups/cups-pdf.conf
sudo install -m 644 CUPS-PDF_opt.ppd /usr/share/cups/model/CUPS-PDF_opt.ppd
```

## 3. Revisar directorios y contextos
```bash
sudo install -d -o lp -g lp -m 750 /var/spool/cups-pdf
sudo restorecon -RF /var/spool/cups-pdf
ls -Zd /var/spool/cups-pdf
sudo systemctl restart cups
lpinfo -v
```
Configura la impresora virtual desde http://localhost:631/admin o lpadmin, seleccionando el backend y el PPD correspondiente. Define el directorio de salida del PDF y permite solamente los usuarios o grupos que lo necesitan.

## Comprobaciones

```bash
lpstat -t
systemctl is-active cups
sudo journalctl -u cups --since today
```
Envía un documento de prueba a la cola virtual y comprueba que se genera un PDF donde se ha configurado.

## Seguridad y recuperación

No asignar permisos globales de escritura al spool. Mantener IPP limitado al segmento autorizado y revisar archivos PDF que puedan contener datos personales.

[Volver a la práctica](README.md)
