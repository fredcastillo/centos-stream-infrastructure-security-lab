# Procedimiento — Laboratorio 2.1

[Volver a la práctica](README.md) · [Módulo 02](../README.md)

**Entorno:** CentOS Stream 10; repositorios oficiales accesibles; conexión de red y permisos administrativos.

## 1. Inspeccionar y actualizar
```bash
sudo dnf check-update
sudo dnf upgrade
dnf repolist
dnf repolist --all
dnf search bashtop
```

## 2. Explorar Bashtop
Si el paquete no existe en los repositorios habilitados, consulta el proyecto original antes de instalarlo desde código fuente. Trabaja en el directorio del usuario y revisa sus requisitos.
```bash
sudo dnf install git
mkdir -p "$HOME/src"
cd "$HOME/src"
git clone https://github.com/aristocratos/bashtop.git
cd bashtop
less README.md
less Makefile
```
Una vez revisado el código y las dependencias de la versión elegida, el [proyecto Bashtop](https://github.com/aristocratos/bashtop) indica la instalación manual mediante:
```bash
sudo dnf install make bash coreutils
sudo make install
bashtop
```
Sal del monitor antes de desinstalarlo con `sudo make uninstall` desde el mismo directorio de código. Una alternativa disponible en repositorios puede ser btop.

## 3. Limpiar caché y dependencias
```bash
sudo dnf clean all
sudo dnf makecache
sudo dnf autoremove
```
Revisa la lista de paquetes que DNF propone eliminar antes de confirmar.

## Comprobaciones

```bash
dnf repolist
dnf list --installed
dnf history info last
```
Comprueba que los repositorios esperados estén activos y que las operaciones de paquetes hayan finalizado sin errores.

## Seguridad y recuperación

Mantener firmas GPG habilitadas y validar la procedencia de repositorios externos. No ejecutar scripts descargados sin revisarlos.

[Volver a la práctica](README.md)
