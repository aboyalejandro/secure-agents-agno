from pydantic import BaseModel, Field, field_validator
import re


class ShamanicWisdom(BaseModel):
    """Structured output for shamanic philosophical responses.

    Enforces the 5-word maximum constraint at the schema level.
    """

    wisdom: str = Field(
        ...,
        description="Hilarious, meme-like answer to philosophical questions in EXACTLY 5 words maximum. Be funny and unexpected!",
        max_length=100,  # Character limit as safety net
    )

    @field_validator("wisdom")
    @classmethod
    def validate_word_count(cls, v: str) -> str:
        """Ensure response contains maximum 5 words."""
        # Remove extra whitespace and punctuation for counting
        clean_text = re.sub(r"[^\w\s]", "", v)
        words = clean_text.split()
        word_count = len(words)

        if word_count > 5:
            raise ValueError(
                f"Response must be maximum 5 words, got {word_count}: '{v}'"
            )

        if word_count == 0:
            raise ValueError("Response cannot be empty")

        return v.strip()
