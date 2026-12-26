<p align="center"><img src="../assets/banners/module-09.png" alt="Automatización de infraestructura" width="100%"></p>

# Módulo 09 — Automatización de infraestructura

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFke6K-hEZcWwntZbSIbV9uI9)

## Alcance

El último módulo une la administración interactiva y la automatización declarativa. Webmin facilita operaciones administrativas desde un panel web; Terraform describe y aprovisiona recursos cloud; Ansible utiliza un inventario para realizar tareas sobre equipos Linux y Windows mediante protocolos de administración remota.

El aprovisionamiento y la configuración se tratan como etapas diferentes. Terraform administra el ciclo de vida de los recursos del proveedor y su estado; Ansible prepara los sistemas ya disponibles, mediante órdenes puntuales o playbooks. Separar el inventario, las variables y los secretos del código permite repetir el despliegue con otros valores sin publicar credenciales.

**Tecnologías:** Webmin · Terraform · DigitalOcean · Ansible

**Competencia:** Construir infraestructura como código y automatizar configuraciones con inventarios, tareas declarativas y controles de acceso.

## Arquitectura y entorno

![Automatización de infraestructura](../assets/diagrams/automation.png)

*Flujo de administración: Terraform crea infraestructura mediante la API; Ansible configura nodos Linux y Windows mediante transportes autorizados.*

| Componente | Función |
|---|---|
| **Nodo de control** | CentOS Stream 10 con Webmin, Terraform y Ansible. |
| **Cloud** | API de DigitalOcean y VM Linux de referencia; clave pública, variables y estado local protegido. |
| **Nodos administrados** | Linux por SSH; Windows por WinRM HTTPS; cuentas dedicadas y certificados verificados. |
| **Automatización** | Inventario por grupos, módulos ad-hoc, colecciones y playbooks YAML. |

Se comienza con administración gráfica y se contrasta su resultado con comandos. Si se utiliza la VM de Terraform para los ejercicios de Ansible, se retira al terminar el último ejercicio. También se puede trabajar con una máquina Linux local. En las siguientes prácticas se prepara el inventario de Linux y Windows, se prueban los transportes, se ejecutan acciones acotadas y se formalizan tareas reproducibles mediante playbooks.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[9.1 · Instalación y administración con Webmin](9.1-webmin/README.md)** | Administrar usuarios, servicios, red, paquetes, archivos y recursos del sistema mediante un panel web de administración. |
| **[9.2 · Aprovisionamiento cloud con Terraform y DigitalOcean](9.2-terraform-digitalocean/README.md)** | Describir infraestructura como código, provisionar una VM en DigitalOcean y gestionar su ciclo de vida desde un controlador CentOS Stream. |
| **[9.3 · Ansible para administración Linux y Windows](9.3-ansible-linux-windows/README.md)** | Preparar un nodo de control Ansible con inventario de equipos Linux y Windows, utilizando SSH y WinRM sobre TLS. |
| **[9.4 · Comandos ad-hoc con Ansible](9.4-ansible-ad-hoc/README.md)** | Ejecutar acciones puntuales sobre grupos del inventario, incluida la copia de archivos en Windows y un reinicio controlado de un nodo Linux. |
| **[9.5 · Automatización reproducible con playbooks](9.5-ansible-playbooks/README.md)** | Definir tareas declarativas de Ansible para instalar Notepad++ en Windows y desplegar NGINX en Linux, observando el comportamiento idempotente. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 9.1 · Instalación y administración con Webmin

Webmin permite administrar sistemas Linux desde una interfaz web que refleja y modifica componentes del sistema. La práctica explora operaciones de usuarios, paquetes, servicios, archivos y recursos, contrastando resultados con las herramientas nativas.

**Flujo de implementación:**

1. Instalar Webmin desde un repositorio oficial con confianza de firmas y activar el servicio.
2. Establecer acceso desde una red de administración y revisar el certificado HTTPS.
3. Realizar operaciones sobre elementos desechables y contrastar los cambios desde la terminal.

**Qué se verifica:** Verificar que Webmin escucha en su puerto previsto, consultar sus registros y confirmar que la operación produjo el estado esperado en el sistema.

```bash
systemctl is-active webmin
sudo ss -lntp | grep ":10000"
```

[Documentación de la práctica](9.1-webmin/README.md) · [Procedimiento y comandos](9.1-webmin/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=RdbpW6LGKqE"><img src="https://i.ytimg.com/vi/RdbpW6LGKqE/hqdefault.jpg" alt="Demostración 9.1: Instalación y administración con Webmin" width="320"></a>
</p>

[Ver demostración de 9.1 en YouTube](https://www.youtube.com/watch?v=RdbpW6LGKqE)

### 9.2 · Aprovisionamiento cloud con Terraform y DigitalOcean

Terraform expresa una infraestructura deseada mediante recursos declarativos y conserva el estado que relaciona esos recursos con el proveedor cloud. La práctica prepara una VM Linux en DigitalOcean utilizando variables y clave pública, revisa el plan y retira los recursos al terminar.

**Flujo de implementación:**

1. Preparar Terraform y la clave pública del cliente, configurar variables y usar una credencial local.
2. Inicializar, validar y revisar el plan antes de aprovisionar la VM autorizada.
3. Comprobar salidas, estado y recursos en el proveedor; planificar la retirada al concluir.

**Qué se verifica:** Terraform validate comprueba la configuración, no la disponibilidad del proveedor. Una vez aplicado el plan autorizado, se comprueba el recurso registrado en el estado y en el panel; también se verifica su eliminación.

```bash
terraform validate
terraform state list
terraform output ip_address
```

[Documentación de la práctica](9.2-terraform-digitalocean/README.md) · [Procedimiento y comandos](9.2-terraform-digitalocean/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=g_h_LhFokVY&amp;t=725s"><img src="../assets/frames/9.2-725.jpg" alt="Plan de Terraform · 12:05" width="238"></a> | **[12:05 · Plan de Terraform](https://www.youtube.com/watch?v=g_h_LhFokVY&t=725s)**<br>Localiza el recurso que se propone crear, su región y su tamaño. Antes de aplicar, revisa también las reglas de acceso y el coste de mantener la VM. |
| <a href="https://www.youtube.com/watch?v=g_h_LhFokVY&amp;t=832s"><img src="../assets/frames/9.2-832.jpg" alt="Droplet en DigitalOcean · 13:52" width="238"></a> | **[13:52 · Droplet en DigitalOcean](https://www.youtube.com/watch?v=g_h_LhFokVY&t=832s)**<br>La máquina aparece en el panel. Compara su IP con la salida de Terraform y verifica que solo los recursos de esta práctica figuren en su estado. |

[Ver demostración de 9.2 en YouTube](https://www.youtube.com/watch?v=g_h_LhFokVY)

### 9.3 · Ansible para administración Linux y Windows

Ansible coordina nodos administrados desde un controlador Linux. El inventario agrupa equipos según su plataforma y define los parámetros de conexión; Linux usa SSH y Windows WinRM sobre HTTPS en este entorno.

**Flujo de implementación:**

1. Preparar el controlador, el usuario autorizado y el acceso SSH de los nodos Linux.
2. Configurar WinRM HTTPS en Windows con listener, firewall limitado y confianza de certificado.
3. Construir el inventario y probar cada grupo con su módulo de comprobación de conectividad.

**Qué se verifica:** ansible-inventory permite inspeccionar agrupación y nombres. El módulo ping de Ansible verifica comunicación y ejecución del módulo, no simplemente una respuesta ICMP.

```bash
ansible-inventory -i inventory.yml --graph
ansible linux -i inventory.yml -m ansible.builtin.ping
ansible win -i inventory.yml -m ansible.windows.win_ping --ask-vault-pass
```

[Documentación de la práctica](9.3-ansible-linux-windows/README.md) · [Procedimiento y comandos](9.3-ansible-linux-windows/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=gdBqUgYLKPw&amp;t=1330s"><img src="../assets/frames/9.3-1330.jpg" alt="Diagnóstico por sistema · 22:10" width="238"></a> | **[22:10 · Diagnóstico por sistema](https://www.youtube.com/watch?v=gdBqUgYLKPw&t=1330s)**<br>Linux responde y Windows requiere revisión. Separa las pruebas de SSH y WinRM para identificar qué transporte falla sin modificar el nodo que ya responde. |
| <a href="https://www.youtube.com/watch?v=gdBqUgYLKPw&amp;t=1487s"><img src="../assets/frames/9.3-1487.jpg" alt="Nueva prueba de Windows · 24:47" width="238"></a> | **[24:47 · Nueva prueba de Windows](https://www.youtube.com/watch?v=gdBqUgYLKPw&t=1487s)**<br>Tras revisar WinRM, se repite win_ping. Espera la respuesta de los segundos siguientes y comprueba a qué equipo corresponde el resultado pong. |

[Ver demostración de 9.3 en YouTube](https://www.youtube.com/watch?v=gdBqUgYLKPw)

### 9.4 · Comandos ad-hoc con Ansible

Los comandos ad-hoc son apropiados para tareas puntuales repetidas sobre un grupo de equipos. En el laboratorio se reutiliza el inventario, se copia un archivo de prueba a Windows y se ensaya un reinicio controlado de Linux.

**Flujo de implementación:**

1. Consultar qué equipos forman parte del grupo antes de actuar y comprobar conectividad.
2. Ejecutar la copia del archivo sobre Windows y validar el archivo de destino.
3. Reiniciar únicamente el nodo Linux autorizado y comprobar que vuelve a responder.

**Qué se verifica:** Una salida exitosa del módulo de copia debe contrastarse con el archivo de destino; tras un reinicio deben recuperarse conectividad y estado esperado. El grupo seleccionado define el alcance de la acción. Ejecuta esta comprobación desde la carpeta de la práctica 9.3, que contiene el inventario preparado.

```bash
ansible linux -i inventory.yml --list-hosts
ansible linux -i inventory.yml -m ansible.builtin.ping
```

[Documentación de la práctica](9.4-ansible-ad-hoc/README.md) · [Procedimiento y comandos](9.4-ansible-ad-hoc/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=CiafhkXcFE0"><img src="https://i.ytimg.com/vi/CiafhkXcFE0/hqdefault.jpg" alt="Demostración 9.4: Comandos ad-hoc con Ansible" width="320"></a>
</p>

[Ver demostración de 9.4 en YouTube](https://www.youtube.com/watch?v=CiafhkXcFE0)

### 9.5 · Automatización reproducible con playbooks

Los playbooks representan un conjunto de tareas estructuradas en YAML y aplicadas a grupos de inventario. La práctica incluye instalación de Notepad++ en Windows y despliegue de NGINX en Linux; los módulos declarativos permiten razonar sobre el estado deseado.

**Flujo de implementación:**

1. Revisar playbooks y colecciones requeridas, verificando sus hosts y tareas.
2. Ejecutar las tareas contra los grupos autorizados y comprobar el estado de los servicios o paquetes.
3. Repetir el playbook y comparar ok, changed y failed, identificando tareas que ya estaban satisfechas.

**Qué se verifica:** La idempotencia se observa cuando una ejecución posterior no necesita cambiar un recurso que ya cumple el estado solicitado. No todas las tareas ni módulos garantizan ese comportamiento.

```bash
ansible-playbook -i ../9.3-ansible-linux-windows/inventory.yml --syntax-check install-nginx.yml
```

[Documentación de la práctica](9.5-ansible-playbooks/README.md) · [Procedimiento y comandos](9.5-ansible-playbooks/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=407s"><img src="../assets/frames/9.5-407.jpg" alt="De la tarea al servicio · 06:47" width="238"></a> | **[06:47 · De la tarea al servicio](https://www.youtube.com/watch?v=qp6a0JnkQcQ&t=407s)**<br>Tras ejecutar el playbook, identifica la dirección del nodo Linux administrado. Comprueba el estado de NGINX en ese equipo antes de probarlo con el navegador. |
| <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=425s"><img src="../assets/frames/9.5-425.jpg" alt="Página de bienvenida de NGINX · 07:05" width="238"></a> | **[07:05 · Página de bienvenida de NGINX](https://www.youtube.com/watch?v=qp6a0JnkQcQ&t=425s)**<br>La respuesta HTTP muestra la página predeterminada. Para evaluar la idempotencia, repite el playbook sin alterar el nodo y comprueba si el contador changed queda en cero. |

[Ver demostración de 9.5 en YouTube](https://www.youtube.com/watch?v=qp6a0JnkQcQ)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Webmin** | Verificar puerto, servicio y resultado real de operaciones en el sistema. |
| **Terraform** | Revisar plan, estado y recursos del proveedor; confirmar limpieza al finalizar. |
| **Ansible** | Validar inventario y conectividad SSH/WinRM; comprobar el estado final de cada tarea y repetir el playbook cuando corresponda. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Error de aprovisionamiento** | Revisar alcance del token, región, imagen y costos; no guardar secretos o estado en Git. |
| **Equipo inaccesible** | Separar DNS/conectividad, confianza TLS/SSH y autorización de la cuenta. |
| **Cambios no deseados** | Comprobar inventario y grupos; usar revisión previa y limitar alcance de tareas con reinicios. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../08-containerization/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
