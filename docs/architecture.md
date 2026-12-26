# Arquitectura de laboratorio

[Inicio](../README.md) · [Entorno](lab-environment.md) · [Competencias](skills-matrix.md)

Los diagramas representan escenarios independientes de las prácticas, no un único despliegue simultáneo. Las IP del segmento privado son valores de referencia.

## Entorno base

![Arquitectura base: consola, red privada, CentOS, clientes y nube](../assets/diagrams/lab-topology.png)

La máquina virtual CentOS Stream actúa como servidor o controlador de automatización. Los clientes Linux y Windows validan servicios y conectividad; el entorno cloud se aprovisiona únicamente durante el laboratorio de Terraform.

## Fundamentos y operación del sistema

![Preparación de la máquina virtual, red, identidad y permisos](../assets/diagrams/linux-foundation.png)

El sistema base se configura por capas: instalación, conectividad, administración de cuentas y permisos sobre archivos. Estas capacidades sustentan los servicios de los módulos siguientes. [Módulo 01](../01-linux-fundamentals/README.md)

![Gestión de software, planificación y almacenamiento persistente](../assets/diagrams/system-operations.png)

Las operaciones de administración se verifican mediante el historial de paquetes, registros de trabajos programados y comprobación de dispositivos, montajes y datos. [Módulo 02](../02-system-administration/README.md)

![Recuperación mediante consola, automatización local y OpenSSH](../assets/diagrams/boot-script-ssh.png)

La consola de la VM es la vía de acceso para recuperación autorizada; Bash produce artefactos locales y OpenSSH proporciona administración remota autenticada. [Módulo 03](../03-boot-scripting-and-ssh/README.md)

## Servicios de red

![Servicios web, relay SMTP y servicio IPP](../assets/diagrams/network-services.png)

Apache ofrece hosts virtuales HTTP. Postfix envía correo mediante un relay SMTP autenticado hacia el proveedor y CUPS gestiona impresiones y salida PDF. Los servicios se prueban de manera controlada.

## Resiliencia y alta disponibilidad

![Topología de IP virtual y dos nodos](../assets/diagrams/high-availability.png)

Los dos nodos se coordinan para transferir un recurso o una IP virtual. Rsync sincroniza archivos de forma independiente; no sustituye el control de quorum, fencing ni la consistencia de aplicaciones. Pacemaker y Keepalived constituyen escenarios de laboratorio separados.

## Controles defensivos

![Flujo de controles de red, autenticación y monitorización](../assets/diagrams/security-controls.png)

El firewall filtra conexiones; SSH y PAM/TOTP controlan autenticación; GPG demuestra protección de archivos y Snort observa tráfico autorizado. Usar alertas de conectividad no equivale a confirmar una intrusión.

## Archivos e identidad

![Clientes Linux y Windows, NFS, Samba y AD DC](../assets/diagrams/file-identity.png)

NFS y SMB ofrecen acceso compartido, mientras que el controlador Samba AD DC gestiona identidad, DNS y Kerberos. El servidor de archivos y el DC pueden ser máquinas virtuales distintas.

## Contenedores

![Host Docker, NGINX, Portainer y stack Compose](../assets/diagrams/containers.png)

El host ejecuta contenedores NGINX y Portainer, y una aplicación WordPress/MySQL en su propia red Compose. Los datos persisten en volúmenes. MySQL no se publica en el host.

## Infraestructura como código

![Controlador Ansible/Terraform y equipos gestionados](../assets/diagrams/automation.png)

Terraform gestiona recursos en DigitalOcean mediante su API; Ansible usa SSH hacia Linux y WinRM HTTPS hacia Windows. El inventario, las credenciales y el estado se gestionan por separado.

[Volver al repositorio](../README.md)
