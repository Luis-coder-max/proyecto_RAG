# Limitaciones y posibles mejoras

Un sistema RAG local tiene varias ventajas, pero también limitaciones. La
primera es el rendimiento. Si el ordenador tiene poca memoria RAM o no dispone
de GPU, el modelo puede tardar en responder. Por eso conviene usar modelos de
tamaño moderado.

Otra limitación es la calidad de los documentos. Si los documentos están mal
escaneados, contienen imágenes sin texto extraíble o tienen una estructura muy
confusa, el sistema recuperará peor la información.

También influye el tamaño de los fragmentos. Si los chunks son demasiado
pequeños, pueden perder contexto. Si son demasiado grandes, pueden introducir
información irrelevante en el prompt. Elegir un buen tamaño de fragmento es una
decisión importante en cualquier sistema RAG.

Una mejora posible sería añadir una fase de evaluación. Por ejemplo, se podrían
crear preguntas de prueba y comprobar si el sistema recupera los fragmentos
correctos. También se podría medir si las respuestas citan bien el contexto y si
evitan inventar información.

Otra mejora sería permitir subir documentos desde la interfaz, reiniciar el
índice desde Streamlit o mostrar referencias más detalladas como número de
página, nombre del archivo y puntuación de similitud.

