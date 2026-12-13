# Trámite documentario Usicayos

Prototipo de código abierto para explorar la gestión de expedientes en pequeñas instituciones del Perú. El repositorio se inició en 2021; esta implementación inicial corresponde a diciembre de 2026. No representa un sistema oficial ni cuenta con adopción institucional verificada.

## Funciones actuales
- Registro de asuntos y generación de códigos aleatorios.
- Consulta de expedientes por código y almacenamiento SQLite.
- Interfaz web local en español.

## Instalación local
Con Python 3.11 o superior:

```sh
python -m pip install -r requirements.txt
python app.py
```

Abrir http://127.0.0.1:5000. Para ejecutar pruebas: `python -m pytest`.

## Próximas etapas
Autenticación, roles, actualización de estados, auditoría, reportes, adjuntos y protección de datos. No usar datos reales ni desplegar públicamente este prototipo: todavía no tiene autenticación, protección CSRF ni controles de producción.

## Contribuciones
Se aceptan propuestas y reportes de errores mediante GitHub Issues.
