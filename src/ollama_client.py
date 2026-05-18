import json
import urllib.error
import urllib.request

from src.config import OLLAMA_BASE_URL


def get_embedding(model: str, text: str) -> list[float]:
    payload = {
        "model": model,
        "prompt": text,
    }
    result = _post_json("/api/embeddings", payload)
    embedding = result.get("embedding")

    if not embedding:
        raise RuntimeError(
            f"Ollama no devolvió embedding para el modelo {model}. "
            "Comprueba que el modelo está descargado."
        )

    return embedding


def generate_answer(model: str, prompt: str) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
    }
    result = _post_json("/api/generate", payload, timeout=180)
    return result.get("response", "").strip()


def _post_json(path: str, payload: dict, timeout: int = 60) -> dict:
    url = f"{OLLAMA_BASE_URL}{path}"
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "No se pudo conectar con Ollama. Abre Ollama y comprueba que está "
            "escuchando en http://localhost:11434."
        ) from exc

