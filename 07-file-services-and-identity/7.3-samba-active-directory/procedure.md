# Procedimiento — Laboratorio 7.3

[Volver a la práctica](README.md) · [Módulo 07](../README.md)

**Entorno:** CentOS Stream 10; VM dedicada al controlador de dominio; cliente Windows compatible con unión a dominio; red aislada; hostname dc1.os3.test.

## 1. Preparar DNS, hostname y dependencias
```bash
sudo hostnamectl set-hostname dc1.os3.test
sudoedit /etc/hosts
```
Añade `192.168.56.10 dc1.os3.test dc1`, usando la IP del servidor. Prepara EPEL/CRB según corresponda a la distribución.
```bash
sudo dnf install dnf-plugins-core epel-release
sudo dnf config-manager --set-enabled crb
sudo dnf makecache
sudo dnf install wget tar gcc make python3-devel flex bison git keyutils-libs-devel libacl-devel libattr-devel libblkid-devel libxml2-devel libxslt-devel openldap-devel pam-devel popt-devel readline-devel zlib-devel systemd-devel lmdb-devel jansson-devel gpgme-devel libarchive-devel libicu-devel perl-ExtUtils-MakeMaker perl-Parse-Yapp rpcgen libtirpc-devel gnutls-devel python3-cryptography dbus-devel python3-markdown python3-dnspython cups-devel
```
Si el nombre de un paquete varía, consulta los requisitos de compilación de la versión elegida.

## 2. Compilar Samba
Empieza en la carpeta de la práctica 7.3 y conserva esta sesión de Bash para que `LAB_DIR` indique dónde está la unidad de systemd. El laboratorio usa Samba 4.21.1 como referencia de compilación. Obtén el tarball oficial y verifica su firma antes de extraerlo. Para otros entornos, utiliza una versión con mantenimiento de seguridad.
```bash
LAB_DIR="$PWD"
mkdir -p "$HOME/src"
cd "$HOME/src"
wget https://download.samba.org/pub/samba/stable/samba-4.21.1.tar.gz
tar -xzf samba-4.21.1.tar.gz
cd samba-4.21.1
./configure --prefix=/usr/local/samba --enable-fhs --with-systemd --with-ads --with-ldap
make -j"$(nproc)"
sudo make install
export PATH="/usr/local/samba/bin:/usr/local/samba/sbin:$PATH"
```

## 3. Aprovisionar el dominio
```bash
sudo /usr/local/samba/bin/samba-tool domain provision --use-rfc2307 --interactive
```
En el asistente, usa Realm OS3.TEST, dominio OS3, rol dc y SAMBA_INTERNAL como backend DNS. Define un reenviador DNS válido para tu red y una contraseña administrativa única mediante el prompt. Configura el resolver del DC y del cliente para consultar el propio servicio DNS del dominio.

## 4. Kerberos, arranque y firewall
Localiza el krb5.conf generado durante la provisión y copia el archivo después de respaldar la configuración existente. Las rutas exactas dependen del prefijo y de --enable-fhs.
```bash
sudo /usr/local/samba/sbin/smbd -b
sudo install -m 644 "$LAB_DIR/samba-ad-dc.service" /etc/systemd/system/samba-ad-dc.service
sudo systemctl daemon-reload
sudo systemctl enable --now samba-ad-dc
```
Abre DNS, Kerberos, LDAP, SMB y RPC únicamente para los clientes de dominio de la zona de laboratorio, usando los servicios y puertos descritos en la documentación de Samba AD DC. No deshabilites SELinux ni el firewall; consulta denegaciones y configura una política adecuada para el prefijo compilado.

## 5. Unir Windows y crear una cuenta
```bash
sudo /usr/local/samba/bin/samba-tool user create labuser
sudo dnf install krb5-workstation bind-utils
host -t SRV _ldap._tcp.os3.test 192.168.56.10
kinit Administrator@OS3.TEST
klist
```
En Windows, configura el DNS preferido con la IP del controlador, comprueba la resolución del dominio y abre sysdm.cpl. Une la máquina al dominio os3.test usando una cuenta autorizada. Reinicia y prueba el inicio de sesión con labuser.

En la sesión de Windows comprueba el usuario efectivo y la pertenencia al dominio.

```powershell
whoami
Get-CimInstance Win32_ComputerSystem | Select-Object Domain, PartOfDomain
```

## Comprobaciones

De vuelta en el controlador de dominio, consulta los registros de servicio y el ticket de la cuenta administradora.

```bash
systemctl status samba-ad-dc
host -t SRV _ldap._tcp.os3.test 192.168.56.10
host -t SRV _kerberos._tcp.os3.test 192.168.56.10
klist
sudo /usr/local/samba/bin/samba-tool user list
```
Comprueba DNS, obtención de ticket Kerberos y unión del cliente Windows desde la red privada.

## Seguridad y recuperación

Usar un dominio privado reservado, credenciales únicas, firewall limitado a clientes autorizados y SELinux activo. No instalar un DC de prueba en una red corporativa real.

[Volver a la práctica](README.md)
