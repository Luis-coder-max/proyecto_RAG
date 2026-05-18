# Memoria del proyecto RAG local

## Objetivo

El objetivo del proyecto es construir una aplicación local capaz de responder
preguntas sobre documentos propios mediante una arquitectura RAG
`Retrieval-Augmented Generation`. La solución evita APIs externas de pago y se
ejecuta en la máquina del usuario.

## Arquitectura

La aplicación se divide en cuatro partes:

1. Lectura de documentos desde la carpeta `data/`.
2. División de los documentos en fragmentos manejables.
3. Generación de embeddings locales con Ollama.
4. Almacenamiento y búsqueda semántica de fragmentos mediante ChromaDB.

Después, cuando el usuario hace una pregunta, el sistema recupera los fragmentos
más relevantes y los pasa al modelo de lenguaje local para generar una respuesta
contextualizada.

## Decisiones tomadas

Se eligió `Ollama` porque permite ejecutar modelos de lenguaje y modelos de
embeddings en local de forma sencilla. Para el modelo generativo se usa
`llama3.2`, y para embeddings se usa `nomic-embed-text`.

Se eligió `ChromaDB` como base vectorial porque es ligera, funciona bien en
proyectos locales y permite persistir los datos en disco. Esto evita recalcular
todos los embeddings cada vez que se abre la aplicación.

La interfaz se implementó con `Streamlit`, ya que permite crear una aplicación
web funcional con poco código y es adecuada para prototipos y proyectos
académicos.

El pipeline RAG se implementó en Python de forma explícita para controlar mejor
cada fase: lectura, fragmentación, generación de embeddings, búsqueda vectorial
y construcción del prompt final.

## Problemas encontrados

Uno de los retos principales fue conseguir una indexación estable. Al principio
se probó una integración más automática, pero resultaba difícil comprobar si los
fragmentos se guardaban correctamente. La solución final usa llamadas directas a
Ollama y ChromaDB, lo que permite ver cuántos documentos y fragmentos se han
procesado.

Otro reto es el rendimiento. Los modelos locales pueden tardar en responder si
el ordenador tiene poca RAM o no dispone de GPU. Para reducir este problema se
usa un modelo moderado y se limita el número de fragmentos recuperados por
pregunta.

También influye la calidad de los documentos. Si un PDF está mal escaneado o no
tiene texto extraíble, el sistema puede recuperar peor la información.

## Funcionamiento final

El usuario copia documentos en `data/`, ejecuta `python -m src.index_documents`
y abre la interfaz con `streamlit run app.py`. Al hacer una pregunta, el sistema
busca fragmentos similares en ChromaDB y genera una respuesta usando Ollama.

La aplicación también puede mostrar los fragmentos usados como contexto, lo que
ayuda a entender de dónde sale la respuesta.

## Conceptos aprendidos

Un embedding es una representación numérica de un texto. Permite comparar
fragmentos según su significado, no solo por palabras exactas.

La búsqueda por similitud semántica consiste en encontrar los fragmentos cuyos
vectores están más cerca del vector de la pregunta.

RAG mejora las respuestas de un LLM porque aporta contexto específico de los
documentos del usuario. Así el modelo no depende solo de su entrenamiento
general.

En esta solución, Ollama ejecuta los modelos, ChromaDB almacena los vectores,
Python coordina el pipeline y Streamlit proporciona la interfaz.

