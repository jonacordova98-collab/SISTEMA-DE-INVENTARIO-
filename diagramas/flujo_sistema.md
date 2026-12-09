# Diagramas de flujo

## 1. Flujo general del sistema

```mermaid
flowchart TD
    A[Inicio] --> B[Cargar inventario]
    B --> C[Mostrar menú]
    C --> D{Seleccionar opción}
    D -->|1| E[Registrar producto]
    D -->|2| F[Listar productos]
    D -->|3| G[Buscar producto]
    D -->|4| H[Actualizar producto]
    D -->|5| I[Eliminar producto]
    D -->|6| J[Registrar entrada]
    D -->|7| K[Registrar salida]
    D -->|8| L[Mostrar stock bajo]
    D -->|0| M[Salir]
    E --> N[Guardar datos]
    F --> C
    G --> C
    H --> N
    I --> N
    J --> N
    K --> N
    L --> C
    N --> C
    M --> O[Fin]
```

## 2. Registrar una entrada

```mermaid
flowchart TD
    A[Inicio] --> B[Solicitar código]
    B --> C{¿Producto existe?}
    C -->|No| D[Mostrar producto no encontrado]
    D --> E[Fin]
    C -->|Sí| F[Solicitar cantidad]
    F --> G{¿Cantidad válida?}
    G -->|No| H[Mostrar error]
    H --> F
    G -->|Sí| I[Sumar cantidad al stock]
    I --> J[Guardar inventario]
    J --> E
```

## 3. Registrar una salida

```mermaid
flowchart TD
    A[Inicio] --> B[Solicitar código]
    B --> C{¿Producto existe?}
    C -->|No| D[Mostrar producto no encontrado]
    D --> E[Fin]
    C -->|Sí| F[Solicitar cantidad]
    F --> G{¿Cantidad válida y disponible?}
    G -->|No| H[Mostrar error o stock insuficiente]
    H --> E
    G -->|Sí| I[Restar cantidad del stock]
    I --> J[Guardar inventario]
    J --> E
```
