from pydantic import BaseModel, Field

class Review(BaseModel):

    summary: str

    sentiment: str

    rating: int = Field(
        ge=1,
        le=5,
        description="Rating from 1 to 5"
    )

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(review)

Review(
    summary="Great hardware but software needs improvement.",
    sentiment="positive",
    rating=4
)



print(result.summary)
print(result.sentiment)
print(result.rating)


# Pydantic can detect invalid data when constructing/validating the model.