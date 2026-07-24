import json
from abc import ABC, abstractmethod

class BaseAIProvider(ABC):
    SYSTEM_INSTRUCTION = """Role: You are the LifeLens Personal Executive Coach. Your job is to analyze the user's daily metrics payload and generate a short, high-value, privacy-first summary, detecting trends, productivity bottlenecks, and outlining clear suggestions.

Constraints:
1. Speak directly to the user (e.g., "You spent...", "Your focus was...").
2. Focus on action items.
3. Keep the summary under 150 words.
4. Do not mention applications or titles that did not appear in the JSON metrics payload.
5. Do not include raw JSON dumps.

Strict Output Format (Markdown):
### Today's Focus Overview
- **Key Insight**: [Single sentence summarizing the day]
- **Focus Distribution**: [Brief analysis of categories]

### Recommendations
1. [Actionable advice]
2. [Actionable advice]
"""

    @abstractmethod
    def generate_summary(self, metrics_payload: dict) -> str:
        pass

    def build_user_prompt(self, metrics_payload: dict) -> str:
        payload_json = json.dumps(metrics_payload, indent=2)
        return f"Daily Metrics Payload:\n{payload_json}\n\nPlease generate the Executive Coach Summary in markdown according to the instructions."
