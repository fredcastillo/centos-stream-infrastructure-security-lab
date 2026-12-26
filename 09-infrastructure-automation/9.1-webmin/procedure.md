# Procedimiento — Laboratorio 9.1

[Volver a la práctica](README.md) · [Módulo 09](../README.md)

**Entorno:** CentOS Stream 10; Webmin; navegador de administración y conexión de red controlada.

## 1. Instalar desde el repositorio oficial
Configura el repositorio de acuerdo con la [guía oficial de Webmin](https://webmin.com/download/). El proyecto publica un script de preparación del repositorio: descárgalo, revisa su contenido y valida su procedencia y las claves antes de ejecutarlo. No deshabilites GPG.
```bash
sudo dnf install wget
wget https://raw.githubusercontent.com/webmin/webmin/master/webmin-setup-repo.sh
less webmin-setup-repo.sh
sudo sh webmin-setup-repo.sh
sudo dnf makecache
sudo dnf install webmin
sudo systemctl enable --now webmin
sudo systemctl status webmin
```

## 2. Acceso seguro
Si el acceso es a través de una estación que no es la VM, utiliza un túnel de administración en vez de abrir el panel a toda la red:
```bash
ssh -L 10000:127.0.0.1:10000 fredlab@192.168.56.10
```
Abre https://127.0.0.1:10000 y valida el certificado del servidor; usa una cuenta administrativa autorizada.

## 3. Operaciones de la práctica
- System → Users and Groups: crear y eliminar una cuenta de ensayo.
- System → Bootup and Shutdown: revisar o reiniciar un servicio de prueba.
- Networking → Network Configuration: inspeccionar parámetros IPv4; modificar desde consola disponible.
- System → Software Packages: gestionar un paquete de demostración.
- Tools → File Manager: crear, editar y eliminar un archivo de ensayo.
- Dashboard: revisar CPU, memoria y almacenamiento.

## Comprobaciones

```bash
systemctl is-active webmin
sudo ss -lntp | grep ':10000'
sudo journalctl -u webmin --since today
```
Confirma acceso al panel y contrasta los cambios con herramientas de terminal como getent y systemctl.

## Seguridad y recuperación

Webmin puede administrar todo el servidor; restringir acceso, usar autenticación robusta y aplicar actualizaciones. No utilizar --nogpgcheck.

[Volver a la práctica](README.md)
