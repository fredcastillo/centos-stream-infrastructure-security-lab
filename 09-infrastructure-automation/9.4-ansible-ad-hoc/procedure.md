# Procedimiento — Laboratorio 9.4

[Volver a la práctica](README.md) · [Módulo 09](../README.md)

**Entorno:** Inventario operativo de 9.3; ansible.windows instalado; usuario autorizado sobre los hosts.

## 1. Reutilizar inventario y probar disponibilidad
Trabaja desde el directorio de la práctica 9.3 con su inventario y Vault.
```bash
ansible linux -i inventory.yml -m ansible.builtin.ping
ansible win -i inventory.yml -m ansible.windows.win_ping --ask-vault-pass
```

## 2. Copiar un archivo existente en Windows
Crea primero prueba.txt en el escritorio de la cuenta de laboratorio.
```bash
ansible win -i inventory.yml -m ansible.windows.win_copy -a "src=C:/Users/ansible/Desktop/prueba.txt dest=C:/Users/ansible/Documents/prueba.txt remote_src=true" --ask-vault-pass
```
Con remote_src=true, el archivo de origen ya reside en el nodo Windows.

## 3. Reinicio controlado de Linux
Antes de reiniciar, comprueba que el inventario contiene únicamente los nodos que deseas afectar; limita la ejecución a linux01.
```bash
ansible linux -i inventory.yml --list-hosts
ansible linux01 -i inventory.yml -m ansible.builtin.reboot --become --ask-become-pass
```

## Comprobaciones

```bash
ansible win -i inventory.yml -m ansible.windows.win_stat -a "path=C:/Users/ansible/Documents/prueba.txt" --ask-vault-pass
ansible linux -i inventory.yml -m ansible.builtin.ping
```
Confirma que existe el archivo en destino y que el nodo Linux vuelve a responder después del reinicio.

## Seguridad y recuperación

Usar --list-hosts antes de actuar, limitar el alcance y planificar interrupciones. No ejecutar reinicios sobre sistemas ajenos o de producción.

[Volver a la práctica](README.md)
