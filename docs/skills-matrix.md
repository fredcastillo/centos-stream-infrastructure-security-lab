# Matriz de competencias

[Inicio](../README.md) · [Arquitectura](architecture.md)

El mapa relaciona el trabajo práctico con capacidades técnicas y criterios observables.

## 01 · Administración Linux

**CentOS Stream · NetworkManager · Bash**

Construir una base Linux administrable, comprender el acceso y aplicar privilegios mínimos.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [1.1 · Instalación de CentOS Stream](../01-linux-fundamentals/1.1-centos-installation/README.md) | Preparar una máquina virtual CentOS Stream 10 desde la imagen de instalación y establecer una base operativa para los laboratorios posteriores. |
| [1.2 · Configuración de parámetros de red](../01-linux-fundamentals/1.2-network-configuration/README.md) | Configurar una dirección IPv4 estática y restablecer DHCP mediante NetworkManager, interpretando los parámetros de red y validando la conectividad. |
| [1.3 · Gestión de usuarios y grupos](../01-linux-fundamentals/1.3-users-and-groups/README.md) | Administrar cuentas locales, grupos suplementarios y elevación controlada de privilegios en Linux. |
| [1.4 · Gestión de permisos de archivos](../01-linux-fundamentals/1.4-file-permissions/README.md) | Comprender permisos de lectura, escritura y ejecución y aplicarlos a archivos de prueba mediante notación octal y simbólica. |

## 02 · Operaciones y almacenamiento

**DNF · Cron · at · EXT4**

Automatizar operaciones recurrentes y administrar el almacenamiento de forma controlada.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [2.1 · Gestión de repositorios y herramientas](../02-system-administration/2.1-packages-and-repositories/README.md) | Administrar paquetes RPM con DNF y explorar herramientas de monitorización de recursos como Bashtop. |
| [2.2 · Administración de tareas programadas](../02-system-administration/2.2-scheduled-tasks/README.md) | Programar tareas recurrentes mediante cron y ejecuciones únicas mediante at, incluyendo mantenimiento y reinicios de laboratorio. |
| [2.3 · Particiones, sistemas de archivos y montajes](../02-system-administration/2.3-storage-and-mounts/README.md) | Crear una partición EXT4 sobre un disco virtual adicional, montar el sistema de archivos y comprobar el contenido desde diferentes puntos de montaje. |

## 03 · Scripting y administración remota

**GRUB · Bash · OpenSSH**

Recuperar y administrar sistemas en entornos propios, automatizando tareas con scripts verificables.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [3.1 · GRUB y recuperación de acceso administrativo](../03-boot-scripting-and-ssh/3.1-grub-root-recovery/README.md) | Configurar el menú GRUB y comprender el procedimiento de recuperación administrativa desde la consola de una máquina virtual propia. |
| [3.2 · Bash scripting](../03-boot-scripting-and-ssh/3.2-bash-scripting/README.md) | Automatizar la creación de copias comprimidas del directorio personal y la generación de reportes de red mediante scripts Bash. |
| [3.3 · Administración remota con OpenSSH](../03-boot-scripting-and-ssh/3.3-openssh/README.md) | Instalar OpenSSH, establecer una sesión remota desde Windows y habilitar autenticación por clave pública para la administración del servidor. |

## 04 · Servicios de red

**Apache HTTPD · Postfix · CUPS**

Desplegar servicios Linux, controlar sus dependencias, registros, permisos y exposición de red.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [4.1 · Servidor HTTP Apache y hosts virtuales](../04-network-services/4.1-apache-httpd/README.md) | Desplegar dos sitios web independientes sobre Apache, utilizando diferentes nombres y puertos con registros por virtual host. |
| [4.2 · Servidor de correo Postfix](../04-network-services/4.2-postfix-mail/README.md) | Configurar Postfix como servicio de correo local y relay SMTP autenticado, utilizando Maildir y transporte TLS hacia un proveedor externo. |
| [4.3 · Servidor de impresión CUPS](../04-network-services/4.3-cups-printing/README.md) | Administrar un servicio de impresión Linux y una impresora virtual PDF, incluyendo permisos, backend y colas de impresión. |

## 05 · Resiliencia e infraestructura

**Rsync · Pacemaker · Corosync · Keepalived**

Diseñar continuidad de servicio, comprender failover, clústeres y sincronización diferenciando disponibilidad de respaldo.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [5.1 · Sincronización de carpetas con Rsync](../05-high-availability/5.1-rsync-sync/README.md) | Sincronizar archivos entre dos servidores Linux mediante SSH y automatizar la réplica con una tarea cron. |
| [5.2 · Clúster con Pacemaker y Corosync](../05-high-availability/5.2-pacemaker-cluster/README.md) | Configurar un clúster de dos nodos administrado con pcs y utilizar un recurso IPaddr2 para una dirección IP virtual. |
| [5.3 · Alta disponibilidad HTTP con Keepalived](../05-high-availability/5.3-keepalived-http/README.md) | Implementar un servicio HTTP redundante mediante una IP flotante administrada por VRRP y observar una transición entre nodo primario y secundario. |

## 06 · Ciberseguridad

**GPG · firewalld · Snort · PAM/TOTP**

Integrar controles preventivos, controles de acceso y detección en servidores Linux.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [6.1 · Cifrado simétrico y asimétrico con GPG](../06-linux-security/6.1-gpg-encryption/README.md) | Crear un par de claves y utilizar GnuPG para cifrar y descifrar archivos mediante claves públicas y frases de paso. |
| [6.2 · Filtrado de puertos con iptables y firewalld](../06-linux-security/6.2-firewall-iptables/README.md) | Observar el efecto de reglas de filtrado sobre servicios HTTP, FTP y SSH en una red privada de laboratorio. |
| [6.3 · Instalación y configuración de Snort 3](../06-linux-security/6.3-snort-ids/README.md) | Compilar Snort 3 y sus componentes de adquisición, establecer reglas locales y observar alertas sobre tráfico generado en una red propia. |
| [6.4 · Autenticación de dos factores con Google Authenticator](../06-linux-security/6.4-ssh-two-factor/README.md) | Integrar autenticación TOTP en el acceso SSH mediante PAM y Google Authenticator. |

## 07 · Identidad y servicios de archivos

**NFS · SMB · Samba AD DC · Kerberos**

Implementar interoperabilidad, acceso a datos y autenticación centralizada mediante DNS y Kerberos.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [7.1 · Compartición de archivos con NFS](../07-file-services-and-identity/7.1-nfs-file-sharing/README.md) | Exportar un directorio de un servidor Linux, montarlo desde un cliente y configurar un montaje persistente con permisos controlados. |
| [7.2 · Servidor de archivos Samba para Windows](../07-file-services-and-identity/7.2-samba-file-server/README.md) | Configurar un recurso SMB accesible desde Linux y Windows mediante usuarios autenticados y permisos de grupo. |
| [7.3 · Controlador de dominio con Samba AD DC](../07-file-services-and-identity/7.3-samba-active-directory/README.md) | Aprovisionar un dominio Active Directory compatible con un cliente Windows mediante Samba, DNS y Kerberos. |

## 08 · Contenedores y DevOps

**Docker · Portainer · Compose · WordPress**

Modelar aplicaciones y sus dependencias mediante imágenes, redes, volúmenes y configuración declarativa.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [8.1 · Instalación y configuración de Docker](../08-containerization/8.1-docker-engine/README.md) | Instalar Docker Engine desde el repositorio oficial, validar el runtime y desplegar un servidor NGINX con contenido persistente. |
| [8.2 · Administración de contenedores con Portainer](../08-containerization/8.2-portainer/README.md) | Desplegar Portainer CE con almacenamiento persistente y utilizar la interfaz de administración para controlar contenedores del entorno Docker. |
| [8.3 · WordPress con Docker Compose](../08-containerization/8.3-wordpress-compose/README.md) | Definir una aplicación de dos servicios mediante Docker Compose, conectando WordPress a MySQL y gestionando volúmenes persistentes. |

## 09 · Cloud e IaC

**Webmin · Terraform · DigitalOcean · Ansible**

Construir infraestructura como código y automatizar configuraciones con inventarios, tareas declarativas y controles de acceso.

| Evidencia técnica | Competencia aplicada |
|---|---|
| [9.1 · Instalación y administración con Webmin](../09-infrastructure-automation/9.1-webmin/README.md) | Administrar usuarios, servicios, red, paquetes, archivos y recursos del sistema mediante un panel web de administración. |
| [9.2 · Aprovisionamiento cloud con Terraform y DigitalOcean](../09-infrastructure-automation/9.2-terraform-digitalocean/README.md) | Describir infraestructura como código, provisionar una VM en DigitalOcean y gestionar su ciclo de vida desde un controlador CentOS Stream. |
| [9.3 · Ansible para administración Linux y Windows](../09-infrastructure-automation/9.3-ansible-linux-windows/README.md) | Preparar un nodo de control Ansible con inventario de equipos Linux y Windows, utilizando SSH y WinRM sobre TLS. |
| [9.4 · Comandos ad-hoc con Ansible](../09-infrastructure-automation/9.4-ansible-ad-hoc/README.md) | Ejecutar acciones puntuales sobre grupos del inventario, incluida la copia de archivos en Windows y un reinicio controlado de un nodo Linux. |
| [9.5 · Automatización reproducible con playbooks](../09-infrastructure-automation/9.5-ansible-playbooks/README.md) | Definir tareas declarativas de Ansible para instalar Notepad++ en Windows y desplegar NGINX en Linux, observando el comportamiento idempotente. |
