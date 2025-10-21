# Changelogv1.0.0 - Versión Inicial

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.2.0] 2025-10-21

### Added
- Función `eliminar_tarea()` para remover tareas de la lista
- Validación de entrada para evitar errores al eliminar
- Opción 3 en el menú para eliminar tareas

### Changed
- Menú actualizado con cuatro opciones en lugar de tres
- Numeración del menú reorganizada

### Fixed
- Manejo de excepciones al introducir valores no numéricos

## [1.1.0] - 2025-10-21  

### Added
- Función `listar_tareas()` para mostrar todas las tareas
- Función `añadir_tarea()` para crear nuevas tareas
- Lista global `tareas` para almacenar las tareas en memoria
- Bucle principal del menú para interacción continua

### Changed
- Menú ahora es completamente funcional e interactivo
- El programa no termina después de cada operación

### Fixed
- N/A

## [1.0.0] - 2025-10-21

### Added
- Estructura inicial del proyecto
- Script Python básico (`app.py`)
- Menú interactivo con tres opciones
- README con información del proyecto
- Permisos de ejecución en el script

### Changed
- N/A

### Deprecated
- N/A

### Removed
- N/A

### Fixed
- N/A

### Security
- N/A

---

## Formato de Versionado

Este proyecto sigue [Semantic Versioning](https://semver.org/):

- **MAJOR** (X.0.0): Cambios incompatibles con versiones anteriores
- **MINOR** (x.Y.0): Nueva funcionalidad compatible con versiones anteriores
- **PATCH** (x.y.Z): Correcciones de bugs compatibles con versiones anteriores

## Tipos de Cambios

- **Added** - Nuevas funcionalidades
- **Changed** - Cambios en funcionalidades existentes
- **Deprecated** - Funcionalidades que serán eliminadas en próximas versiones
- **Removed** - Funcionalidades eliminadas
- **Fixed** - Correcciones de bugs
