# Privacy Analyzer  
**Escáner de datos sensibles en código — 100% local y sin uso de APIs**

Privacy Analyzer es una herramienta de análisis estático (SAST) diseñada para detectar información sensible dentro de repositorios de código. Todo el procesamiento se realiza de manera local, sin conexiones externas y sin enviar datos a terceros.

El objetivo del proyecto es ofrecer una solución simple, rápida y confiable para prevenir la exposición de credenciales, secretos y datos personales antes de subir cambios a un repositorio.

---

## Características principales

- Escaneo completamente offline.  
- Análisis recursivo de directorios.  
- Detección por patrones (regex) y heurísticas.  
- Detección por entropía (identificación de posibles secretos).  
- Informe HTML visual y fácil de leer.  
- Clasificación de severidad.  
- Estructura modular para extender reglas y patrones.  

---

## ¿Qué tipos de datos detecta?

Privacy Analyzer incluye reglas para identificar:

- Direcciones de correo electrónico.  
- DNI o CUIT (Argentina).  
- Claves API comunes (por ejemplo, sk-..., ghp_...).  
- Tokens JWT.  
- Contraseñas hardcodeadas.  
- IPs privadas (rango 10.x.x.x, 172.16.x.x, 192.168.x.x).  
- Cadenas de alta entropía (posibles secretos).  

Las reglas se encuentran en:
privacy_analyzer/detector/patterns.yaml


Pueden modificarse, ampliarse o personalizarse según las necesidades del proyecto.

---

## Instalación

Privacy Analyzer utiliza `pyproject.toml` como archivo de configuración estándar. Para instalarlo localmente: pip install .


También es posible instalarlo en modo editable para desarrollo: pip install -e .


---

## Uso

Para ejecutar un análisis sobre un directorio:
 python -m privacy_analyzer scan <ruta>

 
Ejemplo:

python -m privacy_analyzer scan .

Tras finalizar el escaneo, se genera un informe HTML en la carpeta:

output/report.html


Este informe contiene:

- Archivo escaneado  
- Línea del hallazgo  
- Tipo de dato detectado  
- Severidad  
- Recomendación para mitigación  

---

## Estructura del proyecto

privacy_analyzer/
│
├── privacy_analyzer/
│ ├── cli.py # CLI principal con Typer
│ ├── scanner.py # Recorre directorios y selecciona archivos a analizar
│ ├── report.py # Genera el reporte HTML
│ ├── entropy.py # Cálculo de entropía de Shannon
│ ├── detector/
│ │ ├── matcher.py # Motor principal de detección
│ │ ├── heuristics.py # Reglas complementarias
│ │ ├── patterns.yaml # Patrones de detección editables
│ │ └── init.py
│ └── init.py
│
├── templates/
│ └── report.html # Plantilla del reporte (Jinja2)
│
├── tests/
│ ├── test_entropy.py # Pruebas unitarias
│ └── sample_code/
│ └── bad_credentials.py
│
├── output/ # Reportes generados (ignorado por Git)
├── README.md
├── LICENSE
├── requirements.txt
└── pyproject.toml


---

## Cómo funciona internamente

### 1. Scanner  
Recorre el sistema de archivos, excluye directorios irrelevantes (por ejemplo, `.git`, `node_modules`) y selecciona únicamente archivos compatibles para análisis: `.py`, `.js`, `.ts`, `.env`, `.yaml`, etc.

### 2. Matcher  
Aplica patrones definidos en `patterns.yaml`, heurísticas adicionales y un cálculo de entropía para detectar posibles secretos.

Cada hallazgo se normaliza en una estructura uniforme que incluye:

- Tipo de hallazgo  
- Severidad  
- Línea y contenido relevante  
- Recomendación  
- Patrón que lo disparó  

### 3. Report Generator  
Genera un informe estructurado utilizando Jinja2, con formato pensado para equipos de desarrollo y seguridad.

---

## Extensión y personalización

Es sencillo:

- Agregar nuevos patrones en `patterns.yaml`.  
- Crear nuevas heurísticas.  
- Ajustar niveles de severidad.  
- Modificar la plantilla HTML del reporte.  
- Integrar nuevos formatos de salida.  

---

## Roadmap

- Exportación CSV / JSON.  
- Integración como hook de pre-commit.  
- Módulo de exclusión por patrones (similar a .gitignore).  
- Reglas personalizadas por usuario.  

---

## Contribuciones

Las contribuciones son bienvenidas mediante Pull Requests.

---

## Licencia

Este proyecto está disponible bajo la licencia MIT.  
El archivo `LICENSE` se encuentra en la raíz del repositorio.








