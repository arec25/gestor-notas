// Pipeline de integración continua del proyecto gestor-notas.
// Etapas: Checkout -> Build -> Test -> Deploy -> Verify
pipeline {
    agent any

    environment {
        IMAGEN   = 'gestor-notas'
        VERSION  = '2.0'
        PROYECTO = 'gestor-notas'
        COMPOSE  = 'docker compose -p gestor-notas -f docker-compose.yml -f docker-compose.ci.yml'
    }

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        disableConcurrentBuilds()
    }

    triggers {
        // Polling: revisa GitHub cada 5 minutos y ejecuta el pipeline si hay commits nuevos.
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                // Descarga el código del repositorio configurado en el job.
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Build') {
            steps {
                // Construye la imagen con el Dockerfile del repositorio.
                sh 'docker build -t ${IMAGEN}:${VERSION} -t ${IMAGEN}:build-${BUILD_NUMBER} .'
            }
        }

        stage('Test') {
            steps {
                // Ejecuta las pruebas unitarias dentro de la imagen recién construida.
                sh 'docker run --rm ${IMAGEN}:${VERSION} python -m unittest discover -s tests -t . -v'
            }
        }

        stage('Deploy') {
            steps {
                // Si existe un contenedor gestor-notas creado a mano (Entrega 1), se reemplaza.
                sh 'docker rm -f gestor-notas || true'
                sh '${COMPOSE} up -d --no-build'
            }
        }

        stage('Verify') {
            steps {
                // Espera a que el healthcheck del contenedor reporte "healthy" (máximo 90 s)
                // y luego consulta /api/health desde dentro del contenedor.
                sh '''
                    for i in $(seq 1 18); do
                        ESTADO=$(docker inspect --format '{{.State.Health.Status}}' gestor-notas)
                        echo "Intento $i: estado del contenedor = $ESTADO"
                        if [ "$ESTADO" = "healthy" ]; then break; fi
                        sleep 5
                    done
                    [ "$ESTADO" = "healthy" ] || { echo "La aplicación no respondió a tiempo"; docker logs gestor-notas; exit 1; }
                    docker exec gestor-notas python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/api/health').read().decode())"
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline exitoso: gestor-notas está disponible en http://localhost:5000'
        }
        failure {
            echo 'El pipeline falló. Revisa la etapa marcada en rojo y su registro (Console Output).'
        }
        always {
            // Limpia imágenes sin etiqueta que quedan de construcciones anteriores.
            sh 'docker image prune -f || true'
        }
    }
}
