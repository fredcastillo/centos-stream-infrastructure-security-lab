# Laboratorio 6.3 — Instalación y configuración de Snort 3

[Inicio](../../README.md) · [Módulo 06](../README.md) · [Catálogo audiovisual](../../docs/video-index.md)

## Objetivo

Compilar Snort 3 y sus componentes de adquisición, establecer reglas locales y observar alertas sobre tráfico generado en una red propia.

## Entorno

CentOS Stream 10; NIC de laboratorio; recursos de compilación; repositorios EPEL/CRB cuando estén disponibles; tráfico de prueba autorizado.

## Implementación

Snort 3 observa tráfico visible desde una interfaz de captura y lo evalúa frente a reglas. El laboratorio prepara dependencias y DAQ, compila el motor y añade reglas locales para generar alertas con tráfico de prueba controlado.

### Secuencia de trabajo

1. Preparar herramientas y dependencias de compilación; construir los componentes de adquisición de datos.
2. Compilar Snort y comprobar su versión, configuración e interfaz de escucha.
3. Cargar las reglas locales y producir tráfico autorizado; relacionar los eventos con la regla que los identifica.

### Consideraciones técnicas

DAQ conecta el motor con el mecanismo de adquisición de paquetes. La elección de interfaz y la red observada condicionan qué puede detectar Snort. Esta práctica se centra en IDS y eventos, no en afirmar bloqueo automático de tráfico.

[Consultar el procedimiento completo, comandos y configuración](procedure.md).

### Archivos del laboratorio

- [local.rules](local.rules)

## Demostración

<p align="center"><a href="https://www.youtube.com/watch?v=ApnoJpPt6Ys"><img src="https://i.ytimg.com/vi/ApnoJpPt6Ys/hqdefault.jpg" alt="Video 6.3: Instalación y configuración de Snort 3" width="420"></a></p>

[Ver laboratorio 6.3 en YouTube](https://www.youtube.com/watch?v=ApnoJpPt6Ys)

| Vista previa | Qué observar en la grabación |
|:---:|---|
| <a href="https://www.youtube.com/watch?v=ApnoJpPt6Ys&amp;t=1649s"><img src="../../assets/frames/6.3-1649.jpg" alt="Identificador de regla · 27:29" width="238"></a> | **[27:29 · Identificador de regla](https://www.youtube.com/watch?v=ApnoJpPt6Ys&t=1649s)**<br>En el editor se revisan las reglas locales. Cada SID permite relacionar un aviso con su regla, incluso si varias observan la misma dirección. |
| <a href="https://www.youtube.com/watch?v=ApnoJpPt6Ys&amp;t=1780s"><img src="../../assets/frames/6.3-1780.jpg" alt="Inicio de las pruebas · 29:40" width="238"></a> | **[29:40 · Inicio de las pruebas](https://www.youtube.com/watch?v=ApnoJpPt6Ys&t=1780s)**<br>Con el sensor en ejecución, genera tráfico de prueba en la red aislada. Contrasta la hora, el protocolo y el SID con el evento esperado antes de interpretar una alerta. |

## Validación

```bash
/usr/local/snort/bin/snort -V
ip -br link
```
Verifica que snort -T acepta la configuración y que las reglas locales emiten eventos relacionados con tráfico de prueba.

### Interpretación de la comprobación

Una alerta indica que Snort observó tráfico compatible con una regla, no necesariamente un compromiso del sistema. Validar el motor, la configuración y la visibilidad del tráfico antes de interpretar eventos.

## Diagnóstico y resolución de problemas

Si faltan bibliotecas, revisa la salida de configure y pkg-config; ejecuta ldconfig después de instalar. Si no hay eventos, comprueba la NIC, IP destino y la visibilidad del tráfico.

## Consideraciones de seguridad

Capturar solo tráfico autorizado y no publicar payloads o datos sensibles. Mantener la configuración y los logs con permisos mínimos.

## Navegación

[Índice del módulo](../README.md) · [Anterior: 6.2](../6.2-firewall-iptables/README.md) · [Siguiente: 6.4](../6.4-ssh-two-factor/README.md)
