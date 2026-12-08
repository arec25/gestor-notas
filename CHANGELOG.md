# Historial de cambios — gestor-notas

Registro de los cambios del proyecto, agrupados por entrega. Los autores corresponden
a los commits del repositorio https://github.com/arec25/gestor-notas.

## Entrega 3 — Travis CI y GitHub Actions

- Se agrega `.travis.yml`: Travis CI instala las dependencias y ejecuta las pruebas en cada push a `main`.
- Se agrega `.github/workflows/ci.yml`: GitHub Actions construye la imagen, ejecuta las pruebas en el contenedor y verifica `/api/health`. Reemplaza a CodeShip, descontinuado por CloudBees en enero de 2026.
- Se agrega este historial de cambios y se actualiza el README.

## Entrega 2 — Jenkins (23/11/2026)

- `d8277d1` Angel Encinales: Jenkinsfile con las etapas Checkout, Build, Test, Deploy y Verify; carpeta `jenkins/` (imagen, Docker Compose y plugins); pruebas unitarias en `tests/`; `docker-compose.ci.yml`; README actualizado.

## Entrega 1 — Aplicación y contenedores (09/11/2026 – 10/11/2026)

- `9a67685` Juan Ospina Delgadillo: Dockerfile, Docker Compose y `.dockerignore`.
- `79dc33d` Luis Castañeda: README con la descripción de la aplicación web.
- `9ba530c` Luis Castañeda: se elimina el archivo CSV y el almacenamiento pasa a SQLite.
- `7ba47ed` Luis Castañeda: se elimina el programa antiguo de consola.
- `5e9d6b9` Luis Castañeda: interfaz web y persistencia en SQLite.
- `238dbc8` Angel Encinales: subida inicial del proyecto (programa de consola en Python).
