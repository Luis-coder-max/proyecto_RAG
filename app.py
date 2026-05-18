import streamlit as st

from src.rag_engine import answer_question


st.set_page_config(
    page_title="RAG local",
    page_icon="🔎",
    layout="wide",
)

st.title("Sistema de Pregunta-Respuesta con RAG Local")

st.sidebar.header("Configuración")
top_k = st.sidebar.slider("Fragmentos recuperados", min_value=1, max_value=8, value=4)
show_sources = st.sidebar.checkbox("Mostrar fragmentos usados", value=True)

question = st.text_area(
    "Pregunta sobre tus documentos",
    placeholder="Ejemplo: ¿Cuáles son las ideas principales del documento?",
    height=120,
)

if st.button("Responder", type="primary"):
    if not question.strip():
        st.warning("Escribe una pregunta antes de continuar.")
        st.stop()

    with st.spinner("Buscando contexto y generando respuesta..."):
        try:
            result = answer_question(question, similarity_top_k=top_k)
        except Exception as exc:
            st.error(
                "No se pudo generar la respuesta. Revisa que Ollama esté abierto, "
                "que los modelos estén descargados y que hayas indexado documentos."
            )
            st.exception(exc)
            st.stop()

    if result["error"]:
        st.warning(result["error"])
        st.stop()

    st.subheader("Respuesta")
    answer = result["answer"].strip()
    if answer:
        st.write(answer)
    else:
        st.info(
            "Se encontraron fragmentos, pero el modelo devolvió una respuesta vacía. "
            "Prueba con una pregunta más concreta o revisa que Ollama tenga descargado "
            "el modelo configurado."
        )

    if show_sources:
        st.subheader("Fragmentos usados como contexto")
        for index, source_node in enumerate(result["sources"], start=1):
            metadata = source_node["metadata"] or {}
            source = metadata.get("file_name") or metadata.get("file_path") or "Documento"
            with st.expander(f"Fragmento {index} - {source}"):
                st.write(source_node["text"])
