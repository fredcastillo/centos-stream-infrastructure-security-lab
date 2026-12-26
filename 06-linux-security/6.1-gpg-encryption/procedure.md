# Procedimiento — Laboratorio 6.1

[Volver a la práctica](README.md) · [Módulo 06](../README.md)

**Entorno:** CentOS Stream 10; GnuPG 2; usuario de laboratorio; archivos sin información sensible.

## 1. Instalar y crear claves
```bash
sudo dnf install gnupg2
gpg2 --full-generate-key
gpg2 --list-keys --keyid-format long
```
Selecciona RSA y RSA de 4096 bits si deseas reproducir el tipo de clave de la práctica. Elige un UID de pruebas y una expiración adecuada. Protege la clave privada con una frase de paso.

## 2. Cifrado asimétrico
```bash
mkdir -p "$HOME/gpg-lab"
cd "$HOME/gpg-lab"
printf 'Archivo de laboratorio\n' > mensaje.txt
read -r -p 'Huella o UID de la clave de prueba: ' RECIPIENT
gpg2 --encrypt --recipient "$RECIPIENT" mensaje.txt
gpg2 --output mensaje-descifrado.txt --decrypt mensaje.txt.gpg
cmp mensaje.txt mensaje-descifrado.txt
```

## 3. Cifrado simétrico
```bash
printf 'Cifrado simétrico\n' > simetrico.txt
gpg2 --symmetric simetrico.txt
gpg2 --output simetrico-descifrado.txt --decrypt simetrico.txt.gpg
cmp simetrico.txt simetrico-descifrado.txt
```
Suministra la frase de paso en el diálogo de GPG. El cifrado no implica automáticamente autenticación por firma; una firma digital es un procedimiento distinto.

## Comprobaciones

```bash
gpg2 --list-keys
cmp mensaje.txt mensaje-descifrado.txt
cmp simetrico.txt simetrico-descifrado.txt
```
Si cmp termina con código 0, los contenidos coinciden.

## Seguridad y recuperación

No compartir claves privadas, frases de paso, ni archivos de revocación. Validar la huella del destinatario y limitar permisos de archivos descifrados.

[Volver a la práctica](README.md)
