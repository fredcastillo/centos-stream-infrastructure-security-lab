<p align="center"><img src="../assets/banners/module-01.png" alt="Fundamentos de Linux" width="100%"></p>

# Módulo 01 — Fundamentos de Linux

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkcg571uRDiit8nFJ2XUCwsV)

## Alcance

Este módulo establece la base sobre la que se apoyan los servicios de infraestructura de los módulos siguientes: una máquina virtual CentOS Stream 10 que arranca de forma autónoma, tiene conectividad comprobable y distingue entre identidad, pertenencia a grupos y permisos sobre archivos.

En lugar de tratar la instalación como una operación aislada, el recorrido conecta cuatro capas de administración: el hardware virtual y el almacenamiento, el perfil de red, las cuentas locales y la autorización sobre el sistema de archivos. Un problema en cualquiera de esas capas se puede manifestar posteriormente como un fallo de SSH o de acceso a un servicio.

**Tecnologías:** CentOS Stream · NetworkManager · Bash

**Competencia:** Construir una base Linux administrable, comprender el acceso y aplicar privilegios mínimos.

## Arquitectura y entorno

![Flujo de preparación de CentOS: máquina virtual, conectividad, identidad y permisos](../assets/diagrams/linux-foundation.png)

*Diagrama conceptual de las cuatro capas de administración que se construyen en el módulo.*

| Componente | Función |
|---|---|
| **Máquina virtual** | VMware Workstation, ISO de CentOS Stream 10, disco virtual y adaptador de red. |
| **Conectividad** | NetworkManager, dirección IPv4, prefijo, gateway y DNS; NAT o red aislada según la práctica. |
| **Identidad** | Cuentas locales, grupos primarios y suplementarios; wheel para elevación autorizada. |
| **Autorización** | Propietario, grupo, otros usuarios y bits rwx. |

Primero se obtiene una VM funcional; después se modifica y valida el perfil de red. Sobre ese sistema se crean cuentas separadas y se ensaya el control de acceso a archivos con usuarios de prueba. El snapshot base permite repetir los ejercicios sin comprometer otras prácticas.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[1.1 · Instalación de CentOS Stream](1.1-centos-installation/README.md)** | Preparar una máquina virtual CentOS Stream 10 desde la imagen de instalación y establecer una base operativa para los laboratorios posteriores. |
| **[1.2 · Configuración de parámetros de red](1.2-network-configuration/README.md)** | Configurar una dirección IPv4 estática y restablecer DHCP mediante NetworkManager, interpretando los parámetros de red y validando la conectividad. |
| **[1.3 · Gestión de usuarios y grupos](1.3-users-and-groups/README.md)** | Administrar cuentas locales, grupos suplementarios y elevación controlada de privilegios en Linux. |
| **[1.4 · Gestión de permisos de archivos](1.4-file-permissions/README.md)** | Comprender permisos de lectura, escritura y ejecución y aplicarlos a archivos de prueba mediante notación octal y simbólica. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 1.1 · Instalación de CentOS Stream

La instalación define el punto de partida de todo el laboratorio. Se parte de una ISO de CentOS Stream 10 conectada a una VM de VMware, se seleccionan el destino de almacenamiento y el perfil de software, y se establece una cuenta de administración. El resultado esperado es un servidor que arranque desde su propio disco virtual.

**Flujo de implementación:**

1. Preparar la VM con ISO oficial, disco y adaptador de red acordes al escenario.
2. Completar la selección de idioma, hora, software, almacenamiento y cuenta desde el instalador.
3. Retirar la ISO al finalizar, iniciar sesión y conservar un snapshot base.

**Qué se verifica:** En el primer arranque, verificar la información de la distribución y la detección de almacenamiento y red. La instalación se considera utilizable cuando la VM inicia sin el medio de instalación y puede administrarse con la cuenta definida.

```bash
cat /etc/os-release
lsblk
ip -br address
```

[Documentación de la práctica](1.1-centos-installation/README.md) · [Procedimiento y comandos](1.1-centos-installation/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=JYUplDIcMLM&amp;t=105s"><img src="../assets/frames/1.1-105.jpg" alt="Disco virtual · 01:45" width="238"></a> | **[01:45 · Disco virtual](https://www.youtube.com/watch?v=JYUplDIcMLM&t=105s)**<br>En VMware se reservan 20 GB para esta VM. En el instalador, compara la capacidad con la del disco que elegiste antes de confirmar la escritura. |
| <a href="https://www.youtube.com/watch?v=JYUplDIcMLM&amp;t=360s"><img src="../assets/frames/1.1-360.jpg" alt="Primer arranque · 06:00" width="238"></a> | **[06:00 · Primer arranque](https://www.youtube.com/watch?v=JYUplDIcMLM&t=360s)**<br>El escritorio de CentOS aparece tras la instalación. Comprueba la versión en /etc/os-release y usa lsblk para identificar el disco que contiene la raíz. |

[Ver demostración de 1.1 en YouTube](https://www.youtube.com/watch?v=JYUplDIcMLM)

### 1.2 · Configuración de parámetros de red

NetworkManager administra conexiones mediante perfiles, que pueden aplicar una dirección IPv4 manual o recibirla por DHCP. La práctica compara ambos métodos y permite comprender la diferencia entre dirección de interfaz, prefijo de red, ruta predeterminada y resolución DNS.

**Flujo de implementación:**

1. Identificar dispositivo y nombre del perfil mediante nmcli.
2. Configurar IPv4 manual con los valores del segmento de prueba y activar el perfil desde la consola.
3. Comprobar rutas y conectividad; restablecer DHCP y repetir la verificación.

**Qué se verifica:** Una dirección válida no garantiza acceso al gateway ni resolución de nombres. Las pruebas deben comprobar esas capas por separado; los cambios de red se hacen desde consola para conservar una vía de recuperación.

```bash
nmcli connection show --active
ip -br address
ip route
```

[Documentación de la práctica](1.2-network-configuration/README.md) · [Procedimiento y comandos](1.2-network-configuration/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=0ebPrzK7szc"><img src="https://i.ytimg.com/vi/0ebPrzK7szc/hqdefault.jpg" alt="Demostración 1.2: Configuración de parámetros de red" width="320"></a>
</p>

[Ver demostración de 1.2 en YouTube](https://www.youtube.com/watch?v=0ebPrzK7szc)

### 1.3 · Gestión de usuarios y grupos

La administración de usuarios se basa en UIDs, GIDs y credenciales. Se ensayan cuentas locales, grupos suplementarios y pertenencia controlada a wheel. Estas operaciones constituyen una base para delegar tareas y limitar el alcance de una cuenta.

**Flujo de implementación:**

1. Crear una cuenta de laboratorio y establecer la contraseña de manera interactiva.
2. Crear un grupo, asignar pertenencias y comprobar los grupos del usuario.
3. Bloquear o eliminar exclusivamente cuentas desechables una vez completada la práctica.

**Qué se verifica:** Verificar las cuentas y las pertenencias después de abrir una sesión nueva. La asignación de grupos debe conservar los grupos suplementarios que ya necesita el usuario.

```bash
id fredlab
getent group wheel
```

[Documentación de la práctica](1.3-users-and-groups/README.md) · [Procedimiento y comandos](1.3-users-and-groups/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=TMFtIFPXNKs"><img src="https://i.ytimg.com/vi/TMFtIFPXNKs/hqdefault.jpg" alt="Demostración 1.3: Gestión de usuarios y grupos" width="320"></a>
</p>

[Ver demostración de 1.3 en YouTube](https://www.youtube.com/watch?v=TMFtIFPXNKs)

### 1.4 · Gestión de permisos de archivos

Los permisos discrecionales de Linux describen quién puede leer, modificar y ejecutar un archivo. La práctica utiliza archivos de prueba, interpreta los modos rwx y aplica cambios tanto con notación octal como simbólica.

**Flujo de implementación:**

1. Crear un directorio y un archivo de prueba dentro del directorio personal.
2. Aplicar modos con chmod y comparar su representación numérica y simbólica.
3. Verificar las operaciones permitidas con el propietario y revisar propiedad y grupo antes de limpiar los archivos.

**Qué se verifica:** Tras retirar la ejecución, `stat` debe mostrar `600` y `-rw-------`. Solo el propietario conserva lectura y escritura. Verifica también el usuario y el grupo del archivo antes de eliminarlo.

```bash
stat -c "%A %a %U:%G %n" "$HOME/materia/estudiante.txt"
```

[Documentación de la práctica](1.4-file-permissions/README.md) · [Procedimiento y comandos](1.4-file-permissions/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=HmwtwwEiyCc"><img src="https://i.ytimg.com/vi/HmwtwwEiyCc/hqdefault.jpg" alt="Demostración 1.4: Gestión de permisos de archivos" width="320"></a>
</p>

[Ver demostración de 1.4 en YouTube](https://www.youtube.com/watch?v=HmwtwwEiyCc)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **Arranque** | Reiniciar sin la ISO y acceder con la cuenta creada. |
| **Red** | Verificar interfaz, ruta y resolución de nombres por separado. |
| **Identidad** | Comprobar UID, GID y los grupos efectivos tras volver a iniciar sesión. |
| **Permisos** | Comparar propietario, grupo, modo y operación permitida con el usuario correspondiente. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Sin conectividad** | Comprobar adaptador virtual y perfil activo antes de cambiar DNS o firewall. |
| **Grupo nuevo no efectivo** | Cerrar y volver a abrir sesión de la cuenta afectada. |
| **Acceso denegado a un archivo** | Revisar también los permisos de los directorios superiores; chmod no reemplaza la propiedad. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Siguiente módulo](../02-system-administration/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
