# Procedimiento — Laboratorio 1.1

[Volver a la práctica](README.md) · [Módulo 01](../README.md)

**Entorno:** VMware Workstation; ISO de CentOS Stream 10; VM con CPU, memoria y almacenamiento acordes con el entorno.

## 1. Preparar la máquina virtual
Descarga la ISO desde [CentOS](https://www.centos.org/centos-stream/) y crea una VM Linux de 64 bits. Asigna recursos suficientes para los servicios que se desplegarán posteriormente. Conecta la ISO a la unidad virtual y elige una red NAT o host-only de acuerdo con el escenario.

## 2. Instalar el sistema
Inicia desde la ISO. En el instalador selecciona idioma, distribución de teclado, zona horaria, destino de instalación y perfil de software. Verifica que el disco seleccionado sea el virtual y que no contenga datos que debas conservar. Configura una cuenta de usuario y las credenciales correspondientes.

## 3. Primer arranque
Finaliza la instalación, retira la ISO y reinicia desde el disco virtual. Accede a la sesión con el usuario creado. Comprueba la conectividad y conserva un snapshot base de la VM.

## Comprobaciones

- El sistema inicia desde su disco virtual, sin volver al instalador.
- El usuario puede iniciar sesión y acceder al entorno seleccionado.
- La VM dispone de una interfaz de red utilizable.

## Seguridad y recuperación

Usar una imagen de origen oficial; no reutilizar credenciales personales y mantener el adaptador de red dentro del entorno autorizado.

[Volver a la práctica](README.md)
