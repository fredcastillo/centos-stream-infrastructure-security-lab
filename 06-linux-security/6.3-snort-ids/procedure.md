# Procedimiento — Laboratorio 6.3

[Volver a la práctica](README.md) · [Módulo 06](../README.md)

**Entorno:** CentOS Stream 10; NIC de laboratorio; recursos de compilación; repositorios EPEL/CRB cuando estén disponibles; tráfico de prueba autorizado.

## 1. Preparar dependencias de compilación
Consulta la [guía de instalación de Snort 3](https://docs.snort.org/start/installation). Habilita únicamente repositorios compatibles y revisa cualquier dependencia que no esté disponible.
```bash
sudo dnf install dnf-plugins-core
sudo dnf config-manager --set-enabled crb
sudo dnf install epel-release
sudo dnf group install "Development Tools"
sudo dnf install cmake flex bison gcc-c++ git libtool autoconf libpcap-devel pcre2-devel luajit-devel openssl-devel zlib-devel hwloc-devel pkgconf-pkg-config
```
La práctica también contempla libdnet, libdaq y, como mejoras opcionales de rendimiento, Ragel/Hyperscan. Verifica sus dependencias y las versiones exigidas por la versión de Snort seleccionada.

### Componentes opcionales de la compilación

En el escenario de compilación que utiliza Ragel e Hyperscan, prepara sus versiones compatibles antes de compilar Snort. La práctica emplea Ragel 6.10. Descarga el archivo desde su [sitio oficial](https://www.colm.net/open-source/ragel/), verifica su origen y realiza la compilación en una carpeta de trabajo:

```bash
tar -xzf ragel-6.10.tar.gz
cd ragel-6.10
./configure
make -j"$(nproc)"
sudo make install
ragel --version
```

Para Hyperscan, consulta sus [requisitos de compilación](https://github.com/intel/hyperscan) y selecciona una versión compatible con Snort y tu arquitectura:

```bash
git clone https://github.com/intel/hyperscan.git
cd hyperscan
cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr/local -DBUILD_STATIC_AND_SHARED=1
cmake --build build -j"$(nproc)"
sudo cmake --install build
sudo ldconfig
```

No continúes si hay dependencias sin resolver.

## 2. Compilar libdnet y DAQ
Trabaja con código fuente revisado y versiones etiquetadas según los requisitos del release de Snort 3.
```bash
mkdir -p "$HOME/src"
cd "$HOME/src"
git clone https://github.com/dugsong/libdnet.git
cd libdnet
# Seleccionar la versión compatible desde las etiquetas del proyecto.
./configure --without-check
make -j"$(nproc)"
sudo make install
sudo ldconfig
cd ..
git clone https://github.com/snort3/libdaq.git
cd libdaq
./bootstrap
./configure
make -j"$(nproc)"
sudo make install
sudo ldconfig
```
En caso de que el proyecto de libdnet requiera generar configure, sigue sus instrucciones de bootstrap. No ignores fallos de compilación.

## 3. Compilar Snort
```bash
cd "$HOME/src"
git clone https://github.com/snort3/snort3.git
cd snort3
export PKG_CONFIG_PATH="/usr/local/lib/pkgconfig:/usr/local/lib64/pkgconfig:${PKG_CONFIG_PATH:-}"
./configure_cmake.sh --prefix=/usr/local/snort
cd build
make -j"$(nproc)"
sudo make install
sudo ldconfig
/usr/local/snort/bin/snort -V
```
Configura HOME_NET en snort.lua para representar el segmento del laboratorio.

## 4. Cargar reglas locales y observar eventos
Vuelve a la carpeta de la práctica 6.3, donde está `local.rules`. Ajusta la IP de destino de las cuatro reglas al equipo observado. Carga el archivo una sola vez mediante `-R` y evita incluirlo también en `snort.lua`. Identifica la interfaz antes de iniciar la captura.
```bash
ip -br link
sudo /usr/local/snort/bin/snort -T -c /usr/local/snort/etc/snort/snort.lua -R "$PWD/local.rules"
sudo /usr/local/snort/bin/snort -c /usr/local/snort/etc/snort/snort.lua -R "$PWD/local.rules" -i ens33 -A alert_fast
```
Ejecuta estos comandos desde el directorio que contiene local.rules y sustituye ens33 por la interfaz de la prueba. Genera ICMP y conexiones de servicio desde otro nodo de tu laboratorio. Consulta las alertas de Snort y distingue eventos de simple conectividad de una detección de ataque.

## Comprobaciones

```bash
/usr/local/snort/bin/snort -V
ip -br link
```
Verifica que snort -T acepta la configuración y que las reglas locales emiten eventos relacionados con tráfico de prueba.

## Seguridad y recuperación

Capturar solo tráfico autorizado y no publicar payloads o datos sensibles. Mantener la configuración y los logs con permisos mínimos.

[Volver a la práctica](README.md)
