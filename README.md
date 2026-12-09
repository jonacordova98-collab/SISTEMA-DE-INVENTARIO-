# Sistema de Inventario

Sistema de consola desarrollado en Python para registrar y controlar productos.

## Requisitos

- Python 3.10 o superior

No requiere librerías externas.

## Ejecución

Desde la raíz del repositorio:

```bash
python inventario.py
```

## Funcionalidades

- Registrar, listar, buscar, actualizar y eliminar productos.
- Registrar entradas y salidas de inventario.
- Validar cantidades y evitar valores negativos.
- Mostrar productos con stock menor a cinco unidades.
- Guardar automáticamente la información en `data/inventario.json`.

## Estructuras aplicadas

- Condicionales `if`, `elif` y `else`.
- Bucles `while` y `for`.
- Listas y diccionarios.
- Funciones para organizar el programa.
- Manejo básico de errores y persistencia con JSON.

## Datos de prueba

El archivo `data/inventario.json` contiene productos iniciales. Puedes modificarlo o eliminarlo para comenzar con un inventario vacío.
