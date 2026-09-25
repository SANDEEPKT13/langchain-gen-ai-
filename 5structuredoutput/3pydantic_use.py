from langchain_groq import ChatGroq
from dotenv import load_dotenv

from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal

load_dotenv()


# ============================================================
# 1. CREATE LLM
# ============================================================

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# ============================================================
# 2. NESTED PYDANTIC MODEL
# ============================================================

class Reviewer(BaseModel):

    # EmailStr validates that the value looks like an email address
    email: EmailStr = Field(
        description="Email address of the reviewer"
    )

    # Field can also add numerical constraints
    experience_years: int = Field(
        ge=0,           # greater than or equal to 0
        le=50,          # less than or equal to 50
        description="Years of experience with smartphones"
    )


# ============================================================
# 3. MAIN PYDANTIC MODEL
# ============================================================

class Review(BaseModel):

    # Normal required string
    summary: str = Field(
        description="A brief summary of the review"
    )


    # Literal restricts the allowed values
    sentiment: Literal[
        "positive",
        "negative",
        "neutral",
        "mixed"
    ] = Field(
        description="Overall sentiment of the review"
    )


    # Integer with validation constraints
    rating: int = Field(
        ge=1,
        le=5,
        description="Overall rating from 1 to 5"
    )


    # List of strings
    key_themes: list[str] = Field(
        description="Important topics discussed in the review"
    )


    # Optional means value may also be None
    pros: Optional[list[str]] = Field(
        default=None,
        description="Positive aspects mentioned in the review"
    )


    cons: Optional[list[str]] = Field(
        default=None,
        description="Negative aspects mentioned in the review"
    )


    # Default value
    recommended: bool = Field(
        default=False,
        description="Whether the reviewer recommends the product"
    )


    # Nested Pydantic model
    reviewer: Optional[Reviewer] = Field(
        default=None,
        description="Information about the reviewer if available"
    )


# ============================================================
# 4. STRUCTURED OUTPUT
# ============================================================

structured_model = model.with_structured_output(Review)


# ============================================================
# 5. INVOKE MODEL
# ============================================================

result = structured_model.invoke(
    """
    Rahul has used the phone for 3 years.
    His email is rahul@example.com.

    The phone has excellent performance, a beautiful AMOLED display,
    strong battery life and extremely fast charging.

    However, the software contains unnecessary applications and
    occasional bugs. Low-light camera performance is also inconsistent.

    Overall, Rahul likes the phone and would recommend it because
    the hardware and value outweigh the software problems.
    He rates it 4 out of 5.
    """
)


# ============================================================
# 6. RESULT
# ============================================================

print(result)

# Because this is a Pydantic object:
print(result.summary)
print(result.sentiment)
print(result.rating)
print(result.pros)

# Nested object
if result.reviewer:
    print(result.reviewer.email)


# Convert Pydantic object -> Python dictionary
print(result.model_dump())


# Convert Pydantic object -> JSON string
print(result.model_dump_json(indent=2))