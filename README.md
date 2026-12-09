# Gestor de Notas Estudiantiles

Aplicación web desarrollada en Python para registrar estudiantes, administrar sus calificaciones y calcular automáticamente su promedio académico.

## Funcionalidades

- Registrar estudiantes con tres calificaciones.
- Consultar el listado de estudiantes.
- Editar y eliminar registros (CRUD).
- Calcular el promedio de las tres notas.
- Determinar si el estudiante aprueba (promedio mayor o igual a 3.0) o reprueba.
- Consultar el estudiante con mejor promedio.
- Guardar la información en una base de datos SQLite.

## Tecnologías utilizadas

- **Python:** lógica y procesamiento de datos.
- **Flask:** servidor web y API.
- **HTML, CSS y JavaScript:** interfaz web.
- **SQLite:** almacenamiento persistente de estudiantes.

## Estructura del proyecto

```text
gestor-notas/
├── app.py                  # Servidor Flask y API REST
├── database.py             # Persistencia en SQLite
├── operaciones.py          # Cálculo de promedios y estados
├── requirements.txt
├── Dockerfile              # Imagen de la aplicación
├── docker-compose.yml      # Despliegue de la aplicación (puerto 5000)
├── docker-compose.ci.yml   # Ajuste de volumen para el despliegue desde Jenkins
├── Jenkinsfile             # Pipeline de integración continua (Jenkins)
├── .travis.yml             # Integración continua en Travis CI
├── .github/workflows/ci.yml # Integración continua en GitHub Actions
├── CHANGELOG.md            # Historial de cambios
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── tests/                  # Pruebas unitarias (unittest)
│   ├── test_operaciones.py
│   └── test_app.py
└── jenkins/                # Servidor Jenkins en contenedor
    ├── Dockerfile
    ├── docker-compose.yml
    └── plugins.txt
```

## Instalación y ejecución

**1.** Descargar o clonar el repositorio.

**2.** Abrir la carpeta del proyecto en Visual Studio Code.

**3.** Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

**4.** Ejecutar la aplicación:

```bash
python app.py
```

**5.** Abrir en el navegador:

http://127.0.0.1:5000

## Base de datos y persistencia

La aplicación utiliza SQLite para almacenar los estudiantes y sus notas.

La base de datos se crea automáticamente en `datos/gestor_notas.db` cuando se inicia el sistema por primera vez.

Los registros permanecen guardados aunque se cierre y vuelva a ejecutar la aplicación.

## Pruebas

```bash
python -m unittest discover -s tests -t . -v
```

Las pruebas usan una base de datos temporal, por lo que no modifican `datos/gestor_notas.db`.

## Ejecución con Docker (Entrega 1)

```bash
docker compose up -d --build
```

La aplicación queda disponible en http://localhost:5000 y su estado en http://localhost:5000/api/health.

## Integración continua con Jenkins (Entrega 2)

### 1. Levantar Jenkins

```bash
cd jenkins
docker compose up -d --build
```

- Interfaz: http://localhost:8081
- Contraseña inicial: `docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword`

La imagen incluye Java 21, el cliente de Docker, Docker Compose y los plugins Git, Pipeline, Docker Pipeline y GitHub. Jenkins usa el Docker del equipo a través del socket `/var/run/docker.sock`.

### 2. Crear el job

1. *Nueva tarea* → nombre `gestor-notas` → tipo **Pipeline**.
2. En *Pipeline*, elegir **Pipeline script from SCM** → SCM **Git**.
3. Repository URL: `https://github.com/arec25/gestor-notas.git` (público, sin credenciales).
4. Branch: `*/main` · Script Path: `Jenkinsfile`.
5. Guardar y pulsar **Construir ahora**.

### 3. Etapas del pipeline

| Etapa | Qué hace | Comando principal |
|---|---|---|
| Checkout | Descarga el repositorio | `checkout scm` |
| Build | Construye la imagen | `docker build -t gestor-notas:2.0 .` |
| Test | Ejecuta las pruebas dentro de la imagen | `docker run --rm gestor-notas:2.0 python -m unittest discover -s tests -t . -v` |
| Deploy | Levanta el servicio | `docker compose -p gestor-notas -f docker-compose.yml -f docker-compose.ci.yml up -d --no-build` |
| Verify | Comprueba que `/api/health` responde | `docker inspect` (healthcheck) + `docker exec ... /api/health` |

El pipeline revisa GitHub cada 5 minutos (polling) y se ejecuta solo si hay commits nuevos.

### Respaldo de Jenkins

Toda la configuración vive en el volumen `jenkins_home`. **No usar `docker compose down -v`**, porque borra ese volumen. Para respaldarlo:

```bash
docker run --rm -v jenkins_jenkins_home:/datos -v "$(pwd)":/respaldo alpine tar czf /respaldo/jenkins_home.tar.gz -C /datos .
```

### Problemas comunes

| Problema | Solución |
|---|---|
| `permission denied ... docker.sock` | En Linux, exportar `DOCKER_GID=$(stat -c %g /var/run/docker.sock)` y recrear Jenkins. |
| `port is already allocated` (5000 u 8081) | Detener el contenedor que usa ese puerto o cambiar el puerto publicado. |
| `container name "/gestor-notas" is already in use` | La etapa Deploy ya lo elimina; si persiste: `docker rm -f gestor-notas`. |
| Verify falla por tiempo | Revisar `docker logs gestor-notas`. |

## Integración continua con Travis CI (Entrega 3)

El archivo `.travis.yml` se ejecuta en cada push a la rama `main`: instala Flask con `requirements.txt` y ejecuta las pruebas unitarias con Python 3.12.

## Integración continua con GitHub Actions (Entrega 3)

CloudBees descontinuó CodeShip en enero de 2026, por lo que se usa GitHub Actions como alternativa. El workflow `.github/workflows/ci.yml` se ejecuta en cada push y pull request a `main`, y también a mano desde la pestaña Actions:

1. Construye la imagen `gestor-notas:2.0`.
2. Ejecuta las pruebas dentro del contenedor.
3. Levanta la aplicación y comprueba que `/api/health` responde.

## Verificación de integración conjunta (Entrega 3)

Se realiza una prueba de integración continua para comprobar la activación automática de Jenkins, Travis CI y GitHub Actions a partir de un mismo commit en la rama main del repositorio.

La prueba se realiza mediante un cambio controlado en la documentación, sin modificar la lógica funcional de la aplicación.
