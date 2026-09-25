from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


# ============================================================
# 1. CREATE MODEL
# ============================================================

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# ============================================================
# 2. DEFINE JSON SCHEMA
# ============================================================

review_schema = {

    # Name of our schema
    "title": "Review",

    # The final output should be an object
    # object in JSON ≈ dictionary in Python
    "type": "object",

    # properties contains all fields we want
    "properties": {

        # ---------------- SUMMARY ----------------
        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },

        # ---------------- SENTIMENT ----------------
        "sentiment": {
            "type": "string",

            # enum restricts possible values
            "enum": [
                "positive",
                "negative",
                "neutral",
                "mixed"
            ],

            "description": "Overall sentiment of the review"
        },

        # ---------------- RATING ----------------
        "rating": {
            "type": "integer",

            # Similar to Field(ge=1, le=5) in Pydantic
            "minimum": 1,
            "maximum": 5,

            "description": "Rating between 1 and 5"
        },

        # ---------------- KEY THEMES ----------------
        "key_themes": {

            # This field is a list
            "type": "array",

            # Every item inside the list should be a string
            "items": {
                "type": "string"
            },

            "description": "Important topics discussed in the review"
        },

        # ---------------- PROS ----------------
        "pros": {
            "type": "array",

            "items": {
                "type": "string"
            },

            "description": "Positive aspects mentioned in the review"
        },

        # ---------------- CONS ----------------
        "cons": {
            "type": "array",

            "items": {
                "type": "string"
            },

            "description": "Negative aspects mentioned in the review"
        },

        # ---------------- RECOMMENDED ----------------
        "recommended": {
            "type": "boolean",
            "description": "Whether the reviewer recommends the product"
        }
    },


    # ========================================================
    # 3. REQUIRED FIELDS
    # ========================================================

    # These fields MUST be present in the output.
    #
    # If "pros" or "cons" are NOT listed here,
    # they are optional keys.

    "required": [
        "summary",
        "sentiment",
        "rating",
        "key_themes",
        "recommended"
    ]
}


# ============================================================
# 4. GIVE SCHEMA TO LANGCHAIN
# ============================================================

structured_model = model.with_structured_output(review_schema)


# ============================================================
# 5. INVOKE MODEL
# ============================================================

result = structured_model.invoke(
    """
    I have been using the Xiaomi 14 for about three months.

    Performance is excellent and multitasking is extremely smooth.
    The AMOLED display is bright and sharp. Battery life easily lasts
    an entire day and fast charging is extremely convenient.

    The daytime camera produces excellent photos, but low-light
    photography can be inconsistent.

    The software has some unnecessary applications and occasional bugs.

    Overall, I really like the phone because it provides excellent
    hardware for the price. I would recommend it.

    I would rate it 4 out of 5.
    """
)


# ============================================================
# 6. PRINT RESULT
# ============================================================

print(result)


# Since the result is dictionary-like:
print(result["summary"])
print(result["sentiment"])
print(result["rating"]) 