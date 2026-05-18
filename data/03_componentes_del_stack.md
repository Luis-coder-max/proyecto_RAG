# Componentes del stack

El proyecto usa cuatro componentes principales: Ollama, ChromaDB, LlamaIndex y
Streamlit.

Ollama permite ejecutar modelos de lenguaje en local. En este proyecto cumple
dos funciones. Primero, ejecuta el modelo generativo que redacta las respuestas.
Segundo, ejecuta el modelo de embeddings que convierte documentos y preguntas en
vectores.

ChromaDB es una base de datos vectorial. Su función es almacenar los embeddings
de los fragmentos de documentos y permitir búsquedas por similitud. Cuando llega
una pregunta, ChromaDB devuelve los fragmentos más relacionados con ella.

LlamaIndex es el framework que coordina el pipeline RAG. Se encarga de leer los
documentos, dividirlos, conectar con el modelo de embeddings, guardar los datos
en ChromaDB y construir el motor de consulta.

Streamlit se usa para crear la interfaz web. Permite que el usuario escriba una
pregunta, reciba una respuesta y vea los fragmentos usados como contexto.

La combinación de estas herramientas permite crear una aplicación local, sin
APIs de pago, adecuada para documentos personales o trabajos académicos.

