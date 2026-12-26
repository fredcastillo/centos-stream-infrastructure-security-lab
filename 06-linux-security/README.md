<p align="center"><img src="../assets/banners/module-06.png" alt="Seguridad en Linux" width="100%"></p>

# Módulo 06 — Seguridad en Linux

[Inicio](../README.md) · [Índice audiovisual](../docs/video-index.md) · [Playlist del módulo](https://www.youtube.com/playlist?list=PLTicoclDhFkdcvqGz76Eh5693S3d5dEwT)

## Alcance

Este módulo integra controles defensivos con cuatro objetivos diferentes: preservar la confidencialidad del contenido mediante GnuPG, filtrar el tráfico con reglas de firewall, detectar eventos mediante Snort y reforzar la identidad del administrador usando autenticación de dos factores.

Los mecanismos no son intercambiables. Un archivo cifrado protege su contenido, pero no filtra el tráfico; un firewall decide si permite una conexión, pero no sustituye un motor de detección; un IDS emite alertas cuando observa tráfico compatible con sus reglas, y PAM/TOTP eleva los requisitos para iniciar sesión por SSH. El trabajo se limita a máquinas y tráfico de prueba autorizados.

**Tecnologías:** GPG · firewalld · Snort · PAM/TOTP

**Competencia:** Integrar controles preventivos, controles de acceso y detección en servidores Linux.

## Arquitectura y entorno

![Seguridad en Linux](../assets/diagrams/security-controls.png)

*Capas de defensa complementarias: confidencialidad, filtrado, observación y autenticación.*

| Componente | Función |
|---|---|
| **Confidencialidad** | GnuPG; cifrado asimétrico y simétrico; gestión local de claves y frases de paso. |
| **Filtrado** | firewalld y comparación con iptables; zonas, puertos, conexiones y reglas temporales. |
| **Detección** | Snort 3, DAQ, interfaz de captura, reglas locales y alertas. |
| **Autenticación** | OpenSSH, PAM y Google Authenticator TOTP; práctica 6.4 sobre CentOS Stream 8. |

Se ensaya primero el cifrado con archivos sin datos sensibles. Después se compara el acceso a servicios antes y durante reglas temporales; a continuación, el IDS procesa tráfico de prueba y permite relacionar las alertas con sus reglas. Finalmente se prueba el desafío TOTP en una VM propia, conservando acceso de recuperación.

## Índice de prácticas

| Laboratorio | Objetivo |
|---|---|
| **[6.1 · Cifrado simétrico y asimétrico con GPG](6.1-gpg-encryption/README.md)** | Crear un par de claves y utilizar GnuPG para cifrar y descifrar archivos mediante claves públicas y frases de paso. |
| **[6.2 · Filtrado de puertos con iptables y firewalld](6.2-firewall-iptables/README.md)** | Observar el efecto de reglas de filtrado sobre servicios HTTP, FTP y SSH en una red privada de laboratorio. |
| **[6.3 · Instalación y configuración de Snort 3](6.3-snort-ids/README.md)** | Compilar Snort 3 y sus componentes de adquisición, establecer reglas locales y observar alertas sobre tráfico generado en una red propia. |
| **[6.4 · Autenticación de dos factores con Google Authenticator](6.4-ssh-two-factor/README.md)** | Integrar autenticación TOTP en el acceso SSH mediante PAM y Google Authenticator. |

## Desarrollo técnico

Los comandos de comprobación de esta sección se ejecutan en el entorno de cada práctica, una vez completada su configuración. Los procedimientos detallan requisitos, rutas, archivos y pasos de recuperación.

### 6.1 · Cifrado simétrico y asimétrico con GPG

GnuPG permite cifrado simétrico con frase de paso y asimétrico mediante pares de claves. La práctica compara ambos modos sobre archivos sin información sensible, descifra los resultados y comprueba que coinciden con sus originales.

**Flujo de implementación:**

1. Generar un par de claves de prueba y revisar su identificación sin exponer la clave privada.
2. Cifrar un archivo para un destinatario de prueba y recuperar el contenido usando la clave correspondiente.
3. Cifrar de forma simétrica con una frase de paso introducida localmente y comparar el texto recuperado.

**Qué se verifica:** cmp permite comprobar igualdad byte a byte entre el original y el contenido descifrado. El cifrado protege la confidencialidad; no implica por sí mismo una firma digital ni garantiza autoría.

```bash
gpg2 --list-keys
cmp mensaje.txt mensaje-descifrado.txt
cmp simetrico.txt simetrico-descifrado.txt
```

[Documentación de la práctica](6.1-gpg-encryption/README.md) · [Procedimiento y comandos](6.1-gpg-encryption/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=f4hUnw686FI"><img src="https://i.ytimg.com/vi/f4hUnw686FI/hqdefault.jpg" alt="Demostración 6.1: Cifrado simétrico y asimétrico con GPG" width="320"></a>
</p>

[Ver demostración de 6.1 en YouTube](https://www.youtube.com/watch?v=f4hUnw686FI)

### 6.2 · Filtrado de puertos con iptables y firewalld

El firewall controla qué tráfico puede alcanzar servicios de red. La práctica prepara servicios HTTP, SSH y FTP de demostración y observa cómo cambia su accesibilidad con reglas temporales de firewalld, comparando la sintaxis y las tablas de iptables en un escenario separado.

**Flujo de implementación:**

1. Verificar cuáles servicios escuchan y qué zona de firewalld está activa.
2. Añadir reglas temporales de bloqueo desde consola y realizar pruebas desde un cliente autorizado.
3. Retirar las reglas y comparar resultados; en otra VM, observar una regla equivalente de iptables sin combinar gestores.

**Qué se verifica:** La prueba exige distinguir servicio escuchando de servicio alcanzable. Comparar el estado inicial, el bloqueo temporal y la recuperación de conectividad permite comprobar el efecto de la política.

```bash
sudo firewall-cmd --get-active-zones
sudo firewall-cmd --list-all
sudo ss -lntp
```

[Documentación de la práctica](6.2-firewall-iptables/README.md) · [Procedimiento y comandos](6.2-firewall-iptables/procedure.md)

<p align="left">
  <a href="https://www.youtube.com/watch?v=5KF4kCDzi6Y"><img src="https://i.ytimg.com/vi/5KF4kCDzi6Y/hqdefault.jpg" alt="Demostración 6.2: Filtrado de puertos con iptables y firewalld" width="320"></a>
</p>

[Ver demostración de 6.2 en YouTube](https://www.youtube.com/watch?v=5KF4kCDzi6Y)

### 6.3 · Instalación y configuración de Snort 3

Snort 3 observa tráfico visible desde una interfaz de captura y lo evalúa frente a reglas. El laboratorio prepara dependencias y DAQ, compila el motor y añade reglas locales para generar alertas con tráfico de prueba controlado.

**Flujo de implementación:**

1. Preparar herramientas y dependencias de compilación; construir los componentes de adquisición de datos.
2. Compilar Snort y comprobar su versión, configuración e interfaz de escucha.
3. Cargar las reglas locales y producir tráfico autorizado; relacionar los eventos con la regla que los identifica.

**Qué se verifica:** Una alerta indica que Snort observó tráfico compatible con una regla, no necesariamente un compromiso del sistema. Validar el motor, la configuración y la visibilidad del tráfico antes de interpretar eventos.

```bash
/usr/local/snort/bin/snort -V
ip -br link
```

[Documentación de la práctica](6.3-snort-ids/README.md) · [Procedimiento y comandos](6.3-snort-ids/procedure.md)

| Vista previa | Puntos clave del video |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=ApnoJpPt6Ys&amp;t=1649s"><img src="../assets/frames/6.3-1649.jpg" alt="Identificador de regla · 27:29" width="238"></a> | **[27:29 · Identificador de regla](https://www.youtube.com/watch?v=ApnoJpPt6Ys&t=1649s)**<br>En el editor se revisan las reglas locales. Cada SID permite relacionar un aviso con su regla, incluso si varias observan la misma dirección. |
| <a href="https://www.youtube.com/watch?v=ApnoJpPt6Ys&amp;t=1780s"><img src="../assets/frames/6.3-1780.jpg" alt="Inicio de las pruebas · 29:40" width="238"></a> | **[29:40 · Inicio de las pruebas](https://www.youtube.com/watch?v=ApnoJpPt6Ys&t=1780s)**<br>Con el sensor en ejecución, genera tráfico de prueba en la red aislada. Contrasta la hora, el protocolo y el SID con el evento esperado antes de interpretar una alerta. |

[Ver demostración de 6.3 en YouTube](https://www.youtube.com/watch?v=ApnoJpPt6Ys)

### 6.4 · Autenticación de dos factores con Google Authenticator

La autenticación de dos factores combina un conocimiento del usuario con una prueba adicional de posesión basada en códigos TOTP. En CentOS Stream 8 se integra Google Authenticator con PAM para el acceso SSH de una cuenta autorizada.

**Flujo de implementación:**

1. Instalar el módulo PAM y registrar TOTP localmente para la cuenta de prueba.
2. Integrar el módulo de autenticación y revisar la configuración efectiva de OpenSSH.
3. Conservar la consola de recuperación y validar una sesión nueva, sin copiar ni publicar códigos ni semillas.

**Qué se verifica:** Validar sintaxis de sshd antes de aplicar el cambio. En el ensayo, una conexión nueva debe comportarse de acuerdo con la política de autenticación configurada y los registros PAM.

```bash
sudo sshd -t
sudo journalctl -u sshd --since today
```

[Documentación de la práctica](6.4-ssh-two-factor/README.md) · [Procedimiento y comandos](6.4-ssh-two-factor/procedure.md)

## Validación integral del módulo

| Área | Criterio de aceptación |
|---|---|
| **GPG** | Comparar el texto original y descifrado sin mostrar la frase de paso. |
| **Firewall** | Contrastar el estado de escucha con la conectividad observada desde el cliente. |
| **IDS** | Verificar configuración, interfaz y eventos producidos por estímulos autorizados. |
| **SSH/TOTP** | Validar sintaxis de sshd y una sesión nueva que cumpla el requisito de segundo factor. |

## Diagnóstico y decisiones de seguridad

| Situación | Respuesta técnica |
|---|---|
| **Datos cifrados inaccesibles** | Conservar claves de recuperación bajo custodia, validar huellas y evitar borrar la única copia. |
| **Bloqueo de acceso** | Trabajar desde consola y usar reglas temporales para los ensayos. |
| **Sin alertas** | Comprobar visibilidad de la interfaz, red de prueba y reglas habilitadas. |
| **TOTP rechazado** | Verificar sincronización horaria y configuración efectiva de PAM/SSH. |

## Recursos

Todas las prácticas enlazan su documentación detallada y sus configuraciones desde el índice. Para revisar el marco general y los controles del entorno, consulta [Entorno de laboratorio](../docs/lab-environment.md), [Arquitectura](../docs/architecture.md) y [Seguridad](../SECURITY.md).

## Navegación
[Volver al repositorio](../README.md) · [Módulo anterior](../05-high-availability/README.md) · [Siguiente módulo](../07-file-services-and-identity/README.md)

## Autor

**Fred Sneyder Castillo Apolinar**

Tecnólogo en Seguridad Informática

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
