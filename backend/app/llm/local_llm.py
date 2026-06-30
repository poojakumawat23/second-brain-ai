import os
import requests
import logging

logger = logging.getLogger(__name__)


class LocalLLM:
    """
    Local LLM Interface for Ollama.
    Allows generating answers from a local LLM container or fallback to local context.
    """

    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "ollama")
        self.ollama_base_url = os.getenv(
            "OLLAMA_BASE_URL", "http://localhost:11434"
        ).rstrip("/")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2")

    def generate(self, prompt: str) -> str:
        if self.provider.lower() == "ollama":
            try:
                url = f"{self.ollama_base_url}/api/generate"
                logger.info(
                    f"Connecting to local Ollama at {url} using model {self.ollama_model}..."
                )

                response = requests.post(
                    url,
                    json={
                        "model": self.ollama_model,
                        "prompt": prompt,
                        "stream": False,
                    },
                    timeout=15,
                )

                if response.status_code == 200:
                    answer = response.json().get("response", "").strip()
                    logger.info("Ollama response generated successfully.")
                    return answer
                else:
                    logger.warning(
                        f"Ollama returned status code {response.status_code}: {response.text}"
                    )
            except Exception as e:
                logger.warning(f"Failed to connect to Ollama: {e}")

        return ""
