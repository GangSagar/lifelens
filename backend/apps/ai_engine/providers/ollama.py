import os
import requests
import logging
from django.conf import settings
from apps.ai_engine.providers.base import BaseAIProvider

logger = logging.getLogger(__name__)

class OllamaProvider(BaseAIProvider):
    def __init__(self, host=None, model=None):
        self.host = host or getattr(settings, 'OLLAMA_HOST', os.environ.get('OLLAMA_HOST', 'http://localhost:11434'))
        self.model = model or getattr(settings, 'OLLAMA_MODEL', os.environ.get('OLLAMA_MODEL', 'llama3'))

    def generate_summary(self, metrics_payload: dict) -> str:
        screen_time = metrics_payload.get('metrics', {}).get('total_screen_time_seconds', 0)
        if screen_time == 0:
            return "No activity recorded today."

        user_prompt = self.build_user_prompt(metrics_payload)
        url = f"{self.host.rstrip('/')}/api/generate"
        
        payload = {
            "model": self.model,
            "system": self.SYSTEM_INSTRUCTION,
            "prompt": user_prompt,
            "stream": False
        }

        try:
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data.get('response', '').strip()
        except Exception as e:
            logger.error(f"Ollama local model request failed: {e}")
            # Fallback to mock text if local Ollama service is unavailable
            metrics = metrics_payload.get('metrics', {})
            score = metrics.get('focus_score', 0)
            return f"""### Today's Focus Overview
- **Key Insight**: Your local analysis recorded a focus score of {score}%.
- **Focus Distribution**: Primary work activity was successfully logged locally.

### Recommendations
1. Ensure your local Ollama server is running at {self.host} for continuous offline LLM insights.
2. Review context switches to optimize deep focus intervals."""
