import os
import json
import logging
from django.conf import settings
from apps.ai_engine.providers.base import BaseAIProvider

logger = logging.getLogger(__name__)

class GeminiProvider(BaseAIProvider):
    def generate_summary(self, metrics_payload: dict) -> str:
        # Check zero-activity rule
        screen_time = metrics_payload.get('metrics', {}).get('total_screen_time_seconds', 0)
        if screen_time == 0:
            return "No activity recorded today."

        api_key = getattr(settings, 'GEMINI_API_KEY', os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY'))
        
        user_prompt = self.build_user_prompt(metrics_payload)

        if not api_key:
            logger.warning("GEMINI_API_KEY not set. Using local mock generator for executive coach summary.")
            return self._generate_mock_fallback(metrics_payload)

        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(
                model_name='gemini-1.5-flash',
                system_instruction=self.SYSTEM_INSTRUCTION
            )
            response = model.generate_content(user_prompt)
            return response.text.strip()
        except Exception as e:
            logger.error(f"Gemini API call failed: {e}")
            return self._generate_mock_fallback(metrics_payload)

    def _generate_mock_fallback(self, metrics_payload: dict) -> str:
        metrics = metrics_payload.get('metrics', {})
        score = metrics.get('focus_score', 0)
        total_time_min = metrics.get('total_screen_time_seconds', 0) // 60
        top_cats = metrics_payload.get('top_categories', [])
        
        top_cat_name = top_cats[0]['category'] if top_cats else 'General'
        
        return f"""### Today's Focus Overview
- **Key Insight**: You maintained a focus score of {score}% across {total_time_min} minutes of screen activity.
- **Focus Distribution**: {top_cat_name} was your primary activity block today, accounting for your main focus period.

### Recommendations
1. Block notifications during deep work blocks to maintain high concentration.
2. Step away from your desk 30 minutes earlier to ensure proper rest."""
