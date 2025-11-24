# Práctica 2.2 - Contenerización de la tienda

Este proyecto contiene la práctica 1.3 de la asignatura (tienda en Python con `TiendaService`) contenerizada con Docker.

## Construir la imagen Docker

Desde la raíz del repositorio, ejecutar:


Esto construye una imagen basada en `python:3.12-slim` instalando las dependencias de `requirements.txt` y copiando el código de la tienda.

## Ejecutar la aplicación en un contenedor


El contenedor ejecuta `python Tiendas_online/main.py`, que:

- Registra varios clientes y un administrador.
- Crea varios productos electrónicos y de ropa, además de un producto genérico.
- Añade los productos al inventario, crea algunos pedidos de ejemplo y actualiza el stock.
- Muestra por pantalla los usuarios, el inventario inicial, los pedidos y el inventario final.

## Variables de entorno

Actualmente la aplicación no requiere variables de entorno obligatorias para funcionar.
Toda la configuración usada en los ejemplos está codificada en `Tiendas_online/main.py`.

## Salida esperada

Al ejecutar el contenedor deberían verse en la consola:

- Una lista de clientes y el administrador con sus datos.
- Un listado del inventario inicial con los productos creados.
- Información de los pedidos procesados (cliente, productos, totales).
- Un inventario final donde se refleja la actualización de stock tras los pedidos.
