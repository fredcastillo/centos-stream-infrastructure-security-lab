# Procedimiento — Laboratorio 9.5

[Volver a la práctica](README.md) · [Módulo 09](../README.md)

**Entorno:** Inventario de 9.3; ansible-core; colecciones de Windows y Chocolatey; hosts autorizados con acceso a repositorios.

## 1. Revisar los playbooks

Desde la carpeta de esta práctica activa el entorno de 9.3 y comprueba las colecciones.

```bash
source "$HOME/venvs/ansible/bin/activate"
ansible-galaxy collection install -r requirements.yml
```

Los archivos install-notepad.yml e install-nginx.yml contienen tareas separadas por grupo de inventario. El playbook Linux utiliza el gestor de paquetes del nodo administrado, no el del controlador.
```bash
ansible-playbook -i ../9.3-ansible-linux-windows/inventory.yml install-nginx.yml --syntax-check --ask-vault-pass
ansible-playbook -i ../9.3-ansible-linux-windows/inventory.yml install-notepad.yml --syntax-check --ask-vault-pass
```
Usa el inventario real de 9.3 y sus group_vars. Ajusta las rutas si lo guardaste en otra ubicación.

## 2. Ejecutar tareas
```bash
ansible-playbook -i ../9.3-ansible-linux-windows/inventory.yml install-nginx.yml --ask-become-pass --ask-vault-pass
ansible-playbook -i ../9.3-ansible-linux-windows/inventory.yml install-notepad.yml --ask-vault-pass
```
Las tareas Linux instalan NGINX, habilitan y arrancan el servicio; las de Windows preparan Chocolatey e instalan Notepad++.

## 3. Comparar ejecuciones
Repite cada playbook en el entorno de laboratorio y revisa el resumen PLAY RECAP. Las tareas ya satisfechas deberían generar menos cambios; una operación externa o una actualización puede alterar el resultado.

## Comprobaciones

```bash
ansible linux -i ../9.3-ansible-linux-windows/inventory.yml -m ansible.builtin.command -a "systemctl is-active nginx"
```
Comprueba el servicio desde el propio nodo administrado. El firewall de 9.2 permite únicamente SSH de entrada. Esta prueba HTTP se ejecuta dentro de Linux y evita abrir el puerto 80 en Internet.

```bash
ansible linux -i ../9.3-ansible-linux-windows/inventory.yml -m ansible.builtin.uri -a "url=http://127.0.0.1/ status_code=200"
```

En Windows, abre Notepad++ y comprueba la versión instalada. Si usaste el Droplet de 9.2, vuelve al [procedimiento de Terraform](../9.2-terraform-digitalocean/procedure.md) para retirar los recursos una vez terminadas las pruebas.

## Seguridad y recuperación

Mantener playbooks e inventarios separados, revisar cambios antes de ejecutarlos y no incluir credenciales en YAML.

[Volver a la práctica](README.md)
