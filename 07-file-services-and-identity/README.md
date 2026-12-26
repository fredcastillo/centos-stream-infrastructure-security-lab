<p align="center"><img src="../assets/banners/module-07.png" alt="Servicios de archivos e identidad" width="100%"></p>

# Módulo 07 — Servicios de archivos e identidad

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkfjfFPXQnE1xbM9cxrzswSm)

## Alcance

El objetivo del módulo es ofrecer datos y servicios de identidad que puedan utilizar clientes Linux y Windows en un entorno compartido. NFS representa el modelo de montaje remoto habitual en Linux; Samba permite acceso a recursos mediante SMB; Samba AD DC amplía el escenario con autenticación e identidad centralizadas en un dominio compatible con Windows.

En los servicios de archivos coinciden dos decisiones de acceso: lo que el protocolo autoriza y lo que permite el sistema de archivos del servidor. En Active Directory se añaden requisitos de DNS y hora, porque el cliente debe localizar a los servicios del dominio y obtener tickets de Kerberos correctamente.

**Tecnologías:** NFS · SMB · Samba AD DC · Kerberos

**Competencia:** Implementar interoperabilidad, acceso a datos y autenticación centralizada mediante DNS y Kerberos.

## Arquitectura y entorno

![Servicios de archivos e identidad](../assets/diagrams/file-identity.png)

*Servicios de archivos e identidad: NFS y SMB entregan recursos, mientras que el controlador de dominio proporciona DNS y Kerberos.*

| Componente | Función |
|---|---|
| **Servidor NFS** | Exportación restringida a clientes autorizados, UID/GID coherentes y directorio montado. |
| **Servidor SMB** | Recurso Samba, usuario autenticado, grupo y permisos de sistema de archivos. |
| **Controlador de dominio** | VM dedicada, dominio os3.test, DNS, LDAP, Kerberos y servicios AD. |
| **Clientes** | Linux para NFS/SMB y Windows para recursos compartidos y unión al dominio. |

NFS y Samba se prueban como servicios de archivos independientes. Luego se utiliza una VM específica para Samba AD DC, evitando mezclar la configuración de un servidor de archivos standalone con un controlador de dominio. Las pruebas se realizan desde clientes de la red de laboratorio.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[7.1 · Compartición de archivos con NFS](7.1-nfs-file-sharing/README.md)** | Exportar un directorio de un servidor Linux, montarlo desde un cliente y configurar un montaje persistente con permisos controlados. |
| **[7.2 · Servidor de archivos Samba para Windows](7.2-samba-file-server/README.md)** | Configurar un recurso SMB accesible desde Linux y Windows mediante usuarios autenticados y permisos de grupo. |
| **[7.3 · Controlador de dominio con Samba AD DC](7.3-samba-active-directory/README.md)** | Aprovisionar un dominio Active Directory compatible con un cliente Windows mediante Samba, DNS y Kerberos. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 7.1 · Compartición de archivos con NFS

NFS expone un directorio del servidor Linux para que otro equipo Linux lo monte como parte de su propio árbol de archivos. Se configura una exportación limitada al cliente de laboratorio y una entrada persistente basada en la dirección del servidor y la ruta exportada.

**Flujo de implementación:**

1. Crear el directorio del servidor, configurar permisos y exportarlo a los clientes previstos.
2. Montar la exportación en el cliente y realizar una prueba de lectura/escritura con el usuario autorizado.
3. Preparar el montaje persistente y comprobar que el acceso puede recuperarse después de reiniciar.

**Qué se verifica:** exportfs describe las exportaciones del servidor; findmnt indica si el cliente realmente tiene montado el recurso. Realizar operaciones con el usuario normal, no solo root.

```bash
sudo exportfs -v
# En el cliente:
findmnt /mnt/os3
```

[Documentación de la práctica](7.1-nfs-file-sharing/README.md) · [Procedimiento y comandos](7.1-nfs-file-sharing/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=znE-1I1zzU0"><img src="https://i.ytimg.com/vi/znE-1I1zzU0/hqdefault.jpg" alt="Demostración 7.1: Compartición de archivos con NFS" width="320"></a>
</p>

[Ver demostración de 7.1 en YouTube](https://www.youtube.com/watch?v=znE-1I1zzU0)

### 7.2 · Servidor de archivos Samba para Windows

Samba implementa SMB para que Windows y Linux utilicen un recurso compartido. El laboratorio configura usuarios Samba autenticados y una carpeta con autorización basada en grupo, manteniendo permisos de sistema de archivos y control del acceso al servicio.

**Flujo de implementación:**

1. Crear una cuenta y grupo de prueba, habilitar la cuenta Samba y preparar el directorio.
2. Aplicar la configuración del recurso SMB y validar sintaxis y contextos.
3. Acceder desde un cliente Linux y desde el Explorador de Windows; comparar permisos de usuarios autorizados y no autorizados.

**Qué se verifica:** Una conexión autenticada no garantiza autorización para escribir. Testparm verifica la configuración y smbstatus muestra sesiones; verificar también operaciones reales permitidas y rechazadas.

```bash
sudo testparm -s
sudo smbstatus
```

[Documentación de la práctica](7.2-samba-file-server/README.md) · [Procedimiento y comandos](7.2-samba-file-server/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=Kgr0Ea3t22U"><img src="https://i.ytimg.com/vi/Kgr0Ea3t22U/hqdefault.jpg" alt="Demostración 7.2: Servidor de archivos Samba para Windows" width="320"></a>
</p>

[Ver demostración de 7.2 en YouTube](https://www.youtube.com/watch?v=Kgr0Ea3t22U)

### 7.3 · Controlador de dominio con Samba AD DC

Samba AD DC permite aprovisionar un dominio de prueba compatible con Windows. Los componentes de directorio, DNS y Kerberos permiten localizar al controlador y autenticar cuentas centralizadas; el escenario requiere una VM dedicada y clientes configurados para utilizar su DNS.

**Flujo de implementación:**

1. Preparar hostname, resolución DNS, hora y dependencias; compilar Samba según el procedimiento.
2. Aprovisionar el dominio de laboratorio e iniciar los servicios de AD, comprobar DNS y Kerberos.
3. Configurar el DNS del cliente Windows para el DC, unir el equipo al dominio y probar una cuenta autorizada.

**Qué se verifica:** Los registros SRV indican al cliente dónde encontrar LDAP y Kerberos; un ticket válido demuestra que se completó el intercambio de autenticación. La unión a dominio se comprueba además desde Windows.

```bash
host -t SRV _ldap._tcp.os3.test 192.168.56.10
host -t SRV _kerberos._tcp.os3.test 192.168.56.10
klist
```

[Documentación de la práctica](7.3-samba-active-directory/README.md) · [Procedimiento y comandos](7.3-samba-active-directory/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=0edXLjQwOM0&amp;t=1407s"><img src="../assets/frames/7.3-1407.jpg" alt="Comprobación de Kerberos · 23:27" width="238"></a> | **[23:27 · Comprobación de Kerberos](https://www.youtube.com/watch?v=0edXLjQwOM0&t=1407s)**<br>El controlador se prepara para solicitar un ticket de administrador. Comprueba el dominio y la vigencia del ticket con klist antes de incorporar el cliente. |
| <a href="https://www.youtube.com/watch?v=0edXLjQwOM0&amp;t=1804s"><img src="../assets/frames/7.3-1804.jpg" alt="Sesión de Windows · 30:04" width="238"></a> | **[30:04 · Sesión de Windows](https://www.youtube.com/watch?v=0edXLjQwOM0&t=1804s)**<br>En el escritorio del cliente, ejecuta whoami y compara el prefijo de la cuenta con el dominio. Así distingues la sesión de dominio de una cuenta local. |

[Ver demostración de 7.3 en YouTube](https://www.youtube.com/watch?v=0edXLjQwOM0)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **NFS** | Leer y escribir un archivo controlado y verificar el montaje tras el reinicio. |
| **SMB** | Validar sintaxis y probar permisos con usuarios autorizados y no autorizados. |
| **Identidad** | Comprobar registros SRV DNS, tickets Kerberos y unión del cliente de Windows. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **NFS denegado** | Comprobar exportación, dirección autorizada, UID/GID y permisos. |
| **SMB sin acceso** | Distinguir credencial Samba, grupo, permisos locales, contexto SELinux y firewall. |
| **Dominio no encontrado** | Consultar DNS del DC y sincronización horaria antes de cambiar el firewall o el cliente. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../06-linux-security/README.md) · [Siguiente módulo](../08-containerization/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
