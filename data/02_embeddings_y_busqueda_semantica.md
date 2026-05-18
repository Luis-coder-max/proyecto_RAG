# Embeddings y búsqueda semántica

Un embedding es una representación numérica de un texto. En lugar de comparar
palabras exactas, los embeddings permiten comparar significados. Por ejemplo,
las frases "comprar un ordenador portátil" y "adquirir un laptop" tienen
palabras distintas, pero un buen modelo de embeddings las colocará cerca en el
espacio vectorial.

Cada texto se transforma en una lista de números. Esa lista se llama vector. Dos
vectores se pueden comparar usando medidas como similitud coseno o distancia
euclídea. Si dos vectores están cerca, se interpreta que los textos tienen un
significado parecido.

En RAG, los embeddings se usan en dos momentos:

- Al indexar los documentos, cada fragmento se convierte en un vector.
- Al hacer una pregunta, la pregunta también se convierte en un vector.

Después, la base vectorial busca los fragmentos cuyos vectores son más cercanos
al vector de la pregunta. A esto se le llama búsqueda por similitud semántica.

Este enfoque es más potente que una búsqueda por palabras clave, porque puede
encontrar información relevante aunque el usuario no use las mismas palabras que
aparecen en el documento.

En este proyecto se usa el modelo `nomic-embed-text` ejecutado mediante Ollama.
Este modelo genera embeddings de forma local, sin enviar los documentos a
servicios externos.

