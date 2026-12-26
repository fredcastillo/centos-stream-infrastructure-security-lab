<p align="center"><img src="../assets/banners/module-03.png" alt="Arranque, scripting y acceso remoto" width="100%"></p>

# Módulo 03 — Arranque, scripting y acceso remoto

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkfijP1ne8EsCpUZM9LPo_3p)

## Alcance

El módulo explora tres mecanismos complementarios de operación: control del arranque y recuperación autorizada, automatización local con Bash y administración remota por OpenSSH. Son herramientas que permiten comprender no solo cómo se usa Linux cuando funciona, sino también cómo se verifica y recupera el acceso cuando cambia su estado.

GRUB interviene antes del inicio normal del sistema, Bash permite automatizar acciones una vez iniciada la sesión y SSH conecta un cliente remoto al servidor. Separar estas capas es importante: la recuperación requiere acceso a la consola y autorización del propietario, mientras que la operación remota depende de red, identidad y confianza criptográfica.

**Tecnologías:** GRUB · Bash · OpenSSH

**Competencia:** Recuperar y administrar sistemas en entornos propios, automatizando tareas con scripts verificables.

## Arquitectura y entorno

![Consola GRUB, automatización Bash y cliente remoto SSH](../assets/diagrams/boot-script-ssh.png)

*Las tres vías de administración del servidor: consola de recuperación, scripts locales y sesión remota autenticada.*

| Componente | Función |
|---|---|
| **Consola de recuperación** | VM propia con snapshot; GRUB y arranque normal. |
| **Automatización local** | Bash, tar, iproute y destino de copias separado. |
| **Acceso remoto** | CentOS con sshd; cliente Windows, par de claves y red privada. |

Se conserva una ruta de recuperación por consola antes de automatizar operaciones. Los scripts se prueban localmente y generan artefactos inspeccionables. Con el servidor preparado, se establece acceso remoto con una cuenta no root y clave pública para ejecutar futuras tareas de administración.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[3.1 · GRUB y recuperación de acceso administrativo](3.1-grub-root-recovery/README.md)** | Configurar el menú GRUB y comprender el procedimiento de recuperación administrativa desde la consola de una máquina virtual propia. |
| **[3.2 · Bash scripting](3.2-bash-scripting/README.md)** | Automatizar la creación de copias comprimidas del directorio personal y la generación de reportes de red mediante scripts Bash. |
| **[3.3 · Administración remota con OpenSSH](3.3-openssh/README.md)** | Instalar OpenSSH, establecer una sesión remota desde Windows y habilitar autenticación por clave pública para la administración del servidor. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 3.1 · GRUB y recuperación de acceso administrativo

GRUB permite seleccionar el arranque y ajustar su comportamiento. Se trabaja sobre una VM propia para comprender el menú de arranque y una ruta de recuperación administrativa autorizada, manteniendo la posibilidad de regresar al arranque normal.

**Flujo de implementación:**

1. Identificar la configuración GRUB y ajustar el tiempo de espera del menú.
2. Realizar el procedimiento de recuperación únicamente desde la consola autorizada de la VM.
3. Restablecer el inicio normal y verificar que el acceso administrativo y SELinux continúan operativos.

**Qué se verifica:** Después del reinicio, comprobar el parámetro GRUB_TIMEOUT y realizar una operación administrativa autorizada. Si el inicio normal falla, usar el snapshot o la recuperación oficial, evitando improvisar sobre el disco.

```bash
grep "^GRUB_TIMEOUT=" /etc/default/grub
getenforce
```

[Documentación de la práctica](3.1-grub-root-recovery/README.md) · [Procedimiento y comandos](3.1-grub-root-recovery/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=2y46p-Z56ks"><img src="https://i.ytimg.com/vi/2y46p-Z56ks/hqdefault.jpg" alt="Demostración 3.1: GRUB y recuperación de acceso administrativo" width="320"></a>
</p>

[Ver demostración de 3.1 en YouTube](https://www.youtube.com/watch?v=2y46p-Z56ks)

### 3.2 · Bash scripting

Bash permite transformar operaciones repetidas en herramientas reutilizables. Dos scripts del laboratorio generan una copia comprimida de un directorio y un reporte de red con interfaces y rutas, produciendo resultados que pueden inspeccionarse sin depender de la salida de consola original.

**Flujo de implementación:**

1. Revisar los scripts incluidos y comprobar su sintaxis antes de ejecutarlos.
2. Ejecutar una copia de prueba con origen y destino separados; inspeccionar el archivo tar.
3. Generar el informe de red y revisar sus datos en el directorio indicado.

**Qué se verifica:** Un respaldo es útil si su contenido puede leerse y, posteriormente, restaurarse; un reporte de red es más útil si registra los datos necesarios para comparar estados. Verificar código de salida, permisos y artefactos.

```bash
bash -n backup-home.sh
bash -n network-report.sh
ls -lh /var/tmp/backup-*.tar.gz
```

[Documentación de la práctica](3.2-bash-scripting/README.md) · [Procedimiento y comandos](3.2-bash-scripting/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=CIDBnGpM9KI"><img src="https://i.ytimg.com/vi/CIDBnGpM9KI/hqdefault.jpg" alt="Demostración 3.2: Bash scripting" width="320"></a>
</p>

[Ver demostración de 3.2 en YouTube](https://www.youtube.com/watch?v=CIDBnGpM9KI)

### 3.3 · Administración remota con OpenSSH

OpenSSH permite administrar un servidor Linux desde Windows a través de una conexión cifrada. El cliente se autentica con una cuenta del servidor y una clave privada que permanece en el cliente; el servidor conserva la clave pública autorizada.

**Flujo de implementación:**

1. Preparar sshd y comprobar que el servicio escucha en el segmento permitido.
2. Ensayar la conexión desde Windows usando una cuenta no root.
3. Crear el par de claves del cliente, instalar solo la clave pública y probar una sesión nueva.

**Qué se verifica:** Confirmar la respuesta de sshd, revisar sus registros y verificar el método de autenticación utilizado por una sesión nueva. La confianza en la identidad del servidor debe mantenerse.

```bash
systemctl is-active sshd
ss -lnt | grep ":22"
```

[Documentación de la práctica](3.3-openssh/README.md) · [Procedimiento y comandos](3.3-openssh/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=suqtCvUDHm8&amp;t=586s"><img src="../assets/frames/3.3-586.jpg" alt="Permisos de SSH · 09:46" width="238"></a> | **[09:46 · Permisos de SSH](https://www.youtube.com/watch?v=suqtCvUDHm8&t=586s)**<br>El servidor busca la clave pública en la cuenta de destino. Revisa el propietario, el nombre authorized_keys y los permisos del directorio .ssh antes de cambiar el servicio. |
| <a href="https://www.youtube.com/watch?v=suqtCvUDHm8&amp;t=671s"><img src="../assets/frames/3.3-671.jpg" alt="Segunda conexión · 11:11" width="238"></a> | **[11:11 · Segunda conexión](https://www.youtube.com/watch?v=suqtCvUDHm8&t=671s)**<br>El cliente vuelve a iniciar sesión. En el servidor, busca Accepted publickey en el registro de sshd para confirmar qué método aceptó la conexión. |

[Ver demostración de 3.3 en YouTube](https://www.youtube.com/watch?v=suqtCvUDHm8)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Arranque** | Verificar el tiempo del menú y que se conserva el inicio normal. |
| **Automatización** | Comprobar código de salida, contenido del archivo tar y reporte de interfaces/rutas. |
| **SSH** | Validar la escucha, la autenticación del cliente y los registros de sshd. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Menú GRUB sin cambios** | Identificar el modo de arranque y el archivo de configuración efectivo. |
| **Respaldo incompleto** | Comprobar permisos, espacio libre, código de salida y contenido; un archivo existente no garantiza una restauración correcta. |
| **Permission denied** | Inspeccionar usuario, clave autorizada y permisos de .ssh sin relajar la verificación del host. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../02-system-administration/README.md) · [Siguiente módulo](../04-network-services/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
