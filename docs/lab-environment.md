# Entorno y preparación

[Inicio](../README.md) · [Arquitectura](architecture.md)

## Plataforma

- CentOS Stream 10 como sistema de administración y plataforma principal de los ejercicios.
- VMware y redes virtuales NAT/host-only según la práctica.
- Cliente Linux, cliente Windows con OpenSSH o WinRM, y una VM Ubuntu en DigitalOcean cuando corresponda.
- Acceso administrativo autorizado, consola local y capacidad para realizar snapshots.

Identifica los requisitos propios de cada práctica. No todas requieren varios nodos ni deben ejecutarse a la vez.

## Plan de direcciones de ejemplo

| Rol | Valor de referencia |
|---|---|
| Servidor/controlador Linux | 192.168.56.10 |
| Segundo nodo Linux | 192.168.56.11 |
| Cliente Windows | win01.os3.test (resuelve a su IP privada) |
| IP virtual HA | 192.168.56.200 |
| Dominio de laboratorio | os3.test · realm OS3.TEST |
| Interfaz de ejemplo | ens33 |

Usa un segmento disponible en tu hipervisor; antes de modificar una NIC confirma el nombre de la conexión y la puerta de enlace real. No copies direcciones de ejemplo a una red en uso.

## Cómo combinar las prácticas

| Secuencia | Qué conservar o separar |
|---|---|
| 1.1 → 2.3 | Conserva el disco del sistema. Añade un disco vacío para practicar particionado y verifica su identidad antes de formatear. |
| 4.1 → 5.3 | Usa nodos limpios para Keepalived. Un host virtual previo en el puerto 80 puede servir otro sitio y ocultar la página que identifica cada nodo. |
| 5.2 y 5.3 | Pacemaker y Keepalived son ensayos independientes. Solo uno debe gestionar la IP virtual en el segmento. |
| 7.2 y 7.3 | Separa el servidor de archivos independiente del controlador de dominio para evitar conflictos de roles de Samba. |
| 8.1 → 8.2 | Conserva `web1` en el puerto local 8888 para gestionarlo desde Portainer en 9443. |
| 4.1 y 8.3 | Ambos escenarios emplean 8080. Separa las máquinas o cambia el puerto del host en Compose antes del primer arranque. |
| 9.2 → 9.5 | Puedes usar Linux local o la VM de Terraform. Conserva esta última solo mientras la necesites y vuelve a 9.2 para retirarla al finalizar. |

Ejecuta los comandos desde la carpeta de cada práctica salvo que el procedimiento indique otra ubicación. Las reglas de firewalld que se aplican sin `--permanent` pertenecen a la configuración en ejecución. Comprueba la zona de la interfaz y revisa esas reglas después de reiniciar o recargar.

## Preparación

1. Instala el sistema desde su fuente oficial y comprueba su versión.
2. Crea un snapshot antes de tareas de almacenamiento, red, autenticación y clúster.
3. Identifica versión del paquete y repositorios habilitados.
4. Sustituye hosts, redes y secretos por valores de tu entorno.
5. Aplica cambios por etapas y registra estado, errores y resultados observados.
6. Retira recursos cloud o tareas programadas cuando ya no sean necesarios.

## Comprobaciones iniciales

```bash
cat /etc/os-release
uname -r
ip -br address
ip route
df -h
systemctl --failed
getenforce
sudo firewall-cmd --get-active-zones
```

Algunos componentes requieren paquetes adicionales, repositorios EPEL/CRB o versiones específicas. Revisa la documentación oficial del componente antes de modificar el sistema.

## Alcance de las configuraciones

Los archivos de ejemplo no contienen secretos operativos. Las rutas, puertos y usuarios de muestra deben adaptarse antes de usarse. No ejecutarlos mediante automatizaciones globales sin revisar los efectos. Consulta [SECURITY.md](../SECURITY.md) antes de exponer cualquier servicio.

[Volver al repositorio](../README.md)
