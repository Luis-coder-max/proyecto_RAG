# Conceptos básicos de RAG

RAG significa Retrieval-Augmented Generation, o generación aumentada por
recuperación. Es una arquitectura que combina una fase de búsqueda de
información con una fase de generación de texto mediante un modelo de lenguaje.

Un modelo de lenguaje por sí solo responde usando el conocimiento aprendido
durante su entrenamiento. Esto puede ser suficiente para preguntas generales,
pero no siempre sirve para responder sobre documentos privados, apuntes recientes
o información específica de una organización.

En un sistema RAG, antes de pedir una respuesta al modelo, se buscan fragmentos
relevantes dentro de una base documental. Esos fragmentos se añaden al prompt
como contexto. De esta forma, el modelo puede generar una respuesta apoyada en
información concreta.

El flujo habitual de un RAG es:

1. Cargar documentos.
2. Dividirlos en fragmentos o chunks.
3. Convertir cada fragmento en un embedding.
4. Guardar los embeddings en una base de datos vectorial.
5. Convertir la pregunta del usuario en otro embedding.
6. Buscar los fragmentos más parecidos a la pregunta.
7. Enviar la pregunta y los fragmentos recuperados al modelo de lenguaje.
8. Mostrar la respuesta final al usuario.

La ventaja principal de RAG es que reduce las alucinaciones del modelo y permite
trabajar con información externa al entrenamiento del LLM. Además, es una forma
más flexible que reentrenar un modelo completo, porque basta con actualizar los
documentos indexados.

