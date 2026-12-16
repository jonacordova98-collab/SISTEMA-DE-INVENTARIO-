# Sistema de Gestión de Inventario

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

## Proyecto integrador

- [Documento del proyecto](PROYECTO_INTEGRADOR.md)
- [Cronograma de ocho semanas](PLAN_OCHO_SEMANAS.md)
- [Estructura de la presentación final](PRESENTACION_FINAL.md)

## Entregables técnicos

- [Código del programa](inventario.py)
- [Diagramas de flujo](diagramas/flujo_sistema.md)
- [Guion del video explicativo](guiones/video_explicativo.md)
- [Guion del video demostrativo](guiones/video_demostrativo.md)

## Datos de prueba

El archivo `data/inventario.json` contiene productos iniciales. Puedes modificarlo o eliminarlo para comenzar con un inventario vacío.
