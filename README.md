# Portal de Documentos Administrativos

Proyecto académico correspondiente a la Semana 6
de la asignatura DevOps - IACC 2026.

## Descripción

Aplicación web local que permite consultar un catálogo
simulado de documentos administrativos, buscar por nombre,
filtrar por categoría, visualizar versiones y comprobar
el estado de disponibilidad de la API.

## Arquitectura

- Frontend: HTML, CSS, JavaScript y Nginx Alpine.
- API: Python Flask y Gunicorn.
- Orquestación: Docker Compose.
- Control de versiones: Git y GitHub.
- Integración continua: GitHub Actions.
- Red interna: devops-net.
- Volumen: nginx-cache.

Flujo de comunicación:

Navegador -> Frontend Nginx -> API Flask

El frontend utiliza el puerto 8080 del anfitrión.
La API utiliza el puerto interno 5000 y no se publica
directamente al equipo anfitrión.

## Requisitos técnicos

- Git instalado.
- Cuenta activa en GitHub.
- Docker Desktop con Docker Compose.
- Visual Studio Code u otro editor.
- Navegador web.
- Conexión a Internet.
- PowerShell o terminal equivalente.

## Instalación y configuración

Clonar el repositorio:

```powershell
git clone https://github.com/vandamme355/s6-proyecto-devops.git
cd s6-proyecto-devops
```

Crear el archivo de variables de entorno:

```powershell
Copy-Item .env.example .env
```

Validar la configuración:

```powershell
docker compose config
```

## Ejecución local

Construir las imágenes e iniciar los servicios:

```powershell
docker compose up -d --build
```

Verificar el estado de los contenedores:

```powershell
docker compose ps
```

Abrir la aplicación:

http://localhost:8080

## Endpoints disponibles

| Endpoint | Método | Descripción |
|---|---|---|
| /health | GET | Estado operativo de la API |
| /api/documentos | GET | Catálogo de documentos |

Los endpoints son accesibles mediante el proxy
inverso de Nginx en el puerto 8080.

## Pruebas funcionales

Verificar disponibilidad de la API:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

Consultar el catálogo documental:

```powershell
Invoke-RestMethod http://localhost:8080/api/documentos
```

Comprobar comunicación interna:

```powershell
docker compose exec frontend wget -qO- http://api:5000/health
docker compose exec frontend wget -qO- http://api:5000/api/documentos
```

Ejecutar las pruebas unitarias desde PowerShell:

```powershell
docker compose run --rm --no-deps -v "${PWD}/api:/tests-project:ro" -w /tests-project api python -m unittest discover -s tests -v
```

## Revisión de logs

```powershell
docker compose logs --tail 20 frontend
docker compose logs --tail 20 api
```

## Detención del entorno

```powershell
docker compose down
```

## Integración continua

El pipeline se encuentra en:

.github/workflows/ci-pipeline.yml

Se activa mediante push y pull_request hacia main.

Etapas automatizadas:

1. Checkout del repositorio.
2. Configuración del entorno.
3. Validación de Docker Compose.
4. Construcción de imágenes.
5. Pruebas unitarias.
6. Pruebas de integración.
7. Revisión de logs.
8. Limpieza del entorno temporal.
9. Despliegue simulado.

El despliegue simulado no publica servicios
en servidores externos.

## Seguridad

- Exclusión del archivo .env mediante .gitignore.
- Publicación de .env.example con valores ficticios.
- Exclusión de archivos sensibles del contexto Docker
  mediante .dockerignore.
- API sin exposición directa del puerto 5000.
- Ejecución de la API con un usuario no privilegiado.
- Permisos mínimos en GitHub Actions.
- Utilización exclusiva de datos simulados.

## Resultados

Se verificaron satisfactoriamente tres ejecuciones
del pipeline mediante push, pull_request y push
posterior a la integración hacia main.

Las tres pruebas unitarias fueron aprobadas y
se comprobó la comunicación entre los servicios
en el entorno de integración continua.

## Mejoras futuras

- Incorporar escaneo de vulnerabilidades.
- Ampliar las pruebas automatizadas.
- Implementar monitoreo y alertas.
- Incorporar persistencia mediante una base de datos.
- Restringir el puerto del frontend al acceso local.
- Actualizar periódicamente las dependencias.

## Evidencias

Las capturas y registros técnicos se almacenan
en la carpeta evidencias/ previa revisión de
información sensible.

## Autor

Christian Rojas
Ingeniería en Informática
IACC - 2026
