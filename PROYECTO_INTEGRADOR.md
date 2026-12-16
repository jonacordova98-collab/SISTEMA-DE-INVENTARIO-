# Proyecto Integrador: Sistema de Gestión de Inventario

**Integrantes:** Completar con los nombres de los integrantes.

**Fecha:** 13 de diciembre de 2026

**Asignatura:** Lógica de Programación

## 1. Nombre del proyecto

**Sistema de Gestión de Inventario**

## 2. Descripción del problema

En pequeños negocios, el control manual de productos puede generar errores en las cantidades disponibles, dificultades para localizar artículos y decisiones tardías ante faltantes de stock. Los registros en papel o hojas dispersas tampoco garantizan que la información esté disponible de manera inmediata y organizada.

Este proyecto busca analizar ese problema y desarrollar una solución informática que permita registrar productos, controlar entradas y salidas, actualizar información y consultar existencias desde una aplicación de consola.

## 3. Propósito del proyecto

- Analizar el impacto de las nuevas tecnologías en la sociedad.
- Aplicar conocimientos de diseño, programación y arquitectura de software.
- Desarrollar un sistema funcional basado en una problemática definida.
- Integrar los contenidos adquiridos durante las cuatro unidades del curso.
- Reflexionar sobre el uso responsable y el futuro de la tecnología en el entorno real.

## 4. Objetivos específicos

- Identificar las operaciones necesarias para administrar un inventario.
- Diseñar diagramas de flujo y representar la arquitectura de la solución.
- Configurar GitHub y el entorno de desarrollo Python.
- Implementar funciones de registro, consulta, actualización y eliminación de productos.
- Aplicar condicionales, bucles, listas, diccionarios y validaciones.
- Registrar entradas y salidas de stock y alertar sobre existencias bajas.
- Presentar el funcionamiento del sistema mediante demostraciones y documentación técnica.

## 5. Funcionalidades desarrolladas

- Registrar productos con código, nombre, cantidad y precio.
- Impedir códigos repetidos y cantidades negativas.
- Mostrar el inventario completo.
- Buscar productos por código o nombre.
- Actualizar nombre, cantidad y precio.
- Eliminar productos previa confirmación.
- Registrar entradas de mercancía.
- Registrar salidas sin permitir cantidades superiores al stock disponible.
- Mostrar productos con menos de cinco unidades.
- Guardar y cargar los datos automáticamente desde un archivo JSON.

## 6. Relación con las cuatro unidades

### Unidad 1: Diseño y análisis

Se identificó el problema, se definieron los requerimientos y se elaboraron diagramas de flujo para las operaciones principales del sistema y el control de stock.

### Unidad 2: Configuración e inicio del desarrollo

Se creó el repositorio en GitHub, se configuró Python y Visual Studio Code, y se inició la organización de los archivos del proyecto.

### Unidad 3: Desarrollo del software

Se implementaron condicionales `if`, `elif` y `else`, bucles `while` y `for`, funciones, listas, diccionarios y validación de datos. El código se organizó en funciones para facilitar su comprensión y mantenimiento.

### Unidad 4: Integración y presentación

Se integró la persistencia de datos mediante JSON, se completó la documentación, se relacionó el software con los diagramas y se preparó la presentación final.

## 7. Explicación del sistema desarrollado

El programa inicia cargando el inventario desde `data/inventario.json`. Luego muestra un menú repetitivo que permite elegir entre ocho operaciones. Cada opción ejecuta una función específica y guarda los cambios realizados cuando corresponde.

El menú se controla con el bucle `while True` y una estructura condicional que dirige la opción seleccionada a la operación correspondiente. Las entradas numéricas pasan por una validación antes de agregarse al sistema, mientras que las búsquedas recorren las listas y comparan códigos o nombres.

## 8. Impacto de la tecnología en la sociedad

El sistema demuestra que una solución informática puede optimizar procesos cotidianos, reducir errores de conteo y mejorar la disponibilidad de la información. También facilita el acceso a datos actualizados y permite una toma de decisiones más rápida.

Sin embargo, su implementación debe considerar la seguridad de la información, la protección de datos comerciales, el respaldo de la información y la capacitación de los usuarios. Una herramienta tecnológica no reemplaza la responsabilidad humana: el personal sigue siendo necesario para supervisar operaciones, validar cambios y prevenir usos indebidos.

## 9. Herramientas utilizadas

- Python 3.
- Visual Studio Code.
- Terminal del sistema.
- Git y GitHub.
- Archivo JSON para persistencia de datos.
- Mermaid para diagramas de flujo.
- Markdown para documentación.

## 10. Conclusión

El Sistema de Gestión de Inventario permite aplicar los conocimientos adquiridos para resolver una necesidad concreta. El proyecto evidencia el funcionamiento de las estructuras lógicas, la organización modular del código y la relación entre el diseño y la implementación.

Como mejoras futuras se recomienda incorporar autenticación, una interfaz gráfica o web, reportes históricos, respaldos automáticos y una base de datos. Estas ampliaciones permitirían usar el sistema en empresas con mayores volúmenes de información y varios usuarios.

## 11. Referencias y recursos del proyecto

- [Código del programa](inventario.py)
- [Diagramas de flujo](diagramas/flujo_sistema.md)
- [Guion del video explicativo](guiones/video_explicativo.md)
- [Guion del video demostrativo](guiones/video_demostrativo.md)
- [Datos iniciales](data/inventario.json)
