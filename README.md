# Catálogo de Documentos

Proyecto desarrollado para la asignatura DevOps,
semana 6 de IACC.

## Descripción

Aplicación web que permite consultar documentos
administrativos, sus categorías y el estado del servicio.

## Requisitos

- Git
- Docker Desktop
- Docker Compose
- Visual Studio Code

## Configuración

Copiar el archivo de variables de entorno:

```powershell
Copy-Item .env.example .env
```

## Ejecución

```powershell
docker compose up -d --build
```

Abrir http://localhost:8080

## Pruebas automatizadas

```powershell
docker compose run --rm --no-deps api python -m pytest tests/ -v
```

## Verificación

```powershell
docker compose config
docker compose ps
docker compose logs frontend
docker compose logs api
```

## Detención

```powershell
docker compose down
```

## Seguridad

Se utiliza .env.example con valores de ejemplo y
.gitignore para evitar publicar el archivo .env.
Los documentos utilizados contienen datos simulados.

## Resultados y mejoras

Las tres pruebas automatizadas locales fueron aprobadas.
Se comprobó la comunicación entre el frontend y la API.

Como mejora futura se propone incorporar más pruebas
automatizadas y un escaneo de vulnerabilidades.