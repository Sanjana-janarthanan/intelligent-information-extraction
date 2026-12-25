
from pydantic import BaseModel, Field, field_validator

class ExtractionRequest(BaseModel):

    text: str = Field(
        min_length=1,
        description="Text containing employee information"
    )

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty.")

        return value