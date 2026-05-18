$ErrorActionPreference = "Stop"

Write-Host "Comprobando Python..."
python --version

Write-Host "Comprobando Ollama..."
ollama --version

Write-Host "Descargando modelos de Ollama si no existen..."
ollama pull llama3.2
ollama pull nomic-embed-text

Write-Host "Creando entorno virtual..."
python -m venv .venv

Write-Host "Activando entorno virtual..."
& .\.venv\Scripts\Activate.ps1

Write-Host "Actualizando pip..."
python -m pip install --upgrade pip

Write-Host "Instalando dependencias del proyecto..."
pip install -r requirements.txt

Write-Host ""
Write-Host "Preparacion completada."
Write-Host "Ahora copia tus documentos en la carpeta data/ y ejecuta:"
Write-Host "python -m src.index_documents"
Write-Host "streamlit run app.py"

