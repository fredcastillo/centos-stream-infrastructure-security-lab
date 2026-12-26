# Procedimiento — Laboratorio 5.1

[Volver a la práctica](README.md) · [Módulo 05](../README.md)

**Entorno:** Dos VMs CentOS Stream 10; rsync y OpenSSH; usuario labuser en ambos nodos; nodo 2 de ejemplo 192.168.56.11.

## 1. Preparar origen y destino
En ambos nodos instala rsync y asegúrate de que el usuario de trabajo existe. Desde el nodo receptor, habilita SSH según la práctica 3.3.
```bash
sudo dnf install rsync openssh-clients
```
En nodo 1:
```bash
mkdir -p "$HOME/sync_folder"
touch "$HOME"/sync_folder/archivo_{001..100}.txt
ssh-keygen -t ed25519
ssh-copy-id labuser@192.168.56.11
ssh labuser@192.168.56.11 'mkdir -p "$HOME/sync_folder_backup"'
rsync -avzn "$HOME/sync_folder/" labuser@192.168.56.11:sync_folder_backup/
rsync -avz "$HOME/sync_folder/" labuser@192.168.56.11:sync_folder_backup/
```
La barra final de la ruta de origen permite copiar su contenido en lugar de crear otro nivel de directorio.

## 2. Automatizar
Copia sync.sh a una ubicación estable de tu usuario, revisa las variables del ejemplo y configura la entrada indicada en crontab.example con `crontab -e`. Comprueba que la clave SSH pueda utilizarse sin interacción en el contexto de la tarea, mediante un mecanismo de credenciales controlado.
```bash
install -d -m 700 "$HOME/bin"
install -m 700 sync.sh "$HOME/bin/sync.sh"
"$HOME/bin/sync.sh"
crontab -l
touch "$HOME"/sync_folder/prueba_{01..30}.txt
```

## Comprobaciones

Espera al siguiente ciclo de cron. Si tu cuenta o su directorio difieren de `/home/labuser`, adapta las dos rutas de `crontab.example`.

```bash
ssh labuser@192.168.56.11 'ls -l "$HOME/sync_folder_backup" | head'
rsync -avzn "$HOME/sync_folder/" labuser@192.168.56.11:sync_folder_backup/
```
Comprueba que los archivos de prueba aparecen en el nodo de destino y que no queden transferencias imprevistas.

## Seguridad y recuperación

Prueba con --dry-run, no habilites --delete sin una política de recuperación y usa claves SSH protegidas.

[Volver a la práctica](README.md)
