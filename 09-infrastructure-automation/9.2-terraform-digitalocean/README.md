# Laboratorio 9.2 — Aprovisionamiento cloud con Terraform y DigitalOcean

[Inicio](../../README.md) · [Módulo 09](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Describir infraestructura como código, provisionar una VM en DigitalOcean y gestionar su ciclo de vida desde un controlador CentOS Stream.

## Entorno

Controlador CentOS Stream 10; Terraform; cuenta DigitalOcean autorizada; token de alcance mínimo; VM Ubuntu del proveedor.

## Implementación

Terraform expresa una infraestructura deseada mediante recursos declarativos y conserva el estado que relaciona esos recursos con el proveedor cloud. La práctica prepara una VM Linux en DigitalOcean utilizando variables y clave pública, revisa el plan y retira los recursos al terminar.

### Secuencia de trabajo

1. Preparar Terraform y la clave pública del cliente, configurar variables y usar una credencial local.
2. Inicializar, validar y revisar el plan antes de aprovisionar la VM autorizada.
3. Comprobar salidas, estado y recursos en el proveedor; planificar la retirada al concluir.

### Consideraciones técnicas

El estado puede contener información sensible y debe protegerse fuera del control de versiones. Las credenciales del proveedor requieren mínimo alcance; aplicar y destruir recursos son operaciones con efectos y costos reales que necesitan revisión del plan.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [main.tf](main.tf)
- [variables.tf](variables.tf)
- [outputs.tf](outputs.tf)
- [terraform.tfvars.example](terraform.tfvars.example)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=g_h_LhFokVY"><img src="https://i.ytimg.com/vi/g_h_LhFokVY/hqdefault.jpg" alt="Video 9.2: Aprovisionamiento cloud con Terraform y DigitalOcean" width="420"></a></p>

[Ver laboratorio 9.2 en YouTube](https://www.youtube.com/watch?v=g_h_LhFokVY)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=g_h_LhFokVY&amp;t=725s"><img src="../../assets/frames/9.2-725.jpg" alt="Plan de Terraform · 12:05" width="238"></a> | **[12:05 · Plan de Terraform](https://www.youtube.com/watch?v=g_h_LhFokVY&t=725s)**<br>Localiza el recurso que se propone crear, su región y su tamaño. Antes de aplicar, revisa también las reglas de acceso y el coste de mantener la VM. |
| <a href="https://www.youtube.com/watch?v=g_h_LhFokVY&amp;t=832s"><img src="../../assets/frames/9.2-832.jpg" alt="Droplet en DigitalOcean · 13:52" width="238"></a> | **[13:52 · Droplet en DigitalOcean](https://www.youtube.com/watch?v=g_h_LhFokVY&t=832s)**<br>La máquina aparece en el panel. Compara su IP con la salida de Terraform y verifica que solo los recursos de esta práctica figuren en su estado. |

## Validación

```bash
terraform validate
terraform state list
terraform output ip_address
```
Compara el estado de Terraform con la VM en el proveedor; verifica su eliminación al terminar.

### Interpretación de la comprobación

Terraform validate comprueba la configuración, no la disponibilidad del proveedor. Una vez aplicado el plan autorizado, se comprueba el recurso registrado en el estado y en el panel; también se verifica su eliminación.

## Diagnóstico y resolución de problemas

Si el proveedor deniega la petición, revisa los permisos del token y la disponibilidad de región, tamaño e imagen. Si falla SSH, verifica la clave pública, usuario y reglas cloud.

## Consideraciones de seguridad

No versionar credenciales, claves privadas, archivos de estado o tfvars locales. Revisar costos y destruir exclusivamente los recursos de la práctica.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 9.1](../9.1-webmin/README.md) · [Siguiente: 9.3](../9.3-ansible-linux-windows/README.md)
