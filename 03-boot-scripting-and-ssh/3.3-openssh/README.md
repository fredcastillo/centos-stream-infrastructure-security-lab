# Laboratorio 3.3 — Administración remota con OpenSSH

[Inicio](../../README.md) · [Módulo 03](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Instalar OpenSSH, establecer una sesión remota desde Windows y habilitar autenticación por clave pública para la administración del servidor.

## Entorno

Servidor CentOS Stream 10; cliente Windows con OpenSSH; conectividad en red privada y usuario no root.

## Implementación

OpenSSH permite administrar un servidor Linux desde Windows a través de una conexión cifrada. El cliente se autentica con una cuenta del servidor y una clave privada que permanece en el cliente; el servidor conserva la clave pública autorizada.

### Secuencia de trabajo

1. Preparar sshd y comprobar que el servicio escucha en el segmento permitido.
2. Ensayar la conexión desde Windows usando una cuenta no root.
3. Crear el par de claves del cliente, instalar solo la clave pública y probar una sesión nueva.

### Consideraciones técnicas

La clave pública puede transferirse al servidor; la clave privada no debe salir del cliente. La huella de host evita aceptar inadvertidamente un servidor distinto, y los permisos de authorized_keys son parte de la seguridad y del funcionamiento de la autenticación.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=suqtCvUDHm8"><img src="https://i.ytimg.com/vi/suqtCvUDHm8/hqdefault.jpg" alt="Video 3.3: Administración remota con OpenSSH" width="420"></a></p>

[Ver laboratorio 3.3 en YouTube](https://www.youtube.com/watch?v=suqtCvUDHm8)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=suqtCvUDHm8&amp;t=586s"><img src="../../assets/frames/3.3-586.jpg" alt="Permisos de SSH · 09:46" width="238"></a> | **[09:46 · Permisos de SSH](https://www.youtube.com/watch?v=suqtCvUDHm8&t=586s)**<br>El servidor busca la clave pública en la cuenta de destino. Revisa el propietario, el nombre authorized_keys y los permisos del directorio .ssh antes de cambiar el servicio. |
| <a href="https://www.youtube.com/watch?v=suqtCvUDHm8&amp;t=671s"><img src="../../assets/frames/3.3-671.jpg" alt="Segunda conexión · 11:11" width="238"></a> | **[11:11 · Segunda conexión](https://www.youtube.com/watch?v=suqtCvUDHm8&t=671s)**<br>El cliente vuelve a iniciar sesión. En el servidor, busca Accepted publickey en el registro de sshd para confirmar qué método aceptó la conexión. |

## Validación

```bash
systemctl is-active sshd
ss -lnt | grep ':22'
sudo journalctl -u sshd --since today
```
Verifica la conexión remota y el uso de la clave pública en la sesión. Protege la clave privada con una frase de paso.

### Interpretación de la comprobación

Confirmar la respuesta de sshd, revisar sus registros y verificar el método de autenticación utilizado por una sesión nueva. La confianza en la identidad del servidor debe mantenerse.

## Diagnóstico y resolución de problemas

Ante Permission denied, confirma el usuario, la clave pública y los permisos de .ssh y authorized_keys; consulta journalctl.

## Consideraciones de seguridad

No copiar id_ed25519 privado ni desactivar la verificación de host. Evitar root remoto y restringir SSH a la red de administración.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 3.2](../3.2-bash-scripting/README.md)
