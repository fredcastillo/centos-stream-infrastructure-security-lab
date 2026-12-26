# Procedimiento — Laboratorio 9.2

[Volver a la práctica](README.md) · [Módulo 09](../README.md)

**Entorno:** Controlador CentOS Stream 10; Terraform; cuenta DigitalOcean autorizada; token de alcance mínimo; VM Ubuntu del proveedor.

## 1. Preparar Terraform y la clave pública
```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --add-repo https://rpm.releases.hashicorp.com/RHEL/hashicorp.repo
sudo dnf install terraform
terraform version
ssh-keygen -t ed25519 -f "$HOME/.ssh/os3_terraform"
```
Si el repositorio no ofrece un paquete compatible, utiliza el binario oficial verificado para tu arquitectura y distribución. Nunca sobrescribas una clave SSH existente.

## 2. Configurar variables y credencial
Crea una credencial para tu laboratorio con únicamente los permisos necesarios. Desde este directorio, edita la copia local de terraform.tfvars.example para escoger región, tamaño, imagen, ruta de la clave pública y tu CIDR administrativo real (el valor 192.0.2.10/32 es solo un ejemplo reservado para documentación). No escribas el token en el estado ni en el historial de shell.
```bash
cp -i terraform.tfvars.example terraform.tfvars
chmod 600 terraform.tfvars
nano terraform.tfvars
read -rs -p 'Token DigitalOcean: ' DIGITALOCEAN_TOKEN; echo
export DIGITALOCEAN_TOKEN
terraform init
terraform fmt -check
terraform validate
terraform plan
```
> [!IMPORTANT]
> El plan puede crear recursos facturables. Revisa los nombres, región, recursos y límites de tu cuenta antes de aplicar; no uses aprobación automática.

## 3. Aplicar y comprobar
```bash
terraform apply
terraform output ip_address
```
Comprueba el recurso también en el panel de DigitalOcean. Usa la clave privada local correspondiente y valida la huella del host antes de una conexión SSH. Restringe el firewall cloud a la IP administrativa autorizada.

## Comprobaciones

```bash
terraform validate
terraform state list
terraform output ip_address
```
Compara la salida con la dirección y el nombre de la VM en DigitalOcean. Hazlo antes de retirar los recursos.

Si continúas con [Ansible](../9.3-ansible-linux-windows/README.md) en esta misma VM, espera a terminar la última prueba antes de ejecutar el paso 4. La máquina genera costes mientras esté aprovisionada. Retira el token de la sesión con `unset DIGITALOCEAN_TOKEN` y vuelve a cargarlo de forma interactiva cuando regreses a esta carpeta.

## 4. Retirar la infraestructura
```bash
terraform plan -destroy
terraform destroy
terraform state list
unset DIGITALOCEAN_TOKEN
```
Confirma que no queden recursos facturables asociados a la prueba.

## Seguridad y recuperación

No versionar credenciales, claves privadas, archivos de estado o tfvars locales. Revisar costos y destruir exclusivamente los recursos de la práctica.

[Volver a la práctica](README.md)
