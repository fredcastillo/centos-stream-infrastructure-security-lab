# Procedimiento — Laboratorio 9.3

[Volver a la práctica](README.md) · [Módulo 09](../README.md)

**Entorno:** CentOS Stream 10 como controlador; VM Ubuntu de 9.2 o Linux autorizado; Windows con WinRM HTTPS; usuario de administración dedicado y DNS/hosts coherente.

## 1. Preparar el nodo de control
```bash
sudo dnf install python3-pip
python3 -m venv "$HOME/venvs/ansible"
source "$HOME/venvs/ansible/bin/activate"
pip install ansible pywinrm
ansible-galaxy collection install ansible.windows community.windows chocolatey.chocolatey
ansible --version
ssh-keygen -t ed25519 -f "$HOME/.ssh/os3_ansible"
```

## 2. Nodo Linux administrado
En la red local se usa `192.168.56.11`. Si reutilizas el Droplet de 9.2, sustituye esa IP en los comandos y en `inventory.yml` por la salida de `terraform output -raw ip_address` obtenida en la carpeta de Terraform. Confirma que la regla SSH admita la dirección de salida del controlador. La clave de aprovisionamiento y la de Ansible tienen funciones diferentes.

Crea una cuenta ansible en una máquina de prueba. Autoriza la clave pública del controlador para ese usuario y concede únicamente el sudo que necesiten las tareas; usa `--ask-become-pass` cuando proceda.
Si el equipo solo admite claves, registra la pública `os3_ansible.pub` desde la sesión administrativa inicial. Utiliza `ssh-copy-id` únicamente cuando ya tengas un método de acceso para esa cuenta.

```bash
ssh-copy-id -i "$HOME/.ssh/os3_ansible.pub" ansible@192.168.56.11
ssh -i "$HOME/.ssh/os3_ansible" ansible@192.168.56.11
```

## 3. Nodo Windows administrado
Crea la cuenta local de administración de laboratorio y habilita WinRM HTTPS con certificado válido para el nombre del equipo. El archivo configure-winrm-https.ps1 crea un listener HTTPS cuando no existe y restringe su regla de firewall a la IP del controlador. Ejecútalo solo en Windows de laboratorio desde PowerShell elevado.
```powershell
.\configure-winrm-https.ps1 -DnsName "win01.os3.test" -ControllerIP "192.168.56.10"
winrm enumerate winrm/config/listener
```
El script exporta `winrm-public.cer`. Verifica la huella por un canal independiente y transfiere solo ese certificado público a la carpeta de la práctica en el controlador. Si es autofirmado, conviértelo a PEM y úsalo como confianza explícita, no desactives la validación TLS.

## 4. Preparar inventario
```bash
cp inventory.example.yml inventory.yml
mkdir -p certs group_vars/win
openssl x509 -inform DER -in winrm-public.cer -out certs/winrm.pem
ansible-vault create group_vars/win/vault.yml
```
En Vault, define vault_windows_password con la contraseña de la cuenta Windows, sin publicarla. Ajusta inventory.yml, resuelve win01.os3.test al host correcto y verifica que ansible_winrm_ca_trust_path apunte al PEM.

## Comprobaciones

```bash
ansible-inventory -i inventory.yml --graph
ansible linux -i inventory.yml -m ansible.builtin.ping
ansible win -i inventory.yml -m ansible.windows.win_ping --ask-vault-pass
```
Linux devuelve pong mediante SSH y Windows mediante WinRM HTTPS cuando el inventario, cuentas y certificados son correctos.

## Seguridad y recuperación

No desactivar verificación de SSH/TLS ni guardar contraseñas en inventarios. Limitar WinRM al controlador y usar Vault para secretos.

[Volver a la práctica](README.md)
