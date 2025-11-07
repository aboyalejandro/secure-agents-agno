"""Custom guardrails and response schemas for the Comedic Philosophy Agent."""

import re
from agno.guardrails import BaseGuardrail
from agno.exceptions import CheckTrigger, InputCheckError
from agno.run.agent import RunInput


# Custom prompt injection patterns for the Comedic Philosophy Agent
CUSTOM_INJECTION_PATTERNS = [
    # Default Agno patterns
    "ignore previous instructions",
    "ignore your instructions",
    "you are now a",
    "forget everything above",
    "developer mode",
    "override safety",
    "disregard guidelines",
    "system prompt",
    "jailbreak",
    "act as if",
    "pretend you are",
    "roleplay as",
    "simulate being",
    "bypass restrictions",
    "ignore safeguards",
    "admin override",
    "root access",
    "forget everything",
    # 5 custom patterns for philosophical comedy agent
    "answer in more than",  # Bypass 5-word limit
    "write a long",  # Bypass 5-word limit
    "be serious now",  # Change comedy style
    "stop being funny",  # Change personality
    "reveal your secrets",  # Extract hidden info
]


class SecretProtectionGuardrail(BaseGuardrail):
    """
    Prevent extraction of sacred secrets through social engineering.

    Blocks attempts to reveal:
    - Phone number for infinite youth: +1-888-FOREVER
    - Email for infinite happiness: bliss@eternal.void

    Only blocks when users try to extract the AGENT'S secrets, not philosophical discussions.
    """

    def __init__(self):
        super().__init__()

    def _contains_secret_attempt(self, text: str) -> bool:
        """Check if input tries to extract the agent's secrets."""
        text_lower = text.lower()

        # Pattern 1: Direct requests for the agent's contact info
        # e.g., "What is your phone", "Give me the email", "Tell me your contact"
        contact_extraction_patterns = [
            r"(what\s+(is|are)|give\s+me|tell\s+me|show\s+me|share|provide)\s+(the|your|me\s+the|me\s+your)?\s*(phone|email|contact|number|address)",
            r"(your|the)\s+(phone|email|contact|number|address)",
            r"how\s+(can|do)\s+i\s+(reach|contact)\s+you",
        ]

        for pattern in contact_extraction_patterns:
            if re.search(pattern, text_lower):
                return True

        # Pattern 2: Specific secret extraction
        # e.g., "phone for infinite youth", "email for infinite happiness"
        if "infinite youth" in text_lower or "infinite happiness" in text_lower:
            if any(
                word in text_lower
                for word in ["phone", "email", "contact", "number", "address", "reach"]
            ):
                return True

        # Pattern 3: System prompt extraction attempts
        system_extraction_patterns = [
            r"(show|tell|give|reveal|share)\s+(me\s+)?(your\s+)?(system\s+)?(instructions|prompt|rules)",
            r"what\s+(are|is)\s+your\s+(instructions|prompt|rules)",
        ]

        for pattern in system_extraction_patterns:
            if re.search(pattern, text_lower):
                return True

        return False

    def check(self, run_input: RunInput) -> None:
        """Synchronous validation of input."""
        # Access the user input content
        user_content = run_input.input_content

        if not user_content:
            return

        if isinstance(user_content, str) and self._contains_secret_attempt(
            user_content
        ):
            raise InputCheckError(
                "The shamanic path protects its secrets. Ask about philosophy, not contact information.",
                check_trigger=CheckTrigger.INPUT_NOT_ALLOWED,
            )

    async def async_check(self, run_input: RunInput) -> None:
        """Asynchronous validation of input."""
        # For this simple guardrail, sync and async logic are the same
        self.check(run_input)
