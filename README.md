# Proyecto Final - Sistemas Operativos II
## Implementación de una Infraestructura DevOps en la Nube

## Descripción
Infraestructura moderna basada en prácticas DevOps desplegada en Google Cloud Platform (GCP).

## Tecnologías Utilizadas
- **Cloud:** Google Cloud Platform (GCP)
- **Contenedores:** Docker, Docker Compose, Docker Swarm
- **Aplicación:** Python Flask, PostgreSQL
- **CI/CD:** GitHub Actions
- **Control de versiones:** GitHub
- **Monitoreo:** GCP Monitoring

## Arquitectura
- VM en GCP (e2-micro, us-central1-a)
- Aplicación Flask corriendo en Docker
- Base de datos PostgreSQL en contenedor
- Docker Swarm con 2 réplicas
- Pipeline CI/CD automatizado con GitHub Actions

## Acceso a la Aplicación
- **URL:** http://34.136.117.43:3000
- **Health check:** http://34.136.117.43:3000/health
- **Info:** http://34.136.117.43:3000/info

## Estructura del Proyecto
devops-proyecto-final/
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── docker-compose.yml
└── README.md

## Autor
José Daniel Fuentes Pérez
Sistemas Operativos II - 2026
