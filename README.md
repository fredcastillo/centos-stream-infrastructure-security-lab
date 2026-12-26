<p align="center">
  <img src="assets/banners/centos-stream-lab.png" alt="CentOS Stream 10 — Infrastructure, Security & Automation Lab" width="100%">
</p>

# CentOS Stream 10 — Infrastructure, Security & Automation Lab

<p align="center">
  <img src="https://img.shields.io/badge/CentOS%20Stream-10-932279?style=flat-square&amp;logo=centos&amp;logoColor=white" alt="CentOS Stream 10">
  <img src="https://img.shields.io/badge/Linux-Administration-1F6FEB?style=flat-square&amp;logo=linux&amp;logoColor=white" alt="Linux administration">
  <img src="https://img.shields.io/badge/Security-Engineering-238636?style=flat-square" alt="Security engineering">
  <img src="https://img.shields.io/badge/Docker-Containers-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Terraform-IaC-7B42BC?style=flat-square&amp;logo=terraform&amp;logoColor=white" alt="Terraform">
  <img src="https://img.shields.io/badge/Ansible-Automation-EE0000?style=flat-square&amp;logo=ansible&amp;logoColor=white" alt="Ansible">
</p>

<p align="center"><strong>9 módulos · 31 prácticas · Linux • Infrastructure • Security • Automation</strong></p>

<p align="center">Español | <a href='README-EN.md'>English</a></p>

<p align="center">
<a href="#módulos">Módulos</a> ·
<a href="docs/architecture.md">Arquitectura</a> ·
<a href="docs/video-index.md">Demostraciones</a> ·
<a href="docs/skills-matrix.md">Competencias</a>
</p>


## Descripción general

Colección de laboratorios prácticos de administración Linux, ingeniería de infraestructura, controles de seguridad, contenedores y automatización. La plataforma principal de trabajo es **CentOS Stream 10**; los sistemas cliente y los escenarios específicos se detallan por práctica.

Los ejercicios se desarrollaron durante la asignatura **Sistemas Operativos III**, impartida por **Adrián Alcántara** (septiembre–diciembre de 2025). El proyecto conecta la configuración base del sistema con los servicios de red, identidad, alta disponibilidad, detección y automatización cloud. Las demostraciones y el material técnico constituyen la evidencia de las prácticas académicas; los procedimientos sirven como referencia reutilizable para entornos controlados.

## Objetivos técnicos

- Implementar y administrar sistemas Linux: red, paquetes, cuentas, permisos y almacenamiento.
- Desplegar y diagnosticar servicios de red, archivos compartidos, identidad centralizada y servicios resilientes.
- Aplicar criptografía, control de acceso, políticas de firewall y detección de intrusiones.
- Gestionar contenedores, almacenamiento persistente, aplicaciones multiservicio e infraestructura como código.
- Aprovisionar y configurar equipos Linux y Windows autorizados mediante Terraform y Ansible.

## Flujo técnico


<p align="center">
  <img src="assets/animations/lab-workflow.gif" alt="Build → Configure → Secure → Observe → Automate · Nine-module learning path" width="100%">
</p>


## Módulos

| Módulo | Enfoque técnico | Prácticas | Demostración |
|---|---|:---:|:---:|
| **01 · [Fundamentos de Linux](01-linux-fundamentals/README.md)** | Instalación del sistema, configuración de red, gestión de cuentas locales y control de permisos. | 4 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkcg571uRDiit8nFJ2XUCwsV) |
| **02 · [Administración del sistema](02-system-administration/README.md)** | Mantenimiento de paquetes, tareas programadas, particionado y montaje de sistemas de archivos. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkeH-Nl3_8SbffqiOYtrqfEC) |
| **03 · [Arranque, scripting y acceso remoto](03-boot-scripting-and-ssh/README.md)** | Configuración del arranque, recuperación autorizada, automatización Bash y acceso remoto mediante claves SSH. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkfijP1ne8EsCpUZM9LPo_3p) |
| **04 · [Servicios de infraestructura](04-network-services/README.md)** | Servidores web con virtual hosts, correo SMTP autenticado y servicios de impresión PDF. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkcQWZ_ZMTtESQ2QqZ1CgviA) |
| **05 · [Sincronización y alta disponibilidad](05-high-availability/README.md)** | Sincronización remota, clúster de dos nodos y transferencia de IP virtual para servicios HTTP. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkf_kRKhNR8grbcSG5IFYqsI) |
| **06 · [Seguridad en Linux](06-linux-security/README.md)** | Cifrado, filtrado de red, detección de intrusiones y autenticación multifactor. | 4 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkdcvqGz76Eh5693S3d5dEwT) |
| **07 · [Servicios de archivos e identidad](07-file-services-and-identity/README.md)** | Compartición entre Linux y Windows, permisos de recursos compartidos y servicios de dominio compatibles con Active Directory. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkfjfFPXQnE1xbM9cxrzswSm) |
| **08 · [Contenedores y aplicaciones](08-containerization/README.md)** | Ciclo de vida de contenedores, gestión visual y despliegue de una aplicación de múltiples servicios con persistencia. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkegVsJYqXlf8dI0HRU8XLXj) |
| **09 · [Automatización de infraestructura](09-infrastructure-automation/README.md)** | Administración centralizada, aprovisionamiento cloud e inventarios y playbooks para Linux y Windows. | 5 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFke6K-hEZcWwntZbSIbV9uI9) |

## Arquitectura y entorno

![Topología de referencia del laboratorio](assets/diagrams/lab-topology.png)

Los escenarios utilizan redes virtuales aisladas con servidores Linux, un cliente Windows y, cuando corresponde, una VM cloud. Las direcciones y nombres son ejemplos, no un inventario de producción. Los diagramas distinguen flujos de servicios Linux, nodos de alta disponibilidad, servicios de archivos e identidad, contenedores, detección y automatización.

- [Entorno y requisitos de laboratorio](docs/lab-environment.md)
- [Diagramas y relaciones de infraestructura](docs/architecture.md)

## Demostraciones y evidencias

El [catálogo audiovisual](docs/video-index.md) reúne 30 demostraciones. En los nueve módulos encontrarás 24 vistas previas de la barra de tiempo de YouTube, seleccionadas de 12 grabaciones. Abre una imagen para ver ese momento a tamaño completo. Las guías utilizan direcciones y cuentas de ejemplo.

| Apache · 11:09 | WordPress · 07:40 | NGINX · 07:05 |
|:---:|:---:|:---:|
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=669s"><img src="assets/frames/4.1-669.jpg" alt="Respuesta en el navegador · 11:09" width="238"></a> | <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=460s"><img src="assets/frames/8.3-460.jpg" alt="Escritorio de administración · 07:40" width="238"></a> | <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=425s"><img src="assets/frames/9.5-425.jpg" alt="Página de bienvenida de NGINX · 07:05" width="238"></a> |
| [4.1 · Virtual hosts](04-network-services/4.1-apache-httpd/README.md) | [8.3 · Docker Compose](08-containerization/8.3-wordpress-compose/README.md) | [9.5 · Ansible](09-infrastructure-automation/9.5-ansible-playbooks/README.md) |

## Evaluación y competencias

El recorrido demuestra la amplitud del trabajo práctico: desde el sistema operativo hasta el despliegue de servicios, resiliencia, identidad, controles defensivos y automatización de infraestructura. Los criterios de validación se basan en comprobaciones observables. La [matriz de competencias](docs/skills-matrix.md) relaciona las tecnologías con las prácticas y las evidencias correspondientes.

## Cómo utilizar este repositorio

1. Consulta la [guía de entorno](docs/lab-environment.md) para saber qué prácticas comparten recursos y cuáles requieren máquinas separadas.
2. Lee la descripción de la práctica y accede a su procedimiento.
3. Adapta las IP, nombres de host y credenciales a tu entorno autorizado.
4. Ejecuta las acciones únicamente en el laboratorio previsto; verifica los resultados.
5. Conserva snapshots y revisa las indicaciones de recuperación antes de cambios que afecten datos o conectividad.

## Validación del repositorio

Ejecuta `python3 tools/check_repository.py` para verificar la estructura de los módulos, las referencias locales, las marcas de tiempo y la correspondencia de cada imagen con su práctica y video. El workflow de GitHub Actions automatiza esta revisión documental.

## Consideraciones de seguridad

Este proyecto se desarrolla en entornos de práctica controlados; no representa una infraestructura de producción endurecida. Mantén los servicios administrativos fuera de redes no confiables. Utiliza credenciales locales, mínimo privilegio y certificados verificados. Consulta [seguridad](SECURITY.md) y [referencias técnicas](docs/references.md).

## Proyecto relacionado

[Windows Server 2025 Security Lab](https://github.com/fredcastillo/windows-server-2025-security-lab) — infraestructura empresarial Windows, identidad y seguridad.

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
