# Sistema de Libros

## Descripción

Sistema de Libros es una aplicación web desarrollada con Flask como proyecto final del Punto 28. Permite registrar libros, buscarlos por nombre, visualizar la lista completa y eliminar registros utilizando una base de datos SQLite.

## Tecnologías utilizadas

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2

## Funcionalidades

- Página principal con la lista de libros.
- Registro de libros mediante un formulario (POST).
- Búsqueda de libros por nombre.
- Eliminación de libros registrados.
- Almacenamiento de la información en una base de datos SQLite.
- Diseño personalizado con CSS.

## Estructura del proyecto

```text
proyecto_final/
│
├── app.py
├── libros.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── agregar.html
│   └── buscar.html
│
└── static/
    └── css/
        └── estilos.css
```

## Cómo ejecutar el proyecto

1. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:

```bash
python app.py
```

3. Abrir el navegador y acceder a:

```text
http://127.0.0.1:5000
```

## Autor

Andres Dvid