# Laboratorio 9.3 — Ansible para administración Linux y Windows

[Inicio](../../README.md) · [Módulo 09](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Preparar un nodo de control Ansible con inventario de equipos Linux y Windows, utilizando SSH y WinRM sobre TLS.

## Entorno

CentOS Stream 10 como controlador; VM Ubuntu de 9.2 o Linux autorizado; Windows con WinRM HTTPS; usuario de administración dedicado y DNS/hosts coherente.

## Implementación

Ansible coordina nodos administrados desde un controlador Linux. El inventario agrupa equipos según su plataforma y define los parámetros de conexión; Linux usa SSH y Windows WinRM sobre HTTPS en este entorno.

### Secuencia de trabajo

1. Preparar el controlador, el usuario autorizado y el acceso SSH de los nodos Linux.
2. Configurar WinRM HTTPS en Windows con listener, firewall limitado y confianza de certificado.
3. Construir el inventario y probar cada grupo con su módulo de comprobación de conectividad.

### Consideraciones técnicas

Los métodos de transporte son diferentes y no es necesario utilizar la misma cuenta o contraseña en ambas plataformas. Las credenciales secretas se conservan localmente mediante Vault y la validación de SSH/TLS se mantiene activa.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [inventory.example.yml](inventory.example.yml)
- [group_vars/win/main.yml](group_vars/win/main.yml)
- [configure-winrm-https.ps1](configure-winrm-https.ps1)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=gdBqUgYLKPw"><img src="https://i.ytimg.com/vi/gdBqUgYLKPw/hqdefault.jpg" alt="Video 9.3: Ansible para administración Linux y Windows" width="420"></a></p>

[Ver laboratorio 9.3 en YouTube](https://www.youtube.com/watch?v=gdBqUgYLKPw)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=gdBqUgYLKPw&amp;t=1330s"><img src="../../assets/frames/9.3-1330.jpg" alt="Diagnóstico por sistema · 22:10" width="238"></a> | **[22:10 · Diagnóstico por sistema](https://www.youtube.com/watch?v=gdBqUgYLKPw&t=1330s)**<br>Linux responde y Windows requiere revisión. Separa las pruebas de SSH y WinRM para identificar qué transporte falla sin modificar el nodo que ya responde. |
| <a href="https://www.youtube.com/watch?v=gdBqUgYLKPw&amp;t=1487s"><img src="../../assets/frames/9.3-1487.jpg" alt="Nueva prueba de Windows · 24:47" width="238"></a> | **[24:47 · Nueva prueba de Windows](https://www.youtube.com/watch?v=gdBqUgYLKPw&t=1487s)**<br>Tras revisar WinRM, se repite win_ping. Espera la respuesta de los segundos siguientes y comprueba a qué equipo corresponde el resultado pong. |

## Validación

```bash
ansible-inventory -i inventory.yml --graph
ansible linux -i inventory.yml -m ansible.builtin.ping
ansible win -i inventory.yml -m ansible.windows.win_ping --ask-vault-pass
```
Linux devuelve pong mediante SSH y Windows mediante WinRM HTTPS cuando el inventario, cuentas y certificados son correctos.

### Interpretación de la comprobación

ansible-inventory permite inspeccionar agrupación y nombres. El módulo ping de Ansible verifica comunicación y ejecución del módulo, no simplemente una respuesta ICMP.

## Diagnóstico y resolución de problemas

Para Windows verifica listener 5986, nombre y confianza del certificado, firewall y transporte NTLM. Para Linux comprueba SSH, Python y clave autorizada.

## Consideraciones de seguridad

No desactivar verificación de SSH/TLS ni guardar contraseñas en inventarios. Limitar WinRM al controlador y usar Vault para secretos.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 9.2](../9.2-terraform-digitalocean/README.md) · [Siguiente: 9.4](../9.4-ansible-ad-hoc/README.md)
