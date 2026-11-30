# Asistente de Evaluación Regulatoria
## Fase III · Resultados y operación de una solución de inteligencia artificial

**Autora: Elizabeth Rivera Noguez**

**Universidad Tecmilenio | Maestría en Inteligencia Artificial | Gestión de proyectos de inteligencia artificial**

## Introducción y conclusiones ejecutivas

El proyecto desarrolla un asistente para clasificar preliminarmente la complejidad jurídico-regulatoria de iniciativas bancarias en México. Su finalidad es apoyar la priorización del análisis jurídico, no determinar incumplimientos normativos ni sustituir el criterio profesional.

En esta fase se evolucionó el prototipo hacia una solución reproducible mediante prácticas de MLOps, control de versiones, automatización de pruebas, contenedorización, monitoreo y auditoría. Se verificó un despliegue simulado en GitHub Actions.

La conclusión principal es que el prototipo pasó de una demostración local a un flujo automatizado, verificable y reproducible: las 27 pruebas se superaron en ambos entornos y las métricas de clasificación coincidieron. El modelo acertó 10 de 12 casos de evaluación; los cuatro casos de complejidad alta fueron identificados correctamente y los dos errores elevaron la complejidad esperada. Estos resultados respaldan la viabilidad técnica dentro del alcance académico, pero no acreditan desempeño en producción ni beneficios económicos medidos. El valor estratégico consiste en apoyar la priorización del análisis jurídico bajo supervisión humana.

| Resultado | Valor observado |
|---|---:|
| Ejemplos sintéticos | 60 |
| Entrenamiento / evaluación | 48 / 12 |
| Exactitud en evaluación | 83.33 % |
| F1 macro | 83.20 % |
| Pruebas automatizadas locales y CI | 27/27 en cada entorno |
| Duración de la ejecución exitosa de CI/CD | 83 segundos |
| Latencia promedio observada en CI | 3.265 ms (una solicitud) |

## Guía de evaluación y navegación del repositorio

Este repositorio concentra el código, los resultados, las evidencias y la documentación técnica y estratégica de la Fase III. El README desarrolla el contenido evaluable de los tres primeros criterios y contextualiza la presentación profesional. La documentación técnica y estratégica se desarrolla íntegramente en las secciones siguientes. La entrevista profesional grabada se encuentra disponible mediante un enlace externo a Google Drive.

| Criterio de evaluación | Ponderación | Contenido en GitHub |
|---|---:|---|
| Pipeline de IA (MLOps/GitOps) | 25 % | [Sección 1](#1-pipeline-automatizado-de-inteligencia-artificial) · [Workflow](.github/workflows/pipeline.yml) · [Ejecuciones](https://github.com/riveranelizabeth-ship-it/asistente-regulatorio-fase3/actions) · [PDF del pipeline](documentaci%C3%B3n/01_Pipeline_MLOps_GitOps.pdf) |
| Monitoreo, auditoría y optimización | 25 % | [Sección 2](#2-documento-técnico-de-operación) · [Resultados locales](resultados_v2/) · [Artefactos CI](artefactos_ci/) · [PDF de operación](documentaci%C3%B3n/02_Documento_Tecnico_Operacion.pdf) |
| Portafolio técnico-estratégico | 25 % | [Sección 3](#3-portafolio-técnico-estratégico) · [Evidencias](Evidencias_Fase3/) · [PDF del portafolio](documentaci%C3%B3n/03_Portafolio_Tecnico_Estrategico.pdf) |
| Presentación profesional | 25 % | [Sección 4](#4-presentación-profesional-y-preparación-para-la-industria) · [Entrevista profesional grabada (PPTX)](https://drive.google.com/file/d/1WY4ugscpgksRHkoYRobdPnCRsxNl0cPZ/view?usp=sharing) |

### Acceso directo a los entregables

- [PDF del pipeline](documentaci%C3%B3n/01_Pipeline_MLOps_GitOps.pdf)
- [PDF de operación](documentaci%C3%B3n/02_Documento_Tecnico_Operacion.pdf)
- [PDF del portafolio](documentaci%C3%B3n/03_Portafolio_Tecnico_Estrategico.pdf)
- [Entrevista profesional grabada (PPTX)](https://drive.google.com/file/d/1WY4ugscpgksRHkoYRobdPnCRsxNl0cPZ/view?usp=sharing)

La presentación grabada se conserva en formato PowerPoint conforme a la indicación del profesor. Por su tamaño (603.4 MB), se recomienda descargarla desde Google Drive y reproducirla en Microsoft PowerPoint con las narraciones e intervalos grabados.

### Índice de contenido

- [1. Pipeline automatizado de inteligencia artificial](#1-pipeline-automatizado-de-inteligencia-artificial): arquitectura, entrenamiento, CI/CD, versionado y pruebas.
- [2. Documento técnico de operación](#2-documento-técnico-de-operación): ejecución, monitoreo, auditoría, incidencias y mantenimiento.
- [3. Portafolio técnico-estratégico](#3-portafolio-técnico-estratégico): problema, tecnología, valor de negocio y gobernanza.
- [4. Presentación profesional](#4-presentación-profesional-y-preparación-para-la-industria): narrativa y defensa técnica.
- [5. Evidencias del proceso](#5-evidencias-del-proceso-de-desarrollo): índice de 19 capturas.
- [6. Conclusiones](#6-conclusiones) y [referencias](#referencias).

### Localización de archivos y resultados

| Recurso | Ubicación | Contenido |
|---|---|---|
| Automatización | [pipeline.yml](.github/workflows/pipeline.yml) | Configuración CI/CD |
| Servicio | [app_v2.py](app_v2.py) | API, validación, monitoreo y auditoría |
| Entrenamiento | [entrenar_modelo_v2.py](entrenar_modelo_v2.py) | Generación y evaluación del modelo |
| Datos | [datos_regulatorios.csv](datos/datos_regulatorios.csv) | 60 ejemplos sintéticos |
| Entorno | [Dockerfile.v2](Dockerfile.v2) · [dependencias](requirements_v2.txt) | Contenedor y bibliotecas |
| Pruebas | [Básicas](test_app_v2.py) · [Ampliadas](test_app_v2_ampliado.py) · [Datos y modelo](test_datos_modelo_v2.py) | 27 pruebas automatizadas |
| Resultados locales | [resultados_v2/](resultados_v2/) | Modelo, métricas y predicciones |
| Resultados automatizados | [artefactos_ci/](artefactos_ci/) | Paquetes de modelo, reporte XML y registros operativos |
| Ejecución de referencia | [GitHub Actions #3](https://github.com/riveranelizabeth-ship-it/asistente-regulatorio-fase3/actions/runs/46355246537) | Pipeline exitoso y artefactos |
| Evidencias | [Evidencias_Fase3/](Evidencias_Fase3/) | Capturas del desarrollo y las iteraciones |

## 1. Pipeline automatizado de inteligencia artificial

### 1.1 Evolución del proyecto

La Fase II estableció la viabilidad técnica mediante FastAPI, Docker y pruebas manuales. A partir de la retroalimentación recibida se amplió el conjunto de datos, se reforzó la validación de entradas, se incorporaron pruebas automatizadas y se mejoró la gestión de la carga del modelo. La Fase III integra estos elementos en un flujo automatizado y trazable. No se atribuye una mejora porcentual frente a la versión inicial porque no se dispone de una evaluación comparable bajo el mismo protocolo.

### 1.2 Arquitectura

```mermaid
flowchart TD
    A[Descripción del proyecto] --> B[FastAPI v2]
    B --> C[Validación y normalización]
    C --> D[Modelo de clasificación de texto]
    D --> E[Alto / Medio / Bajo]
    C --> F[Información insuficiente o rechazo de entrada]
    B --> G[Métricas y registros de auditoría]
    H[Dataset sintético] --> I[Entrenamiento y evaluación]
    I --> D
```

La representación textual mediante TF-IDF permite transformar descripciones en características numéricas. El modelo serializado se carga para realizar inferencias sin reentrenar por cada solicitud. La API expone resultados JSON y permite probar su comportamiento mediante Swagger. Docker encapsula el servicio y sus dependencias.

### 1.3 Flujo de integración y despliegue continuo

```mermaid
flowchart LR
    A[Commit en GitHub] --> B[Entorno Python]
    B --> C[Entrenamiento]
    C --> D[27 pruebas]
    D --> E[Versionado y SHA-256]
    E --> F[Artefactos]
    F --> G[Verificación de integridad]
    G --> H[Docker build y run]
    H --> I[Salud, predicción y métricas]
    I --> J[Auditoría y evidencias]
```

El [workflow](.github/workflows/pipeline.yml) se activa con cambios en `main`, solicitudes de incorporación de cambios y ejecución manual. La primera etapa instala dependencias, valida sintaxis, entrena, ejecuta pruebas y publica artefactos. La segunda depende de la primera, recupera el modelo validado, comprueba su integridad, construye la imagen Docker y verifica el servicio. Finalmente conserva registros y elimina el contenedor temporal.

Se seleccionó GitHub Actions por su integración con el repositorio y la posibilidad de reproducir el flujo sin infraestructura bancaria ni servicios productivos. Se aplican prácticas de GitOps mediante configuración declarativa versionada en Git y automatización basada en commits; no se implementó un reconciliador permanente de infraestructura. El despliegue continuo es simulado y temporal, no un servicio público persistente [1, 2].

### 1.4 Versionado y trazabilidad

El pipeline registra el SHA del commit en `version.txt`, genera `checksum.sha256` para el modelo y etiqueta la imagen Docker con el commit. Los paquetes se identifican mediante el número de ejecución y el intento. La verificación SHA-256 permite comprobar la integridad del archivo transferido, pero no sustituye controles de autenticidad, firma o seguridad de la cadena de suministro.

- [Resultados locales](resultados_v2/)
- [Artefactos conservados de CI](artefactos_ci/)
- [Historial de GitHub Actions](https://github.com/riveranelizabeth-ship-it/asistente-regulatorio-fase3/actions)
- [Ejecución exitosa de referencia](https://github.com/riveranelizabeth-ship-it/asistente-regulatorio-fase3/actions/runs/46355246537)

El paquete de modelo contiene el archivo serializado, métricas, predicciones, versión, checksum y reporte XML de pruebas. El paquete operativo contiene `prediccion.json`, `monitoreo.json` y `auditoria.log`. La conservación en el repositorio evita depender exclusivamente de la retención temporal de Actions.

### 1.5 Evaluación del modelo

Se utilizaron 60 ejemplos sintéticos, 48 para entrenamiento y 12 para evaluación, con cuatro ejemplos de prueba por categoría. Los resultados locales y automatizados coincidieron en las métricas observadas [3].

| Clase | Precisión | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Alto | 0.80 | 1.00 | 0.8889 | 4 |
| Medio | 0.75 | 0.75 | 0.75 | 4 |
| Bajo | 1.00 | 0.75 | 0.8571 | 4 |
| Macro | 0.85 | 0.8333 | 0.8320 | 12 |

Matriz de confusión (filas reales, columnas predichas):

| Real / predicha | Alto | Medio | Bajo |
|---|---:|---:|---:|
| Alto | 4 | 0 | 0 |
| Medio | 1 | 3 | 0 |
| Bajo | 0 | 1 | 3 |

Se clasificaron correctamente 10 de 12 ejemplos. Los dos errores elevaron la complejidad estimada: uno de Medio a Alto y otro de Bajo a Medio. Esto resulta interesante para una evaluación jurídica preliminar, pero no demuestra que el modelo sea conservador en escenarios nuevos. La muestra es pequeña y sintética; no permite inferir desempeño productivo.

### 1.6 Pruebas automatizadas

| Suite | Casos superados | Alcance |
|---|---:|---|
| `test_app_v2.py` | 3 | Salud, evaluación y entradas insuficientes o vacías |
| `test_app_v2_ampliado.py` | 15 | Inicio, carga del modelo, entradas inválidas, longitud, normalización y fallos controlados |
| `test_datos_modelo_v2.py` | 9 | Integridad, equilibrio, duplicados, particiones, modelo real y métricas |
| Total | 27 | Sin fallos, errores ni omisiones en CI |

El reporte XML de CI registra 0.939 segundos. Las pruebas de software verifican comportamientos definidos; no equivalen a una exactitud del modelo de 100 %. Las pruebas de datos y modelo complementan las pruebas de API [4].

## 2. Documento técnico de operación

### 2.1 Componentes y ejecución reproducible

| Componente | Función |
|---|---|
| `app_v2.py` | Servicio de clasificación, validación y observabilidad |
| `entrenar_modelo_v2.py` | Entrenamiento y exportación de resultados |
| `datos/datos_regulatorios.csv` | Dataset sintético versionado |
| `requirements_v2.txt` | Dependencias del entorno |
| `Dockerfile.v2` | Construcción de imagen del servicio |
| `resultados_v2/` | Modelo y evaluación local |
| `.github/workflows/pipeline.yml` | Automatización CI/CD |

Requisitos de reproducción: Python 3.13.5, Docker operativo y acceso al repositorio. Los comandos siguientes documentan el procedimiento de reproducción del prototipo.

```bash
git clone https://github.com/riveranelizabeth-ship-it/asistente-regulatorio-fase3.git
cd asistente-regulatorio-fase3
python3 -m pip install -r requirements_v2.txt
python3 -m pip install pytest==8.3.4 httpx==0.28.1
python3 entrenar_modelo_v2.py
python3 -m pytest test_app_v2.py test_app_v2_ampliado.py test_datos_modelo_v2.py -v
docker build -f Dockerfile.v2 -t asistente-regulatorio:v2 .
docker run --rm -p 8001:8001 asistente-regulatorio:v2
```

En otra terminal, la comprobación de salud y una inferencia pueden realizarse así:

```bash
curl --fail http://127.0.0.1:8001/salud
curl --fail -X POST http://127.0.0.1:8001/evaluar \
  -H 'Content-Type: application/json' \
  -d '{"descripcion":"Contratacion digital de creditos bancarios mediante biometria facial, firma electronica y decisiones automatizadas de inteligencia artificial."}'
curl --fail http://127.0.0.1:8001/metricas
```

Swagger está disponible en `http://127.0.0.1:8001/docs` mientras el servicio esté activo [5, 6]. El contenedor se detiene con Ctrl+C en la terminal donde se ejecuta.

### 2.2 Monitoreo y auditoría

| Endpoint | Función |
|---|---|
| `GET /` | Información inicial |
| `GET /salud` | Disponibilidad del modelo |
| `POST /evaluar` | Clasificación preliminar |
| `GET /metricas` | Indicadores operativos |

| Indicador | Local | CI/CD |
|---|---:|---:|
| Solicitudes evaluadas | 3 | 1 |
| HTTP 200 | 2 | 1 |
| HTTP 422 | 1 | 0 |
| Latencia promedio (ms) | 2.733 | 3.265 |
| Clasificaciones Alto / Bajo | 1 / 1 | 1 / 0 |

El HTTP 422 local correspondió a una entrada inválida rechazada de forma controlada. No constituye una caída del servicio. Las mediciones confirman la instrumentación, no una capacidad de carga ni un acuerdo de nivel de servicio. Los contadores observados corresponden a la ejecución del servicio; para producción se requeriría almacenamiento persistente y agregación de métricas.

Los registros estructurados incluyen identificador de solicitud, fecha UTC, versión del modelo, estado HTTP, latencia y clasificación. Esta información facilita reconstruir eventos sin necesidad de conservar la descripción completa en el registro de auditoría. La API utiliza el campo histórico `riesgo_identificado`, cuyo significado en este proyecto es complejidad jurídico-regulatoria, no probabilidad de incumplimiento.

### 2.3 Bitácora de decisiones e incidencias

| Evento | Hallazgo | Decisión y resultado |
|---|---|---|
| Evolución del modelo | Entrenamiento inicial limitado | Ampliación a 60 ejemplos y evaluación separada; exactitud observada de 83.33 % |
| Robustez de API | Entradas vacías o sin información útil | Validación y abstención; HTTP 422 o información insuficiente según el caso |
| Ejecución CI #1 | Python 3.13.5 no disponible en Ubuntu 26.04 | Fijar Ubuntu 24.04; etapa de entrenamiento superada |
| Ejecución CI #2 | curl 56, conexión reiniciada durante comprobación de salud | Incorporar reintentos ante errores de conexión y tiempos de espera; siguiente ejecución exitosa |
| Ejecución CI #3 | Ambos trabajos completados | Conservar artefactos y evidencia; 83 segundos totales |

La segunda incidencia fue compatible con una condición de arranque del servicio; el éxito posterior respalda el ajuste de disponibilidad, sin demostrar por sí solo la causa interna exacta. Las advertencias de obsolescencia de Node.js 20 en acciones utilizadas y la advertencia local de Starlette/httpx no bloquearon las pruebas. Se consideran asuntos de mantenimiento.

### 2.4 Operación, mantenimiento y mejora basada en datos

| Señal | Acción propuesta | Responsable sugerido |
|---|---|---|
| Fallo de salud o incremento de 5xx | Revisar logs, disponibilidad y versión; detener promoción | Operación técnica |
| Incremento de 422 | Revisar calidad de entradas y experiencia de captura | Producto y datos |
| Aumento sostenido de latencia | Medir percentiles bajo carga y revisar recursos | Ingeniería |
| Errores de clasificación o cambio de distribución | Revisar ejemplos etiquetados, ampliar dataset y reevaluar por clase | Datos y especialistas jurídicos |
| Cambio de dependencias | Ejecutar regresión y verificar compatibilidad | Ingeniería |

Como estrategia futura, se propone conservar una versión previamente validada para recuperación, comparar métricas antes de promover un modelo y establecer umbrales con una línea base representativa. No se han validado alertas automáticas, rollback productivo, detección de deriva ni pruebas de carga. Los umbrales deberán definirse con evidencia adicional y criterios de aceptación acordados.

## 3. Portafolio técnico-estratégico

### 3.1 Problema y propuesta de valor

Los equipos jurídicos que acompañan iniciativas digitales reciben proyectos con distintos niveles de complejidad y calidad de información. La revisión inicial puede requerir identificar elementos como contratación electrónica, biometría, tratamiento de datos, nuevos canales o decisiones automatizadas. El asistente busca apoyar esa primera lectura y facilitar la asignación de atención especializada.

El usuario objetivo es el equipo jurídico de productos bancarios y, de manera complementaria, los equipos de negocio que preparan iniciativas. El resultado no autoriza un lanzamiento ni constituye una opinión legal. Un especialista conserva la responsabilidad de interpretar la regulación aplicable y determinar los siguientes pasos.

### 3.2 Stack tecnológico y decisiones

| Tecnología | Contribución |
|---|---|
| Python, pandas y scikit-learn | Preparación, clasificación y evaluación reproducible |
| Joblib | Persistencia del modelo |
| FastAPI y Uvicorn | Exposición del servicio HTTP |
| Pytest | Validación automatizada de código, datos y modelo |
| Docker | Entorno de ejecución portable |
| Git y GitHub Actions | Control de versiones, CI/CD y trazabilidad |
| JSON, CSV y XML | Evidencias estructuradas e interoperables |

La elección de un clasificador de texto ligero responde al alcance académico, la disponibilidad de datos y la necesidad de reproducir el experimento con recursos limitados. No se requiere un LLM para demostrar el flujo de clasificación. Una arquitectura más compleja solo se justificaría si una evaluación comparable demuestra beneficios suficientes.

### 3.3 Impacto estratégico y medición futura

| Beneficio potencial | Indicador para un piloto |
|---|---|
| Priorización más consistente | Concordancia entre clasificación y especialistas |
| Menor esfuerzo de revisión inicial | Tiempo mediano por solicitud antes y después |
| Identificación temprana de casos complejos | Recall de Alto en muestra independiente |
| Trazabilidad | Proporción de evaluaciones con versión e identificador |
| Uso responsable | Tasa de correcciones humanas y abstenciones |

No se cuantifican ahorros, retorno de inversión ni reducción de riesgo porque no se realizó un piloto real. Se propone una validación controlada con ejemplos anonimizados o sintéticos, criterios de etiquetado consensuados, revisión humana y comparación con el proceso habitual.

### 3.4 Gobernanza y preparación para la industria

La gestión responsable exige delimitar el propósito, documentar riesgos, evaluar el desempeño y mantener supervisión humana [7]. Para una eventual implementación bancaria se requerirían controles de acceso, protección de datos, revisión de seguridad, gestión de cambios, monitoreo persistente, validación independiente y evaluación jurídica de las obligaciones aplicables. Los artefactos pickle deben cargarse únicamente desde fuentes confiables. No se emplearon datos bancarios reales en el dataset descrito.

El proyecto demuestra la conexión entre gestión de IA, ingeniería y conocimiento del negocio: formular un problema acotado, seleccionar una solución proporcional, evaluar sus resultados y establecer condiciones para su uso responsable.

## 4. Presentación profesional y preparación para la industria

La narrativa profesional del proyecto se centra en tres capacidades: traducir una necesidad jurídica en un problema de clasificación, gestionar la evolución técnica mediante evidencia y definir límites de operación responsables. La defensa técnica distingue exactitud predictiva de pruebas de software, versionado de integridad y despliegue simulado de producción. La simulación de entrevista se presenta en diez diapositivas con narración y cámara integradas, abordando el problema, la arquitectura, MLOps y GitOps, los resultados, las incidencias, la gobernanza, la adopción y los aprendizajes profesionales.

**Acceso:** [Entrevista profesional grabada (PPTX)](https://drive.google.com/file/d/1WY4ugscpgksRHkoYRobdPnCRsxNl0cPZ/view?usp=sharing).

## 5. Evidencias del proceso de desarrollo

[Carpeta de evidencias](Evidencias_Fase3/) · [Artefactos CI](artefactos_ci/)

| Nº | Evidencia |
|---:|---|
| 01 | [Entrenamiento v2](Evidencias_Fase3/01_entrenamiento_modelo_v2.png) |
| 02 | [Endpoint de salud](Evidencias_Fase3/02_endpoint_salud_v2.png) |
| 03 | [Clasificación Alto](Evidencias_Fase3/03_clasificacion_alto_v2.png) |
| 04 | [Entrada vacía](Evidencias_Fase3/04_validacion_entrada_vacia.png) |
| 05 | [Texto sin sentido](Evidencias_Fase3/05_texto_sin_sentido.png) |
| 06 | [Pruebas iniciales](Evidencias_Fase3/06_pruebas_automatizadas_pytest.png) |
| 07 | [Pruebas ampliadas](Evidencias_Fase3/07_pruebas_automatizadas_ampliadas.png) |
| 08 | [Construcción Docker](Evidencias_Fase3/08_construccion_docker_v2.png) |
| 09 | [Contenedor en ejecución](Evidencias_Fase3/09_contenedor_docker_v2_ejecucion.png) |
| 10 | [Salud en Docker](Evidencias_Fase3/10_docker_endpoint_salud.png) |
| 11 | [Clasificación Bajo en Docker](Evidencias_Fase3/11_docker_clasificacion_bajo.png) |
| 12 | [Monitoreo operativo](Evidencias_Fase3/12_monitoreo_metricas_operativas.png) |
| 13 | [Registros de auditoría](Evidencias_Fase3/13_registros_auditoria_docker.png) |
| 14 | [Regresión y monitoreo](Evidencias_Fase3/14_pruebas_regresion_monitoreo.png) |
| 15 | [Pruebas de datos y modelo](Evidencias_Fase3/15_pruebas_datos_modelo_real.png) |
| 16 | [Primera ejecución fallida](Evidencias_Fase3/16_pipeline_primera_ejecucion_fallida.png) |
| 17 | [Incidencia de disponibilidad](Evidencias_Fase3/17_pipeline_error_disponibilidad_docker.png) |
| 18 | [Evolución del pipeline](Evidencias_Fase3/18_pipeline_evolucion_exitosa.png) |
| 19 | [Pipeline exitoso y artefactos](Evidencias_Fase3/19_pipeline_exitoso_artefactos.png) |

![Pipeline exitoso](Evidencias_Fase3/19_pipeline_exitoso_artefactos.png)

## 6. Conclusiones

La evolución del asistente permitió comprobar que gestionar un proyecto de IA implica más que entrenar un modelo. La automatización, la validación de datos, la reproducibilidad, la observabilidad y la documentación de decisiones son necesarias para convertir un experimento en una solución operable dentro de su alcance.

Los resultados obtenidos respaldan la viabilidad técnica del prototipo: 27 pruebas superadas, métricas reproducidas en dos entornos y un despliegue simulado exitoso. Al mismo tiempo, los dos errores de clasificación y el tamaño de la muestra evidencian la necesidad de ampliar la evaluación antes de cualquier uso real. Desde la perspectiva jurídica, el principal valor potencial reside en apoyar la priorización y no en delegar decisiones profesionales al algoritmo.

## Referencias

[1] GitHub. (s. f.). *GitHub Actions documentation*. https://docs.github.com/en/actions

[2] OpenGitOps. (s. f.). *GitOps principles*. https://opengitops.dev/

[3] Scikit-learn developers. (s. f.). *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html

[4] Pytest developers. (s. f.). *pytest documentation*. https://docs.pytest.org/

[5] FastAPI. (s. f.). *FastAPI documentation*. https://fastapi.tiangolo.com/

[6] Docker. (s. f.). *Docker documentation*. https://docs.docker.com/

[7] National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

Los resultados cuantitativos del proyecto proceden de las ejecuciones y artefactos propios, no de las referencias externas.
